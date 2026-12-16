"""Tests para scripts/scan_mercado_publico.py (helpers de reporte y carpetas inbox)."""
from __future__ import annotations

import datetime as dt
from pathlib import Path

from scripts.lib.mercado_publico import LicitacionDetalle
from scripts.lib.scanner import HOT, PRESENCIAL, WARM, Candidata
from scripts import scan_mercado_publico as cli


STAMP = "2026-12-16_1136"


def _cand(codigo: str, nombre: str = "Sistema X", es_presencial: bool = False,
          clasif: str = HOT, fecha_cierre: str | None = None) -> Candidata:
    return Candidata(
        detalle=LicitacionDetalle(
            codigo=codigo, nombre=nombre, descripcion="desc",
            tipo="LE", moneda="CLP", monto_estimado=1_000_000.0,
            direccion_visita="", categorias_unspsc=("81111800",),
            comprador="Org Test", fecha_cierre=fecha_cierre, raw={},
        ),
        clasificacion=clasif,
        es_presencial=es_presencial,
        match_desarrollo=False,
    )


def test_nombre_lote_incluye_timestamp():
    assert cli._nombre_lote(STAMP) == "mp-2026-12-16_1136"


def test_carpeta_destino_formato_solo_numero_con_timestamp():
    """Nombre de carpeta es solo el numero, bajo mp-<fecha>_<HHMM>/."""
    p = cli._carpeta_destino(STAMP, 3)
    assert p == cli.INBOX_DIR / "mp-2026-12-16_1136" / "3"


def test_dos_scans_mismo_dia_no_colisionan():
    """Scans a horarios distintos del mismo dia producen carpetas distintas."""
    a = cli._carpeta_destino("2026-12-16_1011", 1)
    b = cli._carpeta_destino("2026-12-16_1136", 1)
    assert a != b
    assert a.parent.name == "mp-2026-12-16_1011"
    assert b.parent.name == "mp-2026-12-16_1136"


def test_crear_carpetas_inbox_numeracion_continua_hot_y_warm(tmp_path, monkeypatch):
    """Numeracion continua 1..N sobre lista unificada HOT+WARM."""
    monkeypatch.setattr(cli, "INBOX_DIR", tmp_path / "inbox")
    numeradas = [
        _cand("A-1-LE26", clasif=HOT),
        _cand("B-2-LP26", clasif=HOT),
        _cand("C-3-L126", clasif=WARM),
        _cand("D-4-LE26", clasif=WARM),
    ]
    paths = cli._crear_carpetas_inbox(numeradas, STAMP)

    assert len(paths) == 4
    assert [p.name for p in paths] == ["1", "2", "3", "4"]
    for p in paths:
        assert p.is_dir()
        assert p.parent.name == "mp-2026-12-16_1136"


def test_estructura_es_dos_niveles_para_estimar():
    """La estructura inbox/mp-<fecha>_<HHMM>/<N>/ debe tener exactamente 2 niveles bajo inbox/."""
    p = cli._carpeta_destino(STAMP, 1)
    partes_bajo_inbox = p.relative_to(cli.INBOX_DIR).parts
    assert len(partes_bajo_inbox) == 2
    assert partes_bajo_inbox[0] == "mp-2026-12-16_1136"
    assert partes_bajo_inbox[1] == "1"


def test_crear_carpetas_idempotente(tmp_path, monkeypatch):
    monkeypatch.setattr(cli, "INBOX_DIR", tmp_path / "inbox")
    numeradas = [_cand("A-1-LE26")]
    cli._crear_carpetas_inbox(numeradas, STAMP)
    cli._crear_carpetas_inbox(numeradas, STAMP)  # no debe fallar


def test_ordenar_por_urgencia_coloca_mas_cercanos_primero():
    cand_lejos = _cand("A", fecha_cierre="2027-02-15T15:00:00")
    cand_cerca = _cand("B", fecha_cierre="2026-12-20T15:00:00")
    cand_sin = _cand("C", fecha_cierre=None)
    ordenadas = cli._ordenar_por_urgencia([cand_lejos, cand_sin, cand_cerca])
    codigos = [c.detalle.codigo for c in ordenadas]
    assert codigos == ["B", "A", "C"]  # mas urgente primero, sin fecha al final


def test_fmt_cierre_muestra_dias_restantes():
    c = _cand("A", fecha_cierre="2026-12-20T15:00:00")
    out = cli._fmt_cierre(c.detalle, dt.date(2026, 12, 16))
    assert "2026-12-20" in out
    assert "4 dias" in out


