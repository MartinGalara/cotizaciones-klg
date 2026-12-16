"""Tests de scripts.lib.scanner (clasificacion HOT/WARM/COLD y filtros)."""
from __future__ import annotations

from scripts.lib.mercado_publico import LicitacionDetalle
from scripts.lib.scanner import (
    COLD,
    EXCLUIDA,
    HOT,
    PRESENCIAL,
    WARM,
    ScannerConfig,
    clasificar,
    load_config,
    pasa_prefiltro_kw,
)


CFG = ScannerConfig(
    palabras_clave=("software", "sistema", "desarrollo"),
    prefijos_hot=("8111", "8116"),
    prefijos_warm=("43232", "43233"),
    prefijos_cold=("43231500",),
    palabras_desarrollo=("desarrollo de software", "plataforma web"),
    palabras_presencial=("visita obligatoria", "reunion presencial"),
    palabras_exclusion=("grupo electrogeno", "sd-wan", "cctv"),
)


def _det(nombre="", descripcion="", cats=(), visita="") -> LicitacionDetalle:
    return LicitacionDetalle(
        codigo="X", nombre=nombre, descripcion=descripcion,
        tipo="LE", moneda="CLP", monto_estimado=None,
        direccion_visita=visita, categorias_unspsc=cats,
        comprador="", raw={},
    )


def test_kw_match_case_insensitive():
    assert pasa_prefiltro_kw("DESARROLLO DE UN SISTEMA", CFG) is True


def test_kw_no_match():
    assert pasa_prefiltro_kw("Compra de vehiculos", CFG) is False


def test_kw_tolera_nombre_vacio():
    assert pasa_prefiltro_kw("", CFG) is False


def test_clasificar_hot_por_prefijo_8111():
    d = _det(cats=("81111700", "81112100"))
    assert clasificar(d, CFG).clasificacion == HOT


def test_clasificar_warm_sin_palabra_desarrollo():
    d = _det(nombre="ERP municipal", descripcion="licencia anual", cats=("43232900",))
    c = clasificar(d, CFG)
    assert c.clasificacion == WARM
    assert c.match_desarrollo is False


def test_clasificar_warm_promueve_a_hot_si_hay_palabra_desarrollo():
    d = _det(
        nombre="Sistema de gestion",
        descripcion="Se requiere desarrollo de software a medida",
        cats=("43232900",),
    )
    c = clasificar(d, CFG)
    assert c.clasificacion == HOT
    assert c.match_desarrollo is True


def test_clasificar_cold_para_licencia_prefabricada():
    d = _det(cats=("43231500",))
    assert clasificar(d, CFG).clasificacion == COLD


def test_clasificar_excluida_si_cats_irrelevantes():
    d = _det(cats=("42152400", "25101900"))
    assert clasificar(d, CFG).clasificacion == EXCLUIDA


def test_clasificar_excluida_por_palabra_exclusion_aunque_sea_hot():
    # UNSPSC 8111 seria HOT, pero "grupo electrogeno" lo manda a EXCLUIDA
    d = _det(
        nombre="Mantencion grupo electrogeno sala servidores",
        cats=("81111800",),
    )
    assert clasificar(d, CFG).clasificacion == EXCLUIDA


def test_clasificar_excluida_por_palabra_exclusion_en_descripcion():
    d = _det(
        nombre="Servicio de soporte tecnico",
        descripcion="Implementacion de red SD-WAN para 20 sedes",
        cats=("81112100",),
    )
    assert clasificar(d, CFG).clasificacion == EXCLUIDA


def test_clasificar_no_excluye_si_palabra_no_matchea():
    d = _det(
        nombre="Desarrollo plataforma web",
        descripcion="Sistema de gestion documental",
        cats=("81111800",),
    )
    assert clasificar(d, CFG).clasificacion == HOT


def test_load_config_lee_palabras_exclusion(tmp_path):
    cfg_file = tmp_path / "scanner-config.yaml"
    cfg_file.write_text(
        "palabras_clave: [software]\n"
        "prefijos_hot: ['8111']\n"
        "prefijos_warm: []\n"
        "prefijos_cold: []\n"
        "palabras_desarrollo: []\n"
        "palabras_presencial: []\n"
        "palabras_exclusion: ['grupo electrogeno', 'cctv']\n",
        encoding="utf-8",
    )
    cfg = load_config(cfg_file)
    assert cfg.palabras_exclusion == ("grupo electrogeno", "cctv")


