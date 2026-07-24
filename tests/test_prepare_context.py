import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def _prep_estimacion(tmp_path):
    est = tmp_path / "estimaciones" / "acme" / "2026-07-20-portal"
    (est / "docs-originales").mkdir(parents=True)
    (est / "docs-normalizados").mkdir(parents=True)
    (est / "docs-normalizados" / "req.md").write_text("# Req\n\n- Login\n", encoding="utf-8")
    return est


def _prep_catalogo(tmp_path):
    cat = tmp_path / "catalogo"
    cat.mkdir()
    (cat / "modulos-tipicos.md").write_text("# Modulos tipicos\n\n- Auth: 40-80h\n", encoding="utf-8")
    (cat / "ajustes-por-cliente.md").write_text("# Ajustes\n\nacme: +20% en integracion\n", encoding="utf-8")
    (cat / "aprendizajes.md").write_text("# Aprendizajes\n\nNinguno aun.\n", encoding="utf-8")
    (cat / "fx-cache.json").write_text(json.dumps({
        "fecha": "2026-07-20",
        "ars_blue": 1200.0,
        "ars_oficial": 900.0,
        "uf_clp": 37000.0,
        "usd_clp": 950.0,
    }), encoding="utf-8")
    return cat


def test_prepare_context_arma_archivo(tmp_path):
    est = _prep_estimacion(tmp_path)
    cat = _prep_catalogo(tmp_path)
    cfg = cat / "config.yaml"
    cfg.write_text(
        (ROOT / "catalogo" / "config.yaml").read_text(encoding="utf-8"),
        encoding="utf-8",
    )

    result = subprocess.run(
        [
            sys.executable, "-m", "scripts.prepare_context",
            str(est),
            "--hoy", "2026-07-20",
            "--config", str(cfg),
            "--catalogo-dir", str(cat),
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    contexto = (est / "contexto.md").read_text(encoding="utf-8")
    assert "acme" in contexto
    assert "Modulos tipicos" in contexto
    assert "Aprendizajes" in contexto
    assert "ars_blue" in contexto or "1200" in contexto
    assert "req.md" in contexto or "Login" in contexto


def test_prepare_context_incluye_tabla_de_roles_desde_frontmatter(tmp_path):
    est = _prep_estimacion(tmp_path)
    (est / "docs-normalizados" / "req.md").write_text(
        "---\nrol: sustancial\ntipo: pdf-texto\norigen: req.pdf\n---\n\n# Req\n\n- Login\n",
        encoding="utf-8",
    )
    (est / "docs-normalizados" / "escaneado.md").write_text(
        "---\nrol: sustancial\ntipo: pdf-escaneado\norigen: escaneado.pdf\npaginas: 5\n---\n\n⚠ Escaneado\n",
        encoding="utf-8",
    )
    cat = _prep_catalogo(tmp_path)
    cfg = cat / "config.yaml"
    cfg.write_text(
        (ROOT / "catalogo" / "config.yaml").read_text(encoding="utf-8"),
        encoding="utf-8",
    )

    result = subprocess.run(
        [
            sys.executable, "-m", "scripts.prepare_context",
            str(est),
            "--hoy", "2026-07-24",
            "--config", str(cfg),
            "--catalogo-dir", str(cat),
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    contexto = (est / "contexto.md").read_text(encoding="utf-8")
    assert "Rol de documentos" in contexto or "rol:" in contexto
    assert "req.md" in contexto
    assert "escaneado.md" in contexto
    assert "pdf-texto" in contexto
    assert "pdf-escaneado" in contexto


def test_prepare_context_carga_normativa_chilena_si_hay_uf_o_clp(tmp_path):
    est = _prep_estimacion(tmp_path)
    (est / "docs-normalizados" / "req.md").write_text(
        "---\nrol: sustancial\ntipo: pdf-texto\norigen: req.pdf\n---\n\n"
        "Presupuesto: 1650 UF (Unidades de Fomento).\n",
        encoding="utf-8",
    )
    cat = _prep_catalogo(tmp_path)
    (cat / "normativa-chilena.md").write_text("# Normativa chilena\n\nLey 19.886 — Compras Publicas.\n", encoding="utf-8")
    cfg = cat / "config.yaml"
    cfg.write_text(
        (ROOT / "catalogo" / "config.yaml").read_text(encoding="utf-8"),
        encoding="utf-8",
    )

    result = subprocess.run(
        [
            sys.executable, "-m", "scripts.prepare_context",
            str(est),
            "--hoy", "2026-07-24",
            "--config", str(cfg),
            "--catalogo-dir", str(cat),
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    contexto = (est / "contexto.md").read_text(encoding="utf-8")
    assert "Normativa chilena" in contexto or "Ley 19.886" in contexto
