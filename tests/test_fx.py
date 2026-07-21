import json
from pathlib import Path

import pytest

from scripts.lib.fx import fetch_fx_snapshot, load_cached_fx, save_cached_fx
from scripts.lib.pricing import FxSnapshot
from scripts.lib.schema import Config


def _cfg():
    return Config(
        rate_klg_usd=20.0,
        costo_klg_usd=13.0,
        margen_partner_sugerido=[0.15, 0.20, 0.25],
        viabilidad_margen_min=0.25,
        endpoints={
            "ars_dolarapi": "https://dolarapi.com/v1/dolares",
            "uf_mindicador": "https://mindicador.cl/api/uf",
            "dolar_mindicador": "https://mindicador.cl/api/dolar",
        },
        fx_cache_max_days=7,
        schema_version=2,
    )


def _fake_http_ok(url: str):
    if "dolarapi" in url:
        return [
            {"casa": "oficial", "venta": 900.0},
            {"casa": "blue", "venta": 1200.0},
            {"casa": "bolsa", "venta": 1050.0},
        ]
    if "mindicador" in url and "/uf" in url:
        return {
            "serie": [{"fecha": "2026-07-20T03:00:00.000Z", "valor": 37000.0}],
        }
    if "mindicador" in url and "/dolar" in url:
        return {"serie": [{"valor": 950.0}]}
    raise AssertionError(f"URL inesperada: {url}")


def _fake_http_dolar_falla(url: str):
    if "dolarapi" in url:
        raise ConnectionError("api caida")
    return _fake_http_ok(url)


def test_fetch_fresh_cachea_snapshot(tmp_path):
    cache = tmp_path / "fx-cache.json"
    fx = fetch_fx_snapshot(_cfg(), cache, today="2026-07-20", http_get=_fake_http_ok)
    assert fx.ars_blue == 1200.0
    assert fx.ars_oficial == 900.0
    assert fx.ars_mep == 1050.0
    assert fx.uf_clp == 37000.0
    assert fx.usd_clp == 950.0
    assert fx.stale_days == 0
    assert fx.fecha == "2026-07-20"
    data = json.loads(cache.read_text(encoding="utf-8"))
    assert data["fecha"] == "2026-07-20"
    assert data["ars_blue"] == 1200.0
    assert data["ars_mep"] == 1050.0


def test_fetch_reusa_cache_mismo_dia_completo(tmp_path):
    cache = tmp_path / "fx-cache.json"
    save_cached_fx(cache, FxSnapshot(
        ars_blue=1000.0, ars_oficial=800.0, ars_mep=900.0, uf_clp=36000.0, usd_clp=950.0,
        fecha="2026-07-20", stale_days=0,
    ))
    hits: list[str] = []
    def spy(url):
        hits.append(url)
        return _fake_http_ok(url)
    fx = fetch_fx_snapshot(_cfg(), cache, today="2026-07-20", http_get=spy)
    assert hits == []
    assert fx.ars_blue == 1000.0
    assert fx.ars_mep == 900.0
    assert fx.usd_clp == 950.0


def test_fetch_cache_mismo_dia_sin_mep_refetchea(tmp_path):
    cache = tmp_path / "fx-cache.json"
    # Cache antigua (schema previo) sin ars_mep: no debe reusarse.
    cache.write_text(json.dumps({
        "fecha": "2026-07-20",
        "ars_blue": 1000.0,
        "ars_oficial": 800.0,
        "uf_clp": 36000.0,
        "usd_clp": 950.0,
    }), encoding="utf-8")
    fx = fetch_fx_snapshot(_cfg(), cache, today="2026-07-20", http_get=_fake_http_ok)
    # Refetch: valores nuevos del fake.
    assert fx.ars_blue == 1200.0
    assert fx.ars_mep == 1050.0


def test_fetch_usa_cache_stale_cuando_api_falla(tmp_path):
    cache = tmp_path / "fx-cache.json"
    save_cached_fx(cache, FxSnapshot(
        ars_blue=1000.0, ars_oficial=800.0, ars_mep=900.0, uf_clp=36000.0, usd_clp=950.0,
        fecha="2026-07-15", stale_days=0,
    ))
    fx = fetch_fx_snapshot(_cfg(), cache, today="2026-07-20", http_get=_fake_http_dolar_falla)
    assert fx.ars_blue == 1000.0
    assert fx.ars_mep == 900.0
    assert fx.stale_days == 5
    assert fx.fecha == "2026-07-15"


def test_fetch_aborta_si_cache_muy_vieja_y_api_falla(tmp_path):
    cache = tmp_path / "fx-cache.json"
    save_cached_fx(cache, FxSnapshot(
        ars_blue=1000.0, ars_oficial=800.0, ars_mep=900.0, uf_clp=36000.0, usd_clp=950.0,
        fecha="2026-07-01", stale_days=0,
    ))
    with pytest.raises(RuntimeError, match="FX no disponible"):
        fetch_fx_snapshot(_cfg(), cache, today="2026-07-20", http_get=_fake_http_dolar_falla)


def test_fetch_sin_cache_y_api_falla_aborta(tmp_path):
    cache = tmp_path / "fx-cache.json"
    with pytest.raises(RuntimeError, match="FX no disponible"):
        fetch_fx_snapshot(_cfg(), cache, today="2026-07-20", http_get=_fake_http_dolar_falla)


def test_load_cached_fx_devuelve_none_si_no_existe(tmp_path):
    assert load_cached_fx(tmp_path / "noexiste.json") is None


def test_load_cached_fx_devuelve_dict_si_existe(tmp_path):
    cache = tmp_path / "fx-cache.json"
    cache.write_text('{"fecha":"2026-07-20","ars_blue":1200.0}', encoding="utf-8")
    data = load_cached_fx(cache)
    assert data == {"fecha": "2026-07-20", "ars_blue": 1200.0}


def test_fetch_usa_url_de_dolar_mindicador_del_config(tmp_path):
    cache = tmp_path / "fx-cache.json"
    hits: list[str] = []
    def spy(url):
        hits.append(url)
        return _fake_http_ok(url)
    fetch_fx_snapshot(_cfg(), cache, today="2026-07-20", http_get=spy)
    assert "https://mindicador.cl/api/dolar" in hits
