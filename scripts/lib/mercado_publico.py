"""Cliente de api.mercadopublico.cl (ChileCompra) para el scanner KLG.

Dos operaciones:
- list_by_date(fecha, ticket): trae el listado resumido (4 campos por licitacion).
- get_by_codigo(codigo, ticket): trae el detalle completo (54 campos + Items con UNSPSC).

La URL base y los nombres de parametros estan en la doc oficial:
https://www.chilecompra.gob.cl/wp-content/uploads/2026/03/Documentacion-API-Mercado-Publico-Licitaciones.pdf
"""
from __future__ import annotations

import time
from dataclasses import dataclass, field
from datetime import date
from typing import Callable

import requests

BASE_URL = "https://api.mercadopublico.cl/servicios/v1/publico/licitaciones.json"
DEFAULT_TIMEOUT_S = 60
DEFAULT_DELAY_S = 0.4
MAX_RETRIES = 4

HttpGet = Callable[[str, dict], dict]


def _scrub(params: dict) -> dict:
    """Devuelve copia de params con ticket enmascarado para logging seguro."""
    scrubbed = dict(params)
    if "ticket" in scrubbed and scrubbed["ticket"]:
        t = scrubbed["ticket"]
        scrubbed["ticket"] = f"{t[:4]}...{t[-4:]}" if len(t) >= 8 else "***"
    return scrubbed


def _default_http_get(url: str, params: dict) -> dict:
    """GET con rate limiting (delay fijo) y retry exponencial para 429/503.

    En caso de error permanente, lanza con params enmascarados (sin ticket).
    """
    delay = DEFAULT_DELAY_S
    for intento in range(MAX_RETRIES):
        time.sleep(DEFAULT_DELAY_S)
        resp = requests.get(url, params=params, timeout=DEFAULT_TIMEOUT_S)
        if resp.status_code in (429, 503):
            delay = min(delay * 2, 10)
            time.sleep(delay)
            continue
        if not resp.ok:
            raise RuntimeError(
                f"HTTP {resp.status_code} en {url} params={_scrub(params)}"
            )
        return resp.json()
    raise RuntimeError(
        f"Rate limit persistente tras {MAX_RETRIES} intentos en {url} params={_scrub(params)}"
    )


@dataclass(frozen=True)
class LicitacionResumen:
    """Lo que trae el listado por fecha (4 campos por licitacion)."""
    codigo: str
    nombre: str
    codigo_estado: int
    fecha_cierre: str | None


@dataclass(frozen=True)
class LicitacionDetalle:
    """Subset del detalle que el scanner necesita.

    El payload trae ~54 campos; aqui solo los que usamos para clasificar.
    El dict crudo esta en `raw` para extender despues.
    """
    codigo: str
    nombre: str
    descripcion: str
    tipo: str
    moneda: str
    monto_estimado: float | None
    direccion_visita: str
    categorias_unspsc: tuple[str, ...]
    comprador: str
    fecha_cierre: str | None = None
    raw: dict = field(default_factory=dict)


def list_by_date(
    fecha: date,
    ticket: str,
    http_get: HttpGet = _default_http_get,
) -> list[LicitacionResumen]:
    """Trae el listado resumido de licitaciones publicadas en `fecha`."""
    params = {"fecha": fecha.strftime("%d%m%Y"), "ticket": ticket}
    data = http_get(BASE_URL, params)
    return [
        LicitacionResumen(
            codigo=item.get("CodigoExterno", ""),
            nombre=item.get("Nombre", ""),
            codigo_estado=int(item.get("CodigoEstado", 0)),
            fecha_cierre=item.get("FechaCierre"),
        )
        for item in (data.get("Listado") or [])
    ]


def get_by_codigo(
    codigo: str,
    ticket: str,
    http_get: HttpGet = _default_http_get,
) -> LicitacionDetalle | None:
    """Trae el detalle completo de la licitacion `codigo`. None si no existe."""
    params = {"codigo": codigo, "ticket": ticket}
    data = http_get(BASE_URL, params)
    listado = data.get("Listado") or []
    if not listado:
        return None
    det = listado[0]

    items = ((det.get("Items") or {}).get("Listado")) or []
    cats = tuple(
        str(it.get("CodigoCategoria", ""))
        for it in items
        if it.get("CodigoCategoria")
    )

    comprador = (det.get("Comprador") or {}).get("NombreOrganismo", "")
    monto = det.get("MontoEstimado")

    return LicitacionDetalle(
        codigo=det.get("CodigoExterno", codigo),
        nombre=det.get("Nombre", ""),
        descripcion=det.get("Descripcion", ""),
        tipo=det.get("Tipo", ""),
        moneda=det.get("Moneda", ""),
        monto_estimado=float(monto) if monto is not None else None,
        direccion_visita=(det.get("DireccionVisita") or "").strip(),
        categorias_unspsc=cats,
        comprador=comprador,
        fecha_cierre=(det.get("Fechas") or {}).get("FechaCierre") or det.get("FechaCierre"),
        raw=det,
    )
