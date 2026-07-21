import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FIX = ROOT / "tests" / "fixtures"


def _run(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)


def test_parse_docs_flatten_evita_colision_por_nombres_repetidos(tmp_path):
    """Dos docs con el mismo stem en subcarpetas distintas del inbox no deben pisarse."""
    inbox = tmp_path / "inbox" / "acme" / "portal"
    (inbox / "anexo-1").mkdir(parents=True)
    (inbox / "anexo-2").mkdir(parents=True)
    shutil.copy(FIX / "sample.md", inbox / "anexo-1" / "req.md")
    shutil.copy(FIX / "sample.md", inbox / "anexo-2" / "req.md")

    result = _run(
        [
            sys.executable, "-m", "scripts.parse_docs",
            str(inbox),
            "--cliente", "acme",
            "--slug", "portal",
            "--hoy", "2026-07-20",
            "--out-root", str(tmp_path / "estimaciones"),
        ],
        cwd=str(ROOT),
    )
    assert result.returncode == 0, result.stderr
    dest = tmp_path / "estimaciones" / "acme" / "2026-07-20-portal"
    assert (dest / "docs-originales" / "anexo-1_req.md").exists()
    assert (dest / "docs-originales" / "anexo-2_req.md").exists()
    assert (dest / "docs-normalizados" / "anexo-1_req.md").exists()
    assert (dest / "docs-normalizados" / "anexo-2_req.md").exists()


def test_parse_docs_crea_estructura_y_normaliza(tmp_path):
    inbox = tmp_path / "inbox" / "acme" / "portal"
    inbox.mkdir(parents=True)
    shutil.copy(FIX / "sample.md", inbox / "req.md")
    shutil.copy(FIX / "sample.docx", inbox / "anexo.docx")

    result = _run(
        [
            sys.executable, "-m", "scripts.parse_docs",
            str(inbox),
            "--cliente", "acme",
            "--slug", "portal",
            "--hoy", "2026-07-20",
            "--out-root", str(tmp_path / "estimaciones"),
        ],
        cwd=str(ROOT),
    )
    assert result.returncode == 0, result.stderr

    dest = tmp_path / "estimaciones" / "acme" / "2026-07-20-portal"
    assert (dest / "docs-originales" / "req.md").exists()
    assert (dest / "docs-originales" / "anexo.docx").exists()
    assert (dest / "docs-normalizados" / "req.md").exists()
    assert (dest / "docs-normalizados" / "anexo.md").exists()
    contenido = (dest / "docs-normalizados" / "anexo.md").read_text(encoding="utf-8")
    assert "Auth" in contenido


def test_parse_docs_falla_con_pdf_vacio(tmp_path):
    inbox = tmp_path / "inbox" / "acme" / "vacio"
    inbox.mkdir(parents=True)
    shutil.copy(FIX / "empty.pdf", inbox / "vacio.pdf")

    result = _run(
        [
            sys.executable, "-m", "scripts.parse_docs",
            str(inbox),
            "--cliente", "acme",
            "--slug", "vacio",
            "--hoy", "2026-07-20",
            "--out-root", str(tmp_path / "estimaciones"),
        ],
        cwd=str(ROOT),
    )
    assert result.returncode == 1
    assert "OCR fuera de scope" in result.stderr or "PDF sin texto" in result.stderr


def test_parse_docs_inbox_inexistente_falla(tmp_path):
    result = _run(
        [
            sys.executable, "-m", "scripts.parse_docs",
            str(tmp_path / "noexiste"),
            "--cliente", "acme",
            "--slug", "x",
            "--hoy", "2026-07-20",
            "--out-root", str(tmp_path / "estimaciones"),
        ],
        cwd=str(ROOT),
    )
    assert result.returncode == 1
