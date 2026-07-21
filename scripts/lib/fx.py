"""Cliente de tipos de cambio con cache diario y fallback."""
from __future__ import annotations

import json
from datetime import date
from pathlib import Path
from typing import Callable

import requests

from scripts.lib.pricing import FxSnapshot
from scripts.lib.schema import Config


def _default_http_get(url: str):
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    return resp.json()


def load_cached_fx(cache_path: Path) -> dict | None:
    if not cache_path.exists():
        return None
    return json.loads(cache_path.read_text(encoding="utf-8"))


def save_cached_fx(cache_path: Path, snapshot: FxSnapshot) -> None:
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    cache_path.write_text(
        json.dumps({
            "fecha": snapshot.fecha,
            "ars_blue": snapshot.ars_blue,
            "ars_oficial": snapshot.ars_oficial,
            "ars_mep": snapshot.ars_mep,
            "uf_clp": snapshot.uf_clp,
            "usd_clp": snapshot.usd_clp,
        }, indent=2),
        encoding="utf-8",
    )


def _days_between(iso_from: str, iso_to: str) -> int:
    d1 = date.fromisoformat(iso_from)
    d2 = date.fromisoformat(iso_to)
    return (d2 - d1).days


def _fetch_ars(url: str, http_get: Callable) -> tuple[float, float, float]:
    """Devuelve (blue, oficial, mep). El 'casa: bolsa' en dolarapi es MEP."""
    data = http_get(url)
    blue = next(d["venta"] for d in data if d["casa"] == "blue")
    oficial = next(d["venta"] for d in data if d["casa"] == "oficial")
    mep = next(d["venta"] for d in data if d["casa"] == "bolsa")
    return float(blue), float(oficial), float(mep)


def _fetch_uf(url: str, http_get: Callable) -> float:
    data = http_get(url)
    return float(data["serie"][0]["valor"])


def _fetch_dolar_clp(url: str, http_get: Callable) -> float:
    data = http_get(url)
    return float(data["serie"][0]["valor"])


def fetch_fx_snapshot(
    config: Config,
    cache_path: Path,
    today: str,
    http_get: Callable | None = None,
) -> FxSnapshot:
    http = http_get or _default_http_get
    cached = load_cached_fx(cache_path)

    if cached and cached.get("fecha") == today and all(
        cached.get(k) is not None for k in ("ars_blue", "ars_oficial", "ars_mep", "uf_clp", "usd_clp")
    ):
        return FxSnapshot(
            ars_blue=cached["ars_blue"],
            ars_oficial=cached["ars_oficial"],
            ars_mep=cached["ars_mep"],
            uf_clp=cached["uf_clp"],
            usd_clp=cached["usd_clp"],
            fecha=cached["fecha"],
            stale_days=0,
        )

    try:
        blue, oficial, mep = _fetch_ars(config.endpoints["ars_dolarapi"], http)
        uf_clp = _fetch_uf(config.endpoints["uf_mindicador"], http)
        usd_clp = _fetch_dolar_clp(config.endpoints["dolar_mindicador"], http)
        snap = FxSnapshot(
            ars_blue=blue,
            ars_oficial=oficial,
            ars_mep=mep,
            uf_clp=uf_clp,
            usd_clp=usd_clp,
            fecha=today,
            stale_days=0,
        )
        save_cached_fx(cache_path, snap)
        return snap
    except Exception as fresh_err:
        if cached and cached.get("fecha"):
            age = _days_between(cached["fecha"], today)
            if age <= config.fx_cache_max_days:
                return FxSnapshot(
                    ars_blue=cached.get("ars_blue"),
                    ars_oficial=cached.get("ars_oficial"),
                    ars_mep=cached.get("ars_mep"),
                    uf_clp=cached.get("uf_clp"),
                    usd_clp=cached.get("usd_clp"),
                    fecha=cached["fecha"],
                    stale_days=age,
                )
        raise RuntimeError(f"FX no disponible: {fresh_err}") from fresh_err
