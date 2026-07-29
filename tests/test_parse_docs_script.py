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
    dest = tmp_path / "estimaciones" / "2026-07-20" / "acme" / "portal"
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

    dest = tmp_path / "estimaciones" / "2026-07-20" / "acme" / "portal"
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


def test_parse_docs_escenario_torres_del_paine_filtra_y_prioriza(tmp_path):
    """Escenario: EETT.pdf legible + ESPECIFICACIONES.pdf escaneado + ANEXO_1.docx + Decreto.pdf.
    Resultado esperado: solo EETT en docs-normalizados, resto excluido con motivo."""
    inbox = tmp_path / "inbox" / "torres-paine" / "gestion"
    inbox.mkdir(parents=True)
    shutil.copy(FIX / "sample.pdf", inbox / "EETT-4589-12-LE26.pdf")  # legible
    shutil.copy(FIX / "sample_scanned.pdf", inbox / "ESPECIFICACIONES_TECNICAS_4589-12-LE26_0001.pdf")  # escaneado, redundante
    shutil.copy(FIX / "sample.docx", inbox / "ANEXO_1_identificacion.docx")  # plantilla
    shutil.copy(FIX / "sample.md", inbox / "Decreto_A-511.md")  # administrativo

    result = _run(
        [
            sys.executable, "-m", "scripts.parse_docs",
            str(inbox),
            "--cliente", "torres-paine",
            "--slug", "gestion",
            "--hoy", "2026-07-24",
            "--out-root", str(tmp_path / "estimaciones"),
        ],
        cwd=str(ROOT),
    )
    assert result.returncode == 0, result.stderr
    dest = tmp_path / "estimaciones" / "2026-07-24" / "torres-paine" / "gestion"
    assert (dest / "docs-normalizados" / "EETT-4589-12-LE26.md").exists()
    # Escaneado no normalizado (omitido por redundancia)
    assert not (dest / "docs-normalizados" / "ESPECIFICACIONES_TECNICAS_4589-12-LE26_0001.md").exists()
    # Plantilla y administrativo no normalizados
    assert not (dest / "docs-normalizados" / "ANEXO_1_identificacion.md").exists()
    assert not (dest / "docs-normalizados" / "Decreto_A-511.md").exists()
    # Pero los 4 originales sí están en docs-originales
    assert (dest / "docs-originales" / "EETT-4589-12-LE26.pdf").exists()
    assert (dest / "docs-originales" / "ANEXO_1_identificacion.docx").exists()
    assert (dest / "docs-originales" / "ESPECIFICACIONES_TECNICAS_4589-12-LE26_0001.pdf").exists()
    assert (dest / "docs-originales" / "Decreto_A-511.md").exists()
    # Frontmatter YAML del EETT:
    contenido = (dest / "docs-normalizados" / "EETT-4589-12-LE26.md").read_text(encoding="utf-8")
    assert contenido.startswith("---\n")
    assert "rol: sustancial" in contenido
    assert "tipo: pdf-texto" in contenido


def test_parse_docs_incluir_todo_procesa_plantillas(tmp_path):
    inbox = tmp_path / "inbox" / "test" / "case"
    inbox.mkdir(parents=True)
    shutil.copy(FIX / "sample.docx", inbox / "ANEXO_1_identificacion.docx")

    result = _run(
        [
            sys.executable, "-m", "scripts.parse_docs",
            str(inbox),
            "--cliente", "test", "--slug", "case", "--hoy", "2026-07-24",
            "--out-root", str(tmp_path / "estimaciones"),
            "--incluir-todo",
        ],
        cwd=str(ROOT),
    )
    assert result.returncode == 0, result.stderr
    dest = tmp_path / "estimaciones" / "2026-07-24" / "test" / "case"
    assert (dest / "docs-normalizados" / "ANEXO_1_identificacion.md").exists()
    contenido = (dest / "docs-normalizados" / "ANEXO_1_identificacion.md").read_text(encoding="utf-8")
    assert "rol: plantilla" in contenido


def test_parse_docs_pdf_escaneado_renderiza_paginas_y_escribe_puente(tmp_path):
    inbox = tmp_path / "inbox" / "test" / "case"
    inbox.mkdir(parents=True)
    shutil.copy(FIX / "sample_scanned.pdf", inbox / "escaneado.pdf")

    result = _run(
        [
            sys.executable, "-m", "scripts.parse_docs",
            str(inbox),
            "--cliente", "test", "--slug", "case", "--hoy", "2026-07-24",
            "--out-root", str(tmp_path / "estimaciones"),
        ],
        cwd=str(ROOT),
    )
    assert result.returncode == 0, result.stderr
    dest = tmp_path / "estimaciones" / "2026-07-24" / "test" / "case"
    puente = dest / "docs-normalizados" / "escaneado.md"
    assert puente.exists()
    contenido = puente.read_text(encoding="utf-8")
    assert "tipo: pdf-escaneado" in contenido
    assert "paginas: 3" in contenido
    pages_dir = dest / "docs-normalizados" / "escaneado_pages"
    assert pages_dir.exists()
    assert (pages_dir / "pag_01.png").exists()
    assert (pages_dir / "pag_02.png").exists()
    assert (pages_dir / "pag_03.png").exists()


def test_parse_docs_sin_priorizacion_procesa_escaneados_redundantes(tmp_path):
    """Con --sin-priorizacion, un escaneado redundante NO se omite."""
    inbox = tmp_path / "inbox" / "test" / "case"
    inbox.mkdir(parents=True)
    shutil.copy(FIX / "sample.pdf", inbox / "EETT-4589-12-LE26.pdf")  # legible
    shutil.copy(FIX / "sample_scanned.pdf", inbox / "ESPECIFICACIONES_TECNICAS_4589-12-LE26_0001.pdf")  # escaneado (redundante en modo default)

    result = _run(
        [
            sys.executable, "-m", "scripts.parse_docs",
            str(inbox),
            "--cliente", "test", "--slug", "case", "--hoy", "2026-07-24",
            "--out-root", str(tmp_path / "estimaciones"),
            "--sin-priorizacion",
        ],
        cwd=str(ROOT),
    )
    assert result.returncode == 0, result.stderr
    dest = tmp_path / "estimaciones" / "2026-07-24" / "test" / "case"
    # Ambos docs están normalizados (el escaneado ya no se omite)
    assert (dest / "docs-normalizados" / "EETT-4589-12-LE26.md").exists()
    assert (dest / "docs-normalizados" / "ESPECIFICACIONES_TECNICAS_4589-12-LE26_0001.md").exists()
    # El escaneado tiene sus PNGs de páginas
    pages_dir = dest / "docs-normalizados" / "ESPECIFICACIONES_TECNICAS_4589-12-LE26_0001_pages"
    assert pages_dir.exists()
    assert (pages_dir / "pag_01.png").exists()