def test_load_config_sin_palabras_exclusion_devuelve_tupla_vacia(tmp_path):
    cfg_file = tmp_path / "scanner-config.yaml"
    cfg_file.write_text(
        "palabras_clave: [software]\n"
        "prefijos_hot: ['8111']\n"
        "prefijos_warm: []\n"
        "prefijos_cold: []\n"
        "palabras_desarrollo: []\n"
        "palabras_presencial: []\n",
        encoding="utf-8",
    )
    cfg = load_config(cfg_file)
    assert cfg.palabras_exclusion == ()


def test_clasificar_hot_gana_sobre_cold():
    d = _det(cats=("43231500", "81111800"))
    assert clasificar(d, CFG).clasificacion == HOT


def test_clasificar_sin_categorias_es_excluida():
    assert clasificar(_det(cats=()), CFG).clasificacion == EXCLUIDA


def test_presencial_por_direccion_visita():
    d = _det(cats=("81111800",), visita="Av. Siempreviva 742")
    c = clasificar(d, CFG)
    assert c.es_presencial is True
    assert c.clasificacion == PRESENCIAL  # degrada desde HOT


def test_presencial_por_palabra_en_descripcion():
    d = _det(descripcion="Visita obligatoria el lunes", cats=("81111800",))
    c = clasificar(d, CFG)
    assert c.es_presencial is True
    assert c.clasificacion == PRESENCIAL


def test_no_presencial_si_no_hay_visita_ni_palabras():
    d = _det(descripcion="100% remoto", cats=("81111800",))
    c = clasificar(d, CFG)
    assert c.es_presencial is False
    assert c.clasificacion == HOT


def test_presencial_degrada_warm_tambien():
    d = _det(nombre="ERP municipal", cats=("43232900",), visita="Oficina X")
    assert clasificar(d, CFG).clasificacion == PRESENCIAL


def test_presencial_no_rescata_excluida_por_unspsc_fuera_de_scope():
    # UNSPSC fuera de prefijos HOT/WARM/COLD → EXCLUIDA, aunque sea presencial
    d = _det(nombre="algo", cats=("42152400",), visita="Oficina X")
    assert clasificar(d, CFG).clasificacion == EXCLUIDA


def test_presencial_no_rescata_excluida_por_palabra_exclusion():
    # Exclusion gana sobre presencialidad
    d = _det(
        nombre="Mantencion grupo electrogeno sala servidores",
        cats=("81111800",),
        visita="Oficina X",
    )
    assert clasificar(d, CFG).clasificacion == EXCLUIDA


def test_load_config_lee_yaml(tmp_path):
    cfg_file = tmp_path / "scanner-config.yaml"
    cfg_file.write_text(
        "palabras_clave: [software]\n"
        "prefijos_hot: ['8111']\n"
        "prefijos_warm: ['43232']\n"
        "prefijos_cold: ['43231500']\n"
        "palabras_desarrollo: ['api']\n"
        "palabras_presencial: ['visita']\n",
        encoding="utf-8",
    )
    cfg = load_config(cfg_file)
    assert cfg.palabras_clave == ("software",)
    assert cfg.prefijos_hot == ("8111",)
    assert cfg.palabras_desarrollo == ("api",)


def test_load_config_del_repo_es_valida():
    cfg = load_config()
    assert len(cfg.palabras_clave) > 0
    assert "8111" in cfg.prefijos_hot


# --- cache ---

import json
from datetime import date
from scripts.lib.mercado_publico import BASE_URL
from scripts.lib.scanner import (
    ESTADO_DESCARTADA,
    ESTADO_EN_ESTUDIO,
    ESTADO_NUEVA,
    ESTADOS_VALIDOS,
    LicitacionCache,
    esta_vigente,
    listar_por_estado,
    load_cache,
    load_cache_entries,
    load_ultimo_scan,
    marcar_estado,
    save_cache,
    save_cache_entries,
    scan_range,
    url_ficha,
)


# --- esta_vigente ---

def test_vigente_cuando_cierre_es_futuro():
    assert esta_vigente("2026-12-20T15:00:00", date(2026, 12, 15)) is True


def test_no_vigente_cuando_cierre_es_pasado():
    assert esta_vigente("2026-12-10T15:00:00", date(2026, 12, 15)) is False


def test_vigente_cuando_cierre_es_hoy():
    assert esta_vigente("2026-12-15T23:59:00", date(2026, 12, 15)) is True


def test_vigente_cuando_fecha_cierre_es_none():
    assert esta_vigente(None, date(2026, 12, 15)) is True


def test_vigente_cuando_fecha_cierre_formato_invalido():
    assert esta_vigente("fecha-invalida", date(2026, 12, 15)) is True


def test_url_ficha():
    assert url_ficha("1057-1-LE26").endswith("idlicitacion=1057-1-LE26")


