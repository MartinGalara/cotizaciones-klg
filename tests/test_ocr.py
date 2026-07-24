from pathlib import Path

import pytest

from scripts.lib.ocr import render_scanned_pdf


FIX = Path(__file__).parent / "fixtures"


def test_render_scanned_pdf_devuelve_lista_de_pngs(tmp_path):
    paths = render_scanned_pdf(FIX / "sample_scanned.pdf", tmp_path, resolution=100)
    assert len(paths) == 3
    for p in paths:
        assert p.exists()
        assert p.suffix == ".png"
        assert p.stat().st_size > 0


def test_render_scanned_pdf_nombres_ordenados(tmp_path):
    paths = render_scanned_pdf(FIX / "sample_scanned.pdf", tmp_path, resolution=100)
    nombres = [p.name for p in paths]
    assert nombres == ["pag_01.png", "pag_02.png", "pag_03.png"]


def test_render_scanned_pdf_crea_dir_si_no_existe(tmp_path):
    out = tmp_path / "nuevo"
    assert not out.exists()
    paths = render_scanned_pdf(FIX / "sample_scanned.pdf", out, resolution=100)
    assert out.exists()
    assert len(paths) == 3


def test_render_scanned_pdf_pdf_inexistente_falla(tmp_path):
    with pytest.raises(FileNotFoundError):
        render_scanned_pdf(tmp_path / "noexiste.pdf", tmp_path, resolution=100)
