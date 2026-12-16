"""Tests del cliente api.mercadopublico.cl (scripts.lib.mercado_publico)."""
from __future__ import annotations

from datetime import date

from scripts.lib.mercado_publico import (
    BASE_URL,
    LicitacionDetalle,
    LicitacionResumen,
    get_by_codigo,
    list_by_date,
)


def _make_http_stub(expected_params: dict, response: dict):
    def _stub(url: str, params: dict) -> dict:
        assert url == BASE_URL
        assert params == expected_params
        return response
    return _stub


def test_list_by_date_formatea_fecha_ddmmyyyy_y_parsea_listado():
    fecha = date(2026, 12, 14)
    response = {
        "Cantidad": 2,
        "Listado": [
            {"CodigoExterno": "1057-1-LE26", "Nombre": "Alpha", "CodigoEstado": 5, "FechaCierre": "2027-01-04T15:30:00"},
            {"CodigoExterno": "1058-2-LP26", "Nombre": "Beta",  "CodigoEstado": 8, "FechaCierre": None},
        ],
    }
    http = _make_http_stub({"fecha": "14122026", "ticket": "T-123"}, response)

    result = list_by_date(fecha, "T-123", http_get=http)

    assert result == [
        LicitacionResumen("1057-1-LE26", "Alpha", 5, "2027-01-04T15:30:00"),
        LicitacionResumen("1058-2-LP26", "Beta",  8, None),
    ]


def test_list_by_date_devuelve_lista_vacia_si_no_hay_listado():
    response = {"Cantidad": 0, "Listado": []}
    http = _make_http_stub({"fecha": "14122026", "ticket": "T"}, response)

    assert list_by_date(date(2026, 12, 14), "T", http_get=http) == []


def test_list_by_date_tolera_listado_none():
    response = {"Cantidad": 0}
    http = _make_http_stub({"fecha": "14122026", "ticket": "T"}, response)

    assert list_by_date(date(2026, 12, 14), "T", http_get=http) == []


def test_get_by_codigo_extrae_campos_clave_y_categorias():
    response = {
        "Cantidad": 1,
        "Listado": [{
            "CodigoExterno": "1456840-4-LP26",
            "Nombre": "Software de Gestion Integral SLEP",
            "Descripcion": "Desarrollo de plataforma web",
            "Tipo": "LP",
            "Moneda": "CLP",
            "MontoEstimado": 100000000.0,
            "DireccionVisita": "",
            "Comprador": {"NombreOrganismo": "SLEP Reloncavi"},
            "Items": {"Listado": [
                {"CodigoCategoria": 43232900, "NombreProducto": "ERP"},
                {"CodigoCategoria": 81111800, "NombreProducto": "Soporte"},
            ]},
        }],
    }
    http = _make_http_stub({"codigo": "1456840-4-LP26", "ticket": "T"}, response)

    det = get_by_codigo("1456840-4-LP26", "T", http_get=http)

    assert det is not None
    assert det.codigo == "1456840-4-LP26"
    assert det.tipo == "LP"
    assert det.moneda == "CLP"
    assert det.monto_estimado == 100000000.0
    assert det.direccion_visita == ""
    assert det.comprador == "SLEP Reloncavi"
    assert det.categorias_unspsc == ("43232900", "81111800")
    assert det.fecha_cierre is None  # no vino en el payload


def test_get_by_codigo_extrae_fecha_cierre_desde_fechas():
    """El detalle real de MP envuelve FechaCierre dentro de un dict Fechas."""
    response = {
        "Listado": [{
            "CodigoExterno": "FOO-1-LE26", "Nombre": "N", "Descripcion": "d",
            "Tipo": "LE", "Moneda": "CLP", "MontoEstimado": None,
            "DireccionVisita": "", "Comprador": {"NombreOrganismo": "Org"},
            "Items": {"Listado": []},
            "Fechas": {"FechaCierre": "2027-01-04T15:30:00", "FechaPublicacion": "2026-12-01T10:00:00"},
        }],
    }
    http = _make_http_stub({"codigo": "FOO-1-LE26", "ticket": "T"}, response)
    det = get_by_codigo("FOO-1-LE26", "T", http_get=http)
    assert det is not None
    assert det.fecha_cierre == "2027-01-04T15:30:00"


def test_get_by_codigo_fallback_fecha_cierre_top_level():
    """Si no viene en Fechas pero si en la raiz, tambien lo toma."""
    response = {
        "Listado": [{
            "CodigoExterno": "BAR-1-LE26", "Nombre": "N", "Descripcion": "d",
            "Tipo": "LE", "Moneda": "CLP", "MontoEstimado": None,
            "DireccionVisita": "", "Comprador": {"NombreOrganismo": "Org"},
            "Items": {"Listado": []},
            "FechaCierre": "2027-02-14T12:00:00",
        }],
    }
    http = _make_http_stub({"codigo": "BAR-1-LE26", "ticket": "T"}, response)
    det = get_by_codigo("BAR-1-LE26", "T", http_get=http)
    assert det is not None
    assert det.fecha_cierre == "2027-02-14T12:00:00"


def test_get_by_codigo_devuelve_none_si_listado_vacio():
    http = _make_http_stub({"codigo": "NOPE-1-LE26", "ticket": "T"}, {"Listado": []})

    assert get_by_codigo("NOPE-1-LE26", "T", http_get=http) is None


def test_get_by_codigo_tolera_items_faltantes_y_monto_null():
    response = {
        "Listado": [{
            "CodigoExterno": "X-1-LE26",
            "Nombre": "Sin Items",
            "Descripcion": "",
            "Tipo": "LE",
            "Moneda": "CLP",
            "MontoEstimado": None,
            "DireccionVisita": None,
            "Comprador": None,
            "Items": None,
        }],
    }
    http = _make_http_stub({"codigo": "X-1-LE26", "ticket": "T"}, response)

    det = get_by_codigo("X-1-LE26", "T", http_get=http)

    assert det is not None
    assert det.monto_estimado is None
    assert det.direccion_visita == ""
    assert det.comprador == ""
    assert det.categorias_unspsc == ()


def test_get_by_codigo_strippea_direccion_visita_con_espacios():
    response = {
        "Listado": [{
            "CodigoExterno": "Y",
            "Nombre": "Con visita",
            "Descripcion": "",
            "Tipo": "LE",
            "Moneda": "CLP",
            "MontoEstimado": 1.0,
            "DireccionVisita": "  Av. Libertador 1234  ",
            "Comprador": {"NombreOrganismo": "MINSAL"},
            "Items": {"Listado": []},
        }],
    }
    http = _make_http_stub({"codigo": "Y", "ticket": "T"}, response)

    det = get_by_codigo("Y", "T", http_get=http)

    assert det is not None
    assert det.direccion_visita == "Av. Libertador 1234"