def test_fmt_cierre_destaca_hoy_y_manana():
    hoy = dt.date(2026, 12, 16)
    c_hoy = _cand("A", fecha_cierre="2026-12-16T23:00:00")
    c_man = _cand("B", fecha_cierre="2026-12-17T15:00:00")
    c_ayer = _cand("C", fecha_cierre="2026-12-15T15:00:00")
    assert "cierra HOY" in cli._fmt_cierre(c_hoy.detalle, hoy)
    assert "cierra manana" in cli._fmt_cierre(c_man.detalle, hoy)
    assert "vencida" in cli._fmt_cierre(c_ayer.detalle, hoy)


def test_fmt_cierre_sin_fecha():
    c = _cand("A", fecha_cierre=None)
    assert cli._fmt_cierre(c.detalle, dt.date(2026, 12, 16)) == "sin fecha"


def test_render_candidata_md_sin_num_ni_destino():
    md = cli._render_candidata_md(_cand("A-1-LE26", nombre="Portal X"))
    assert "### [A-1-LE26] Portal X" in md
    assert "Pegar adjuntos en" not in md
    assert "Cierre:" in md


def test_render_candidata_md_con_num_y_destino():
    dest = Path("inbox/mp-2026-12-16_1136/1")
    md = cli._render_candidata_md(
        _cand("A-1-LE26", nombre="Portal X", fecha_cierre="2026-12-20T15:00:00"),
        num=1, destino=dest, hoy=dt.date(2026, 12, 16),
    )
    assert "### [1] [A-1-LE26] Portal X" in md
    assert "Pegar adjuntos en" in md
    assert "mp-2026-12-16_1136" in md
    assert "**Cierre: 2026-12-20 (4 dias)**" in md


def test_escape_html_cubre_metachars():
    assert cli._escape_html('<script>&"</script>') == "&lt;script&gt;&amp;&quot;&lt;/script&gt;"
    assert cli._escape_html(None) == ""


def test_card_html_tiene_link_ficha_y_destino():
    dest = Path("inbox/mp-2026-12-16_1136/1")
    html = cli._card_html(_cand("A-1-LE26", nombre="Portal X"), num=1, destino=dest)
    assert 'class="num">#1' in html
    assert 'href="https://www.mercadopublico.cl' in html
    assert "mp-2026-12-16_1136" in html
    assert 'copy-btn' in html
    assert 'Cierre:' in html


def test_card_html_marca_urgente_dentro_de_3_dias():
    html = cli._card_html(
        _cand("A", fecha_cierre="2026-12-18T15:00:00"),
        num=1, hoy=dt.date(2026, 12, 16),
    )
    assert "cierre urgente" in html


def test_card_html_marca_proximo_entre_4_y_7_dias():
    html = cli._card_html(
        _cand("A", fecha_cierre="2026-12-22T15:00:00"),
        num=1, hoy=dt.date(2026, 12, 16),
    )
    assert "cierre proximo" in html


def test_card_html_sin_destino_no_muestra_boton_copiar():
    html = cli._card_html(_cand("A-1-LE26"))
    assert 'copy-btn' not in html


def test_card_html_presencial_marca_flag():
    html = cli._card_html(_cand("A-1-LE26", es_presencial=True, clasif=PRESENCIAL), cls="presencial")
    assert "PRESENCIAL - KLG no viable" in html
    assert 'class="card presencial"' in html


# --- _cache_previa_filtrada (fix bug #2: procesadas no reaparecen) ---

class _Args:
    def __init__(self, no_cache=False, incluir_procesadas=False):
        self.no_cache = no_cache
        self.incluir_procesadas = incluir_procesadas


def _mock_entries(entries):
    """entries: {codigo: estado} -> dict de LicitacionCache fake (solo necesita .estado)."""
    from scripts.lib.scanner import LicitacionCache
    return {cod: LicitacionCache(estado=est) for cod, est in entries.items()}


def test_cache_previa_filtrada_excluye_procesadas_por_default(monkeypatch):
    monkeypatch.setattr(cli, "load_cache_entries", lambda: _mock_entries({
        "A-NUEVA": "nueva",
        "B-DESCARTADA": "descartada",
        "C-ESTUDIO": "en_estudio",
        "D-OFERTADA": "ofertada",
    }))

    excl = cli._cache_previa_filtrada(_Args())

    assert excl == {"B-DESCARTADA", "C-ESTUDIO", "D-OFERTADA"}
    assert "A-NUEVA" not in excl


def test_cache_previa_filtrada_no_cache_devuelve_vacio(monkeypatch):
    monkeypatch.setattr(cli, "load_cache_entries", lambda: _mock_entries({"B-DESCARTADA": "descartada"}))
    assert cli._cache_previa_filtrada(_Args(no_cache=True)) == set()


def test_cache_previa_filtrada_incluir_procesadas_devuelve_vacio(monkeypatch):
    monkeypatch.setattr(cli, "load_cache_entries", lambda: _mock_entries({"B-DESCARTADA": "descartada"}))
    assert cli._cache_previa_filtrada(_Args(incluir_procesadas=True)) == set()