def test_cache_roundtrip(tmp_path):
    path = tmp_path / "scanner-cache.local.json"
    save_cache({"A-1-LE26", "B-2-LP26"}, path=path)

    assert load_cache(path) == {"A-1-LE26", "B-2-LP26"}


def test_cache_devuelve_vacio_si_no_existe(tmp_path):
    assert load_cache(tmp_path / "no-existe.json") == set()


def test_save_cache_persiste_ultimo_scan(tmp_path):
    path = tmp_path / "scanner-cache.local.json"
    save_cache({"A-1"}, path=path, ultimo_scan=date(2026, 12, 15))

    assert load_ultimo_scan(path) == date(2026, 12, 15)
    assert load_cache(path) == {"A-1"}


def test_save_cache_sin_ultimo_scan_no_rompe_load_cache(tmp_path):
    path = tmp_path / "scanner-cache.local.json"
    save_cache({"A-1"}, path=path)   # sin ultimo_scan

    assert load_cache(path) == {"A-1"}
    assert load_ultimo_scan(path) is None


def test_load_ultimo_scan_devuelve_none_si_archivo_no_existe(tmp_path):
    assert load_ultimo_scan(tmp_path / "no-existe.json") is None


def test_load_ultimo_scan_devuelve_none_si_formato_invalido(tmp_path):
    path = tmp_path / "scanner-cache.local.json"
    path.write_text('{"codigos_vistos": [], "ultimo_scan_fecha": "fecha-mala"}', encoding="utf-8")

    assert load_ultimo_scan(path) is None


# --- scan_range ---

def _canned_http(listados: dict, detalles: dict):
    """Mock que devuelve listados por fecha y detalles por codigo."""
    def _http(url, params):
        assert url == BASE_URL
        if "fecha" in params:
            return {"Listado": listados.get(params["fecha"], [])}
        if "codigo" in params:
            cod = params["codigo"]
            if cod in detalles:
                return {"Listado": [detalles[cod]]}
            return {"Listado": []}
        raise AssertionError(f"params inesperados: {params}")
    return _http


def _item_listado(codigo, nombre, cierre="2027-01-01T12:00:00"):
    return {"CodigoExterno": codigo, "Nombre": nombre, "CodigoEstado": 5, "FechaCierre": cierre}


def _item_detalle(codigo, nombre, cats, descripcion="", visita=""):
    return {
        "CodigoExterno": codigo, "Nombre": nombre, "Descripcion": descripcion,
        "Tipo": "LE", "Moneda": "CLP", "MontoEstimado": 1000000.0,
        "DireccionVisita": visita,
        "Comprador": {"NombreOrganismo": "Test Org"},
        "Items": {"Listado": [{"CodigoCategoria": c} for c in cats]},
    }


def test_scan_range_un_dia_filtra_kw_y_clasifica():
    listados = {
        "14122026": [
            _item_listado("A-1-LE26", "Desarrollo software nuevo"),
            _item_listado("B-2-LE26", "Compra de vehiculos"),  # no pasa KW
            _item_listado("C-3-LE26", "Sistema de camaras"),
        ],
    }
    detalles = {
        "A-1-LE26": _item_detalle("A-1-LE26", "Desarrollo software", ["81111800"]),
        "C-3-LE26": _item_detalle("C-3-LE26", "Sistema camaras", ["42152400"]),  # EXCLUIDA
    }
    http = _canned_http(listados, detalles)

    res = scan_range(date(2026, 12, 14), date(2026, 12, 14), "T", CFG, http_get=http, hoy=date(2026, 12, 14))

    assert len(res.candidatas) == 1
    assert res.candidatas[0].detalle.codigo == "A-1-LE26"
    assert res.candidatas[0].clasificacion == HOT
    assert res.stats_por_dia[0] == {
        "fecha": "2026-12-14", "publicadas": 3, "kw_pass": 2, "vigentes": 2, "nuevas": 1,
    }
    assert "A-1-LE26" in res.cache_actualizada


def test_scan_range_respeta_cache_previa():
    listados = {
        "14122026": [_item_listado("A-1-LE26", "Desarrollo software")],
    }
    detalles = {"A-1-LE26": _item_detalle("A-1-LE26", "Desarrollo", ["81111800"])}
    http = _canned_http(listados, detalles)

    res = scan_range(
        date(2026, 12, 14), date(2026, 12, 14), "T", CFG,
        cache_previa={"A-1-LE26"}, http_get=http, hoy=date(2026, 12, 14),
    )

    assert res.candidatas == ()
    assert res.stats_por_dia[0]["nuevas"] == 0


