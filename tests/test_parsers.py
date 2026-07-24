from pathlib import Path

import pytest

from scripts.lib.parsers import (
    parse_document,
    UnsupportedFormatError,
    EmptyDocumentError,
)


FIX = Path(__file__).parent / "fixtures"


def test_parse_md_retorna_contenido_como_esta():
    out = parse_document(FIX / "sample.md")
    assert "Licitacion MD" in out
    assert "Punto 1" in out


def test_parse_txt_encapsula_en_bloque_de_texto():
    out = parse_document(FIX / "sample.txt")
    assert "Licitacion en texto plano." in out
    assert "Linea 2." in out


def test_parse_pdf_extrae_texto():
    out = parse_document(FIX / "sample.pdf")
    assert "Licitacion de prueba" in out
    assert "Login SSO" in out


def test_parse_docx_extrae_headings_y_bullets():
    out = parse_document(FIX / "sample.docx")
    assert "Licitacion Word" in out
    assert "Auth" in out
    assert "Reportes" in out


def test_parse_docx_extrae_tablas():
    out = parse_document(FIX / "sample.docx")
    assert "| ID | Descripcion |" in out
    assert "| R1 | Login MFA |" in out
    assert "| R2 | Export CSV |" in out


def test_parse_xlsx_convierte_a_tabla_markdown():
    out = parse_document(FIX / "sample.xlsx")
    assert "Requerimientos" in out
    assert "Login con MFA" in out
    assert "|" in out


def test_parse_pdf_vacio_retorna_marker():
    """PDFs sin texto extraible ya no lanzan EmptyDocumentError, retornan marker."""
    from scripts.lib.parsers import SCANNED_PDF_MARKER
    out = parse_document(FIX / "empty.pdf")
    assert out == SCANNED_PDF_MARKER


def test_parse_scanned_pdf_tambien_retorna_marker():
    from scripts.lib.parsers import SCANNED_PDF_MARKER
    out = parse_document(FIX / "sample_scanned.pdf")
    assert out == SCANNED_PDF_MARKER


def test_parse_pdf_con_texto_sigue_devolviendo_string():
    """El PDF con texto real debe seguir dando texto normalizado."""
    out = parse_document(FIX / "sample.pdf")
    assert "Licitacion de prueba" in out or "Login SSO" in out


def test_parse_extension_no_soportada_falla(tmp_path):
    f = tmp_path / "x.doc"
    f.write_text("x")
    with pytest.raises(UnsupportedFormatError):
        parse_document(f)
