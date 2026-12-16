"""Logica del scanner: clasificacion HOT/WARM/COLD y filtros KW/UNSPSC."""
from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path
from typing import Iterable

import yaml

from scripts.lib.mercado_publico import (
    LicitacionDetalle,
    _default_http_get,
    get_by_codigo,
    list_by_date,
)

DEFAULT_CONFIG_PATH = Path("catalogo/scanner-config.yaml")
DEFAULT_CACHE_PATH = Path("catalogo/scanner-cache.local.json")
FICHA_URL = "https://www.mercadopublico.cl/Procurement/Modules/RFB/DetailsAcquisition.aspx?idlicitacion={codigo}"

HOT = "HOT"
WARM = "WARM"
COLD = "COLD"
PRESENCIAL = "PRESENCIAL"
EXCLUIDA = "EXCLUIDA"


@dataclass(frozen=True)
class ScannerConfig:
    palabras_clave: tuple[str, ...]
    prefijos_hot: tuple[str, ...]
    prefijos_warm: tuple[str, ...]
    prefijos_cold: tuple[str, ...]
    palabras_desarrollo: tuple[str, ...]
    palabras_presencial: tuple[str, ...]
    palabras_exclusion: tuple[str, ...] = ()


@dataclass(frozen=True)
class Candidata:
    detalle: LicitacionDetalle
    clasificacion: str      # HOT | WARM | COLD | EXCLUIDA
    es_presencial: bool
    match_desarrollo: bool


def load_config(path: Path = DEFAULT_CONFIG_PATH) -> ScannerConfig:
    raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    return ScannerConfig(
        palabras_clave=tuple(raw.get("palabras_clave") or []),
        prefijos_hot=tuple(str(p) for p in (raw.get("prefijos_hot") or [])),
        prefijos_warm=tuple(str(p) for p in (raw.get("prefijos_warm") or [])),
        prefijos_cold=tuple(str(p) for p in (raw.get("prefijos_cold") or [])),
        palabras_desarrollo=tuple(raw.get("palabras_desarrollo") or []),
        palabras_presencial=tuple(raw.get("palabras_presencial") or []),
        palabras_exclusion=tuple(raw.get("palabras_exclusion") or []),
    )


def _norm(s: str) -> str:
    return (s or "").lower()


def pasa_prefiltro_kw(nombre: str, config: ScannerConfig) -> bool:
    n = _norm(nombre)
    return any(k.lower() in n for k in config.palabras_clave)


def _matchea_prefijo(cats: tuple[str, ...], prefijos: tuple[str, ...]) -> bool:
    return any(c.startswith(p) for c in cats for p in prefijos)


def detectar_presencial(detalle: LicitacionDetalle, config: ScannerConfig) -> bool:
    if detalle.direccion_visita:
        return True
    descripcion = _norm(detalle.descripcion)
    return any(p.lower() in descripcion for p in config.palabras_presencial)


def _matchea_desarrollo(detalle: LicitacionDetalle, config: ScannerConfig) -> bool:
    texto = _norm(detalle.nombre) + " " + _norm(detalle.descripcion)
    return any(p.lower() in texto for p in config.palabras_desarrollo)


def _matchea_exclusion(detalle: LicitacionDetalle, config: ScannerConfig) -> bool:
    texto = _norm(detalle.nombre) + " " + _norm(detalle.descripcion)
    return any(p.lower() in texto for p in config.palabras_exclusion)


def clasificar(detalle: LicitacionDetalle, config: ScannerConfig) -> Candidata:
    """Clasifica un detalle en HOT/WARM/COLD/EXCLUIDA.

    Reglas en orden:
    1. HOT  si cats matchean prefijos_hot.
    2. WARM si cats matchean prefijos_warm.
            Promueve a HOT si texto matchea palabras_desarrollo.
    3. COLD si cats solo matchean prefijos_cold (licencias puras).
    4. EXCLUIDA en otro caso.
    """
    cats = detalle.categorias_unspsc
    es_presencial = detectar_presencial(detalle, config)
    matched_dev = _matchea_desarrollo(detalle, config)

    if _matchea_exclusion(detalle, config):
        clasificacion = EXCLUIDA
    elif _matchea_prefijo(cats, config.prefijos_hot):
        clasificacion = HOT
    elif _matchea_prefijo(cats, config.prefijos_warm):
        clasificacion = HOT if matched_dev else WARM
    elif _matchea_prefijo(cats, config.prefijos_cold):
        clasificacion = COLD
    else:
        clasificacion = EXCLUIDA

    # Presencialidad degrada HOT/WARM/COLD a PRESENCIAL (KLG 100% remoto).
    # EXCLUIDA no se "rescata": si no era de scope, sigue sin serlo.
    if clasificacion != EXCLUIDA and es_presencial:
        clasificacion = PRESENCIAL

    return Candidata(
        detalle=detalle,
        clasificacion=clasificacion,
        es_presencial=es_presencial,
        match_desarrollo=matched_dev,
    )