def test_scan_range_filtra_cerradas_por_default():
    listados = {
        "14122026": [
            _item_listado("A-1", "Desarrollo software", cierre="2026-12-20T15:00:00"),
            _item_listado("B-2", "Sistema cerrado", cierre="2026-12-10T15:00:00"),
        ],
    }
    detalles = {"A-1": _item_detalle("A-1", "Desarrollo", ["81111800"])}
    http = _canned_http(listados, detalles)

    res = scan_range(
        date(2026, 12, 14), date(2026, 12, 14), "T", CFG,
        http_get=http, hoy=date(2026, 12, 15),
    )

    assert len(res.candidatas) == 1
    assert res.candidatas[0].detalle.codigo == "A-1"
    assert res.stats_por_dia[0]["vigentes"] == 1
    assert res.stats_por_dia[0]["kw_pass"] == 2


def test_scan_range_descarta_si_detalle_tiene_cierre_pasado_aunque_resumen_diga_vigente():
    """Bug conocido: el resumen puede traer FechaCierre futura pero el detalle real estar vencido.
    El fix hace un re-check de vigencia con la fecha_cierre del detalle tras el lookup."""
    listados = {
        "14122026": [
            _item_listado("A-1", "Desarrollo software", cierre="2026-12-20T15:00:00"),  # resumen dice vigente
        ],
    }
    detalle_vencido = _item_detalle("A-1", "Desarrollo", ["81111800"])
    detalle_vencido["Fechas"] = {"FechaCierre": "2026-11-10T15:00:00"}  # detalle dice vencida
    detalles = {"A-1": detalle_vencido}
    http = _canned_http(listados, detalles)

    res = scan_range(
        date(2026, 12, 14), date(2026, 12, 14), "T", CFG,
        http_get=http, hoy=date(2026, 12, 15),
    )

    assert res.candidatas == ()


def test_scan_range_incluye_cerradas_si_solo_vigentes_false():
    listados = {
        "14122026": [
            _item_listado("A-1", "sistema alpha cerrado", cierre="2026-12-10T15:00:00"),
        ],
    }
    detalles = {"A-1": _item_detalle("A-1", "alpha", ["81111800"])}
    http = _canned_http(listados, detalles)

    res = scan_range(
        date(2026, 12, 14), date(2026, 12, 14), "T", CFG,
        http_get=http, hoy=date(2026, 12, 15), solo_vigentes=False,
    )

    assert len(res.candidatas) == 1


# --- cache con estados ---

def test_estados_validos_contiene_los_seis():
    assert ESTADOS_VALIDOS == frozenset({
        "nueva", "descartada", "en_estudio", "ofertada", "ganada", "perdida",
    })


def test_load_cache_entries_devuelve_vacio_si_no_existe(tmp_path):
    assert load_cache_entries(tmp_path / "no-existe.json") == {}


def test_backward_compat_formato_viejo_migra_a_entries(tmp_path):
    """Formato viejo {codigos_vistos: [...]} se migra a entries estado=nueva."""
    path = tmp_path / "cache.json"
    path.write_text(
        '{"codigos_vistos": ["A-1", "B-2"], "ultimo_scan_fecha": "2026-12-15"}',
        encoding="utf-8",
    )
    entries = load_cache_entries(path)
    assert set(entries.keys()) == {"A-1", "B-2"}
    assert all(e.estado == ESTADO_NUEVA for e in entries.values())
    assert all(e.primero_visto is None for e in entries.values())
    # load_cache sigue devolviendo las keys
    assert load_cache(path) == {"A-1", "B-2"}


def test_save_cache_entries_roundtrip(tmp_path):
    path = tmp_path / "cache.json"
    entries = {
        "A-1": LicitacionCache(
            estado=ESTADO_EN_ESTUDIO,
            primero_visto=date(2026, 12, 10),
            ultima_clasificacion="HOT",
        ),
        "B-2": LicitacionCache(estado=ESTADO_NUEVA, primero_visto=date(2026, 12, 15)),
    }
    save_cache_entries(entries, path=path, ultimo_scan=date(2026, 12, 16))

    reloaded = load_cache_entries(path)
    assert reloaded["A-1"].estado == ESTADO_EN_ESTUDIO
    assert reloaded["A-1"].primero_visto == date(2026, 12, 10)
    assert reloaded["A-1"].ultima_clasificacion == "HOT"
    assert reloaded["B-2"].primero_visto == date(2026, 12, 15)
    assert load_ultimo_scan(path) == date(2026, 12, 16)


