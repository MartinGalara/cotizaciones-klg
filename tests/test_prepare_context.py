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