# --- Dedupe cache con estados ---

ESTADO_NUEVA = "nueva"
ESTADO_DESCARTADA = "descartada"
ESTADO_EN_ESTUDIO = "en_estudio"
ESTADO_OFERTADA = "ofertada"
ESTADO_GANADA = "ganada"
ESTADO_PERDIDA = "perdida"

ESTADOS_VALIDOS: frozenset[str] = frozenset({
    ESTADO_NUEVA, ESTADO_DESCARTADA, ESTADO_EN_ESTUDIO,
    ESTADO_OFERTADA, ESTADO_GANADA, ESTADO_PERDIDA,
})


@dataclass(frozen=True)
class LicitacionCache:
    """Entrada del cache: estado + metadata."""
    estado: str = ESTADO_NUEVA
    primero_visto: date | None = None
    ultima_clasificacion: str | None = None


def _read_cache_file(path: Path) -> dict:
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def _parse_entry(raw: dict) -> LicitacionCache:
    pv_raw = raw.get("primero_visto")
    try:
        primero_visto = date.fromisoformat(pv_raw) if pv_raw else None
    except (ValueError, TypeError):
        primero_visto = None
    return LicitacionCache(
        estado=raw.get("estado") or ESTADO_NUEVA,
        primero_visto=primero_visto,
        ultima_clasificacion=raw.get("ultima_clasificacion"),
    )


def load_cache_entries(path: Path = DEFAULT_CACHE_PATH) -> dict[str, LicitacionCache]:
    """Carga el cache completo (con estados). Migra on-read del formato viejo."""
    data = _read_cache_file(path)
    if not data:
        return {}
    if "codigos" in data and isinstance(data["codigos"], dict):
        return {cod: _parse_entry(entry) for cod, entry in data["codigos"].items()}
    # Backward-compat: formato viejo {codigos_vistos: [...]}
    viejos = data.get("codigos_vistos") or []
    return {cod: LicitacionCache() for cod in viejos}


def load_cache(path: Path = DEFAULT_CACHE_PATH) -> set[str]:
    """Compat: devuelve solo las keys (codigos ya vistos) para dedupe."""
    return set(load_cache_entries(path).keys())


def load_ultimo_scan(path: Path = DEFAULT_CACHE_PATH) -> date | None:
    """Fecha del hasta= del ultimo scan ejecutado, o None si no existe."""
    data = _read_cache_file(path)
    raw = data.get("ultimo_scan_fecha") if data else None
    if not raw:
        return None
    try:
        return date.fromisoformat(raw)
    except ValueError:
        return None


def save_cache_entries(
    entries: dict[str, LicitacionCache],
    path: Path = DEFAULT_CACHE_PATH,
    ultimo_scan: date | None = None,
) -> None:
    """Persiste el cache en el formato nuevo (codigos: {codigo: {estado, ...}})."""
    path.parent.mkdir(parents=True, exist_ok=True)
    codigos_serializables = {
        cod: {
            "estado": e.estado,
            "primero_visto": e.primero_visto.isoformat() if e.primero_visto else None,
            "ultima_clasificacion": e.ultima_clasificacion,
        }
        for cod, e in sorted(entries.items())
    }
    payload: dict = {"codigos": codigos_serializables}
    if ultimo_scan is not None:
        payload["ultimo_scan_fecha"] = ultimo_scan.isoformat()
    path.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )


def save_cache(
    codigos_vistos: set[str],
    path: Path = DEFAULT_CACHE_PATH,
    ultimo_scan: date | None = None,
) -> None:
    """Compat: guarda un set de codigos preservando estados existentes.

    Usa las entries actuales en disco; agrega las nuevas con estado=nueva;
    conserva estado/metadata de las que ya estaban.
    """
    actuales = load_cache_entries(path)
    nuevas = {cod: LicitacionCache() for cod in codigos_vistos if cod not in actuales}
    merged = {**actuales, **nuevas}
    merged = {cod: e for cod, e in merged.items() if cod in codigos_vistos}
    save_cache_entries(merged, path=path, ultimo_scan=ultimo_scan)


