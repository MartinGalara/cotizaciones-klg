import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def _sample_agent_output():
    return {
        "schema_version": 1,
        "cliente": "acme",
        "moneda_original": "ARS",
        "resumen_ejecutivo": "Portal de clientes con auth, dashboards y reportes.",
        "modulos": [
            {
                "nombre": "Autenticacion",
                "tareas": [
                    {"desc": "Login SSO", "perfil": "backend-sr", "horas_bajo": 20, "horas_alto": 40, "ai_agilizable_pct": 30, "ai_notas": "boilerplate"},
                    {"desc": "RBAC", "perfil": "backend-sr", "horas_bajo": 16, "horas_alto": 24, "ai_agilizable_pct": 0, "ai_notas": ""},
                ],
            },
            {
                "nombre": "Dashboards",
                "tareas": [
                    {"desc": "Widgets", "perfil": "frontend-ssr", "horas_bajo": 40, "horas_alto": 80, "ai_agilizable_pct": 40, "ai_notas": "scaffolding con IA"},
                ],
            },
        ],
        "supuestos": ["Se asume infra AWS provista"],
        "riesgos": ["Integracion con AD legacy"],
        "viabilidad": {"veredicto": "viable", "razones": "modulos estandar", "sugerencias": ""},
    }


def _sample_fx_cache():
    return {
        "fecha": "2026-07-20",
        "ars_blue": 1200.0,
        "ars_oficial": 900.0,
        "ars_mep": 1050.0,
        "uf_clp": 37000.0,
        "usd_clp": 950.0,
    }