def test_save_cache_wrapper_preserva_estado_de_entries_existentes(tmp_path):
    """El wrapper viejo save_cache(set) no debe pisar el estado de entries ya marcadas."""
    path = tmp_path / "cache.json"
    save_cache_entries({
        "A-1": LicitacionCache(estado=ESTADO_DESCARTADA, primero_visto=date(2026, 12, 10)),
    }, path=path)

    # Usuario corre scan: A-1 ya estaba, B-2 es nueva
    save_cache({"A-1", "B-2"}, path=path, ultimo_scan=date(2026, 12, 16))

    reloaded = load_cache_entries(path)
    assert reloaded["A-1"].estado == ESTADO_DESCARTADA  # preservado
    assert reloaded["A-1"].primero_visto == date(2026, 12, 10)  # preservado
    assert reloaded["B-2"].estado == ESTADO_NUEVA  # default


def test_marcar_estado_cambia_el_estado(tmp_path):
    path = tmp_path / "cache.json"
    save_cache_entries({
        "A-1": LicitacionCache(
            estado=ESTADO_NUEVA,
            primero_visto=date(2026, 12, 10),
            ultima_clasificacion="HOT",
        ),
    }, path=path)

    resultado = marcar_estado("A-1", ESTADO_EN_ESTUDIO, path=path)
    assert resultado.estado == ESTADO_EN_ESTUDIO
    assert resultado.primero_visto == date(2026, 12, 10)  # preservado
    assert resultado.ultima_clasificacion == "HOT"  # preservado

    reloaded = load_cache_entries(path)
    assert reloaded["A-1"].estado == ESTADO_EN_ESTUDIO


def test_marcar_estado_crea_entry_si_no_existe(tmp_path):
    path = tmp_path / "cache.json"
    resultado = marcar_estado("NEW-1", ESTADO_DESCARTADA, path=path)
    assert resultado.estado == ESTADO_DESCARTADA
    assert load_cache_entries(path)["NEW-1"].estado == ESTADO_DESCARTADA


def test_marcar_estado_rechaza_estado_invalido(tmp_path):
    import pytest
    with pytest.raises(ValueError, match="invalido"):
        marcar_estado("A-1", "fulano", path=tmp_path / "cache.json")


def test_marcar_estado_preserva_ultimo_scan(tmp_path):
    path = tmp_path / "cache.json"
    save_cache_entries({}, path=path, ultimo_scan=date(2026, 12, 15))
    marcar_estado("A-1", ESTADO_EN_ESTUDIO, path=path)
    assert load_ultimo_scan(path) == date(2026, 12, 15)


def test_listar_por_estado_filtra(tmp_path):
    path = tmp_path / "cache.json"
    save_cache_entries({
        "A-1": LicitacionCache(estado=ESTADO_EN_ESTUDIO),
        "B-2": LicitacionCache(estado=ESTADO_NUEVA),
        "C-3": LicitacionCache(estado=ESTADO_EN_ESTUDIO),
    }, path=path)

    assert listar_por_estado(ESTADO_EN_ESTUDIO, path=path) == ["A-1", "C-3"]
    assert listar_por_estado(ESTADO_DESCARTADA, path=path) == []


def test_formato_nuevo_en_disco_tiene_estructura_esperada(tmp_path):
    path = tmp_path / "cache.json"
    save_cache_entries({
        "A-1": LicitacionCache(
            estado=ESTADO_EN_ESTUDIO,
            primero_visto=date(2026, 12, 10),
            ultima_clasificacion="HOT",
        ),
    }, path=path, ultimo_scan=date(2026, 12, 16))

    data = json.loads(path.read_text(encoding="utf-8"))
    assert "codigos" in data
    assert data["codigos"]["A-1"] == {
        "estado": "en_estudio",
        "primero_visto": "2026-12-10",
        "ultima_clasificacion": "HOT",
    }
    assert data["ultimo_scan_fecha"] == "2026-12-16"


# --- resto scan_range ---

def test_scan_range_multidia():
    listados = {
        "13122026": [_item_listado("A-1", "sistema alpha")],
        "14122026": [_item_listado("B-2", "sistema beta")],
    }
    detalles = {
        "A-1": _item_detalle("A-1", "alpha", ["81111800"]),
        "B-2": _item_detalle("B-2", "beta", ["43232900"], descripcion="desarrollo de software"),
    }
    http = _canned_http(listados, detalles)

    res = scan_range(date(2026, 12, 13), date(2026, 12, 14), "T", CFG, http_get=http, hoy=date(2026, 12, 13))

    assert len(res.candidatas) == 2
    assert len(res.stats_por_dia) == 2
    assert res.candidatas[0].clasificacion == HOT
    assert res.candidatas[1].clasificacion == HOT  # promocion por desarrollo