def marcar_estado(
    codigo: str,
    estado: str,
    path: Path = DEFAULT_CACHE_PATH,
) -> LicitacionCache:
    """Cambia el estado de una entrada del cache. La crea si no existe."""
    if estado not in ESTADOS_VALIDOS:
        raise ValueError(f"Estado invalido '{estado}'. Validos: {sorted(ESTADOS_VALIDOS)}")
    entries = load_cache_entries(path)
    actual = entries.get(codigo, LicitacionCache())
    nueva = LicitacionCache(
        estado=estado,
        primero_visto=actual.primero_visto,
        ultima_clasificacion=actual.ultima_clasificacion,
    )
    entries[codigo] = nueva
    save_cache_entries(entries, path=path, ultimo_scan=load_ultimo_scan(path))
    return nueva


def listar_por_estado(
    estado: str,
    path: Path = DEFAULT_CACHE_PATH,
) -> list[str]:
    """Devuelve los codigos cuyo estado matchea (ordenados)."""
    entries = load_cache_entries(path)
    return sorted(cod for cod, e in entries.items() if e.estado == estado)


# --- URLs ---

def url_ficha(codigo: str) -> str:
    return FICHA_URL.format(codigo=codigo)


# --- Orquestacion ---

def _dias_en_rango(desde: date, hasta: date) -> Iterable[date]:
    d = desde
    while d <= hasta:
        yield d
        d = d + timedelta(days=1)


def esta_vigente(fecha_cierre_iso: str | None, hoy: date) -> bool:
    """Devuelve True si la licitacion sigue abierta (cierre > hoy).

    - None o cadena vacia: True (dar beneficio de la duda).
    - Formato invalido: True (no descartar por fallo de parseo).
    - Cierre pasado: False.
    """
    if not fecha_cierre_iso:
        return True
    try:
        fecha_cierre = date.fromisoformat(fecha_cierre_iso[:10])
    except ValueError:
        return True
    return fecha_cierre >= hoy


@dataclass(frozen=True)
class ScanResultado:
    candidatas: tuple[Candidata, ...]
    stats_por_dia: tuple[dict, ...]  # [{fecha, publicadas, kw_pass, con_detalle, nuevas}]
    cache_actualizada: frozenset[str]


def scan_range(
    desde: date,
    hasta: date,
    ticket: str,
    config: ScannerConfig,
    cache_previa: set[str] | None = None,
    http_get=None,
    solo_vigentes: bool = True,
    hoy: date | None = None,
) -> ScanResultado:
    """Barre el rango de fechas, aplica KW + detalle + clasificacion + dedupe.

    - cache_previa: codigos ya vistos (no se devuelven como candidatos).
    - http_get: inyectable para tests; default pega a la API real.
    - solo_vigentes: si True (default), descarta las que ya cerraron. Ahorra
      requests porque el filtro se aplica sobre el resumen (antes del detalle).
    - hoy: fecha de referencia para la vigencia. Default: date.today().
    """
    if http_get is None:
        http_get = _default_http_get
    if hoy is None:
        hoy = date.today()
    vistos = set(cache_previa or set())
    candidatas: list[Candidata] = []
    stats: list[dict] = []

    for dia in _dias_en_rango(desde, hasta):
        resumenes = list_by_date(dia, ticket, http_get=http_get)
        kw_pass = [r for r in resumenes if pasa_prefiltro_kw(r.nombre, config)]

        vigentes = (
            [r for r in kw_pass if esta_vigente(r.fecha_cierre, hoy)]
            if solo_vigentes else kw_pass
        )

        nuevas_dia = 0
        for resumen in vigentes:
            if resumen.codigo in vistos:
                continue
            detalle = get_by_codigo(resumen.codigo, ticket, http_get=http_get)
            if detalle is None:
                continue
            # Re-chequeo de vigencia con fecha_cierre del detalle (puede diferir del resumen).
            if solo_vigentes and not esta_vigente(getattr(detalle, "fecha_cierre", None), hoy):
                vistos.add(resumen.codigo)
                continue
            cand = clasificar(detalle, config)
            if cand.clasificacion != EXCLUIDA:
                candidatas.append(cand)
                nuevas_dia += 1
            vistos.add(resumen.codigo)

        stats.append({
            "fecha": dia.isoformat(),
            "publicadas": len(resumenes),
            "kw_pass": len(kw_pass),
            "vigentes": len(vigentes),
            "nuevas": nuevas_dia,
        })

    return ScanResultado(
        candidatas=tuple(candidatas),
        stats_por_dia=tuple(stats),
        cache_actualizada=frozenset(vistos),
    )