def test_render_genera_dos_archivos(tmp_path):
    est = tmp_path / "estimaciones" / "acme" / "2026-07-20-portal"
    est.mkdir(parents=True)
    (est / "agent-output.json").write_text(json.dumps(_sample_agent_output()), encoding="utf-8")

    cat = tmp_path / "catalogo"
    cat.mkdir()
    (cat / "config.yaml").write_text(
        (ROOT / "catalogo" / "config.yaml").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    (cat / "fx-cache.json").write_text(json.dumps(_sample_fx_cache()), encoding="utf-8")

    result = subprocess.run(
        [
            sys.executable, "-m", "scripts.render_outputs",
            str(est),
            "--hoy", "2026-07-20",
            "--config", str(cat / "config.yaml"),
            "--catalogo-dir", str(cat),
            "--templates-dir", str(ROOT / "templates"),
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr

    externo = (est / "estimacion-externa.md").read_text(encoding="utf-8")
    interno = (est / "estimacion-interna.md").read_text(encoding="utf-8")

    # Externo: promedio unico por modulo (coherente con analisis competitivo).
    assert "Autenticacion" in externo
    assert "Login SSO" in externo
    assert "Horas" in externo
    # Promedio M1 (Auth) = (36+64)/2 = 50
    # Promedio M2 (Dashboards) = (40+80)/2 = 60
    # Total = (76+144)/2 = 110
    assert "| 50 |" in externo
    assert "| 60 |" in externo
    assert "**110**" in externo
    # Ni el bajo (76) ni el alto (144) deben aparecer en el externo.
    assert "76" not in externo
    assert "144" not in externo
    # Perfiles listados por modulo, no por tarea.
    assert "backend-sr" in externo
    assert "frontend-ssr" in externo

    # Interno: totales completos con rango + USD + costos.
    assert "USD KLG" in interno
    assert "Ahorro por IA" in interno
    assert "Viabilidad" in interno
    assert "1200" in interno or "ARS" in interno
    assert "1520" in interno
    assert "2880" in interno
    # Rango alto sigue en interno.
    assert "144" in interno


def test_render_falla_si_agent_output_malformado(tmp_path):
    est = tmp_path / "estimaciones" / "acme" / "2026-07-20-portal"
    est.mkdir(parents=True)
    (est / "agent-output.json").write_text('{"cliente": "x"}', encoding="utf-8")

    cat = tmp_path / "catalogo"
    cat.mkdir()
    (cat / "config.yaml").write_text(
        (ROOT / "catalogo" / "config.yaml").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    (cat / "fx-cache.json").write_text(json.dumps(_sample_fx_cache()), encoding="utf-8")

    result = subprocess.run(
        [
            sys.executable, "-m", "scripts.render_outputs",
            str(est),
            "--hoy", "2026-07-20",
            "--config", str(cat / "config.yaml"),
            "--catalogo-dir", str(cat),
            "--templates-dir", str(ROOT / "templates"),
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert result.returncode == 1


def test_render_marca_staleness_en_interno_cuando_cache_es_vieja(tmp_path):
    est = tmp_path / "estimaciones" / "acme" / "2026-07-25-portal"
    est.mkdir(parents=True)
    (est / "agent-output.json").write_text(json.dumps(_sample_agent_output()), encoding="utf-8")

    cat = tmp_path / "catalogo"
    cat.mkdir()
    (cat / "config.yaml").write_text(
        (ROOT / "catalogo" / "config.yaml").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    # Cache 5 dias vieja
    stale = dict(_sample_fx_cache())
    stale["fecha"] = "2026-07-20"
    (cat / "fx-cache.json").write_text(json.dumps(stale), encoding="utf-8")

    result = subprocess.run(
        [
            sys.executable, "-m", "scripts.render_outputs",
            str(est),
            "--hoy", "2026-07-25",
            "--config", str(cat / "config.yaml"),
            "--catalogo-dir", str(cat),
            "--templates-dir", str(ROOT / "templates"),
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    interno = (est / "estimacion-interna.md").read_text(encoding="utf-8")
    assert "5 dias de antiguedad" in interno


def test_render_aborta_cuando_cache_excede_max_days(tmp_path):
    est = tmp_path / "estimaciones" / "acme" / "2026-07-25-portal"
    est.mkdir(parents=True)
    (est / "agent-output.json").write_text(json.dumps(_sample_agent_output()), encoding="utf-8")

    cat = tmp_path / "catalogo"
    cat.mkdir()
    (cat / "config.yaml").write_text(
        (ROOT / "catalogo" / "config.yaml").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    stale = dict(_sample_fx_cache())
    stale["fecha"] = "2026-06-01"  # ~54 dias
    (cat / "fx-cache.json").write_text(json.dumps(stale), encoding="utf-8")

    result = subprocess.run(
        [
            sys.executable, "-m", "scripts.render_outputs",
            str(est),
            "--hoy", "2026-07-25",
            "--config", str(cat / "config.yaml"),
            "--catalogo-dir", str(cat),
            "--templates-dir", str(ROOT / "templates"),
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert result.returncode == 1


def test_render_muestra_seccion_vigencia_cuando_esta_seteada(tmp_path):
    est = tmp_path / "estimaciones" / "test" / "2026-07-24-v"
    est.mkdir(parents=True)
    output = _sample_agent_output()
    output["schema_version"] = 4
    output["vigencia"] = {"meses_desarrollo": 10, "meses_garantia": 5, "fecha_limite": "2026-12-31"}
    (est / "agent-output.json").write_text(json.dumps(output), encoding="utf-8")

    cat = tmp_path / "catalogo"
    cat.mkdir()
    (cat / "config.yaml").write_text(
        (ROOT / "catalogo" / "config.yaml").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    (cat / "fx-cache.json").write_text(json.dumps(_sample_fx_cache()), encoding="utf-8")

    result = subprocess.run(
        [
            sys.executable, "-m", "scripts.render_outputs",
            str(est),
            "--hoy", "2026-07-24",
            "--config", str(cat / "config.yaml"),
            "--catalogo-dir", str(cat),
            "--templates-dir", str(ROOT / "templates"),
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    interno = (est / "estimacion-interna.md").read_text(encoding="utf-8")
    assert "Vigencia" in interno
    assert "10" in interno
    assert "5" in interno
    assert "2026-12-31" in interno


def test_render_muestra_transferencia_codigo_fuente_cuando_true(tmp_path):
    est = tmp_path / "estimaciones" / "test" / "2026-07-24-t"
    est.mkdir(parents=True)
    output = _sample_agent_output()
    output["schema_version"] = 4
    output["transferencia_codigo_fuente"] = True
    (est / "agent-output.json").write_text(json.dumps(output), encoding="utf-8")

    cat = tmp_path / "catalogo"
    cat.mkdir()
    (cat / "config.yaml").write_text(
        (ROOT / "catalogo" / "config.yaml").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    (cat / "fx-cache.json").write_text(json.dumps(_sample_fx_cache()), encoding="utf-8")

    result = subprocess.run(
        [
            sys.executable, "-m", "scripts.render_outputs",
            str(est),
            "--hoy", "2026-07-24",
            "--config", str(cat / "config.yaml"),
            "--catalogo-dir", str(cat),
            "--templates-dir", str(ROOT / "templates"),
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    interno = (est / "estimacion-interna.md").read_text(encoding="utf-8")
    assert "Transferencia" in interno
    assert "codigo fuente" in interno.lower() or "código fuente" in interno.lower()


def test_render_muestra_sanity_warning_cuando_presupuesto_insuficiente(tmp_path):
    est = tmp_path / "estimaciones" / "test" / "2026-07-24-s"
    est.mkdir(parents=True)
    output = _sample_agent_output()
    output["schema_version"] = 4
    output["moneda_original"] = "ARS"
    output["precio_total_pliego"] = 1_000_000
    (est / "agent-output.json").write_text(json.dumps(output), encoding="utf-8")

    cat = tmp_path / "catalogo"
    cat.mkdir()
    (cat / "config.yaml").write_text(
        (ROOT / "catalogo" / "config.yaml").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    (cat / "fx-cache.json").write_text(json.dumps(_sample_fx_cache()), encoding="utf-8")

    result = subprocess.run(
        [
            sys.executable, "-m", "scripts.render_outputs",
            str(est),
            "--hoy", "2026-07-24",
            "--config", str(cat / "config.yaml"),
            "--catalogo-dir", str(cat),
            "--templates-dir", str(ROOT / "templates"),
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    interno = (est / "estimacion-interna.md").read_text(encoding="utf-8")
    assert "SANITY" in interno.upper() or "Rate implicito" in interno or "por debajo" in interno.lower()


def test_render_moneda_clp_muestra_fila_monto(tmp_path):
    est = tmp_path / "estimaciones" / "test" / "2026-07-24-c"
    est.mkdir(parents=True)
    output = _sample_agent_output()
    output["schema_version"] = 4
    output["moneda_original"] = "CLP"
    (est / "agent-output.json").write_text(json.dumps(output), encoding="utf-8")

    cat = tmp_path / "catalogo"
    cat.mkdir()
    (cat / "config.yaml").write_text(
        (ROOT / "catalogo" / "config.yaml").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    (cat / "fx-cache.json").write_text(json.dumps(_sample_fx_cache()), encoding="utf-8")

    result = subprocess.run(
        [
            sys.executable, "-m", "scripts.render_outputs",
            str(est),
            "--hoy", "2026-07-24",
            "--config", str(cat / "config.yaml"),
            "--catalogo-dir", str(cat),
            "--templates-dir", str(ROOT / "templates"),
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    interno = (est / "estimacion-interna.md").read_text(encoding="utf-8")
    assert "CLP" in interno
