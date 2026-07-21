import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_fetch_fx_devuelve_json_con_cache_existente(tmp_path):
    cache = tmp_path / "fx-cache.json"
    cache.write_text(
        json.dumps({
            "fecha": "2026-07-20",
            "ars_blue": 1200.0,
            "ars_oficial": 900.0,
            "ars_mep": 1050.0,
            "uf_clp": 37000.0,
            "usd_clp": 950.0,
        }),
        encoding="utf-8",
    )
    result = subprocess.run(
        [
            sys.executable, "-m", "scripts.fetch_fx",
            "--hoy", "2026-07-20",
            "--cache", str(cache),
            "--config", str(ROOT / "catalogo" / "config.yaml"),
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    data = json.loads(result.stdout)
    assert data["ars_blue"] == 1200.0
    assert data["stale_days"] == 0
