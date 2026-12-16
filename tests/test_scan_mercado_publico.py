"""Tests para scripts/scan_mercado_publico.py (helpers de reporte y carpetas inbox)."""
from __future__ import annotations

import datetime as dt
from pathlib import Path

from scripts.lib.mercado_publico import LicitacionDetalle
from scripts.lib.scanner import HOT, PRESENCIAL, WARM, Candidata
from scripts import scan_mercado_publico as cli


def _cand(codigo: str, nombre: str = "Sistema X", es_presencial: bool = False, clasif: str = HOT) -> Candidata:
    return Candidata(
        detalle=LicitacionDetalle(
            codigo=codigo, nombre=nombre, descripcion="desc",
            tipo="LE", moneda="CLP", monto_estimado=1_000_000.0,
            direccion_visita="", categorias_unspsc=("81111800",),
            comprador="Org Test", raw={},
        ),
        clasificacion=clasif,
        es_presencial=es_presencial,
        match_desarrollo=False,
    )


def test_carpeta_destino_formato_solo_numero():
    """Nombre de carpeta es solo el numero, sin codigo de licitacion."""
    p = cli._carpeta_destino(dt.date(2026, 12, 16), 3)
    assert p == cli.INBOX_DIR / "mp-2026-12-16" / "3"


def test_crear_carpetas_inbox_numeracion_continua_hot_y_warm(tmp_path, monkeypatch):
    """Numeracion continua 1..N sobre lista unificada HOT+WARM."""
    monkeypatch.setattr(cli, "INBOX_DIR", tmp_path / "inbox")
    numeradas = [
        _cand("A-1-LE26", clasif=HOT),
        _cand("B-2-LP26", clasif=HOT),
        _cand("C-3-L126", clasif=WARM),
        _cand("D-4-LE26", clasif=WARM),
    ]
    paths = cli._crear_carpetas_inbox(numeradas, dt.date(2026, 12, 16))

    assert len(paths) == 4
    assert [p.name for p in paths] == ["1", "2", "3", "4"]
    for p in paths:
        assert p.is_dir()
        assert p.parent.name == "mp-2026-12-16"


def test_estructura_es_dos_niveles_para_estimar():
    """La estructura inbox/mp-<fecha>/<N>/ debe tener exactamente 2 niveles bajo inbox/."""
    p = cli._carpeta_destino(dt.date(2026, 12, 16), 1)
    partes_bajo_inbox = p.relative_to(cli.INBOX_DIR).parts
    assert len(partes_bajo_inbox) == 2
    assert partes_bajo_inbox[0] == "mp-2026-12-16"  # <cliente>
    assert partes_bajo_inbox[1] == "1"              # <slug>


def test_crear_carpetas_idempotente(tmp_path, monkeypatch):
    monkeypatch.setattr(cli, "INBOX_DIR", tmp_path / "inbox")
    numeradas = [_cand("A-1-LE26")]
    cli._crear_carpetas_inbox(numeradas, dt.date(2026, 12, 16))
    cli._crear_carpetas_inbox(numeradas, dt.date(2026, 12, 16))  # no debe fallar


def test_render_candidata_md_sin_num_ni_destino():
    md = cli._render_candidata_md(_cand("A-1-LE26", nombre="Portal X"))
    assert "### [A-1-LE26] Portal X" in md
    assert "Pegar adjuntos en" not in md


def test_render_candidata_md_con_num_y_destino():
    dest = Path("inbox/mp-2026-12-16/1")
    md = cli._render_candidata_md(_cand("A-1-LE26", nombre="Portal X"), num=1, destino=dest)
    assert "### [1] [A-1-LE26] Portal X" in md
    assert "Pegar adjuntos en" in md
    assert "mp-2026-12-16" in md


def test_escape_html_cubre_metachars():
    assert cli._escape_html('<script>&"</script>') == "&lt;script&gt;&amp;&quot;&lt;/script&gt;"
    assert cli._escape_html(None) == ""


def test_card_html_tiene_link_ficha_y_destino():
    dest = Path("inbox/mp-2026-12-16/1")
    html = cli._card_html(_cand("A-1-LE26", nombre="Portal X"), num=1, destino=dest)
    assert 'class="num">#1' in html
    assert 'href="https://www.mercadopublico.cl' in html
    assert "mp-2026-12-16" in html
    assert 'copy-btn' in html


def test_card_html_sin_destino_no_muestra_boton_copiar():
    html = cli._card_html(_cand("A-1-LE26"))
    assert 'copy-btn' not in html


def test_card_html_presencial_marca_flag():
    html = cli._card_html(_cand("A-1-LE26", es_presencial=True, clasif=PRESENCIAL), cls="presencial")
    assert "PRESENCIAL - KLG no viable" in html
    assert 'class="card presencial"' in html
