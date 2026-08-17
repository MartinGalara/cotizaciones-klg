from pathlib import Path
import pytest
from pydantic import ValidationError

from scripts.lib.schema import (
    load_config,
    parse_agent_output,
    Config,
    AgentOutput,
    Modulo,
    Tarea,
    Viabilidad,
)


def _config_yaml_completo() -> str:
    return (
        "rate_klg_usd: 20.0\n"
        "costo_klg_usd: 13.0\n"
        "margen_partner_sugerido: [0.15, 0.20, 0.25]\n"
        "viabilidad_margen_min: 0.25\n"
        "impuestos_reserva_pct: 0.20\n"
        "partner_reserva_pct: 0.30\n"
        "endpoints:\n"
        "  ars_dolarapi: 'https://dolarapi.com/v1/dolares'\n"
        "  uf_mindicador: 'https://mindicador.cl/api/uf'\n"
        "  dolar_mindicador: 'https://mindicador.cl/api/dolar'\n"
        "fx_cache_max_days: 7\n"
        "schema_version: 4\n"
    )


def test_load_config_reads_yaml(tmp_path):
    cfg_file = tmp_path / "config.yaml"
    cfg_file.write_text(_config_yaml_completo(), encoding="utf-8")
    cfg = load_config(cfg_file)
    assert cfg.rate_klg_usd == 20.0
    assert cfg.costo_klg_usd == 13.0
    assert cfg.margen_partner_sugerido == [0.15, 0.20, 0.25]
    assert cfg.viabilidad_margen_min == 0.25
    assert cfg.fx_cache_max_days == 7
    assert cfg.endpoints["dolar_mindicador"] == "https://mindicador.cl/api/dolar"


def test_load_config_falla_si_falta_endpoint_requerido(tmp_path):
    cfg_file = tmp_path / "config.yaml"
    cfg_file.write_text(
        "rate_klg_usd: 20.0\n"
        "costo_klg_usd: 13.0\n"
        "margen_partner_sugerido: [0.15, 0.20, 0.25]\n"
        "viabilidad_margen_min: 0.25\n"
        "endpoints:\n"
        "  ars_dolarapi: 'https://dolarapi.com/v1/dolares'\n"
        "  uf_mindicador: 'https://mindicador.cl/api/uf'\n"
        "fx_cache_max_days: 7\n"
        "schema_version: 2\n",
        encoding="utf-8",
    )
    with pytest.raises(ValidationError, match="dolar_mindicador"):
        load_config(cfg_file)


def test_load_config_schema_version_mayor_al_soportado_falla(tmp_path):
    cfg_file = tmp_path / "config.yaml"
    cfg_file.write_text(_config_yaml_completo().replace("schema_version: 4", "schema_version: 6"), encoding="utf-8")
    with pytest.raises(ValidationError):
        load_config(cfg_file)


def test_load_config_reservas_que_superan_100_fallan(tmp_path):
    cfg_file = tmp_path / "config.yaml"
    cfg_file.write_text(
        _config_yaml_completo()
        .replace("impuestos_reserva_pct: 0.20", "impuestos_reserva_pct: 0.60")
        .replace("partner_reserva_pct: 0.30", "partner_reserva_pct: 0.50"),
        encoding="utf-8",
    )
    with pytest.raises(ValidationError, match="deja 0%"):
        load_config(cfg_file)


def test_load_config_reservas_default_20_y_30_cuando_yaml_no_las_incluye(tmp_path):
    cfg_file = tmp_path / "config.yaml"
    # YAML sin las nuevas claves — deberian tomar defaults.
    cfg_file.write_text(
        "rate_klg_usd: 20.0\n"
        "costo_klg_usd: 13.0\n"
        "margen_partner_sugerido: [0.15, 0.20, 0.25]\n"
        "viabilidad_margen_min: 0.25\n"
        "endpoints:\n"
        "  ars_dolarapi: 'x'\n"
        "  uf_mindicador: 'y'\n"
        "  dolar_mindicador: 'z'\n"
        "fx_cache_max_days: 7\n"
        "schema_version: 3\n",
        encoding="utf-8",
    )
    cfg = load_config(cfg_file)
    assert cfg.impuestos_reserva_pct == 0.20
    assert cfg.partner_reserva_pct == 0.30


def test_load_config_missing_field_fails(tmp_path):
    cfg_file = tmp_path / "config.yaml"
    cfg_file.write_text("rate_klg_usd: 20.0\n", encoding="utf-8")
    with pytest.raises(ValidationError):
        load_config(cfg_file)


def test_parse_agent_output_minimal_valid():
    raw = {
        "schema_version": 1,
        "cliente": "acme",
        "moneda_original": "USD",
        "resumen_ejecutivo": "Portal de clientes con auth y dashboards.",
        "modulos": [
            {
                "nombre": "Auth",
                "tareas": [
                    {
                        "desc": "Login SSO",
                        "perfil": "backend-sr",
                        "horas_bajo": 24,
                        "horas_alto": 40,
                        "ai_agilizable_pct": 30,
                        "ai_notas": "boilerplate",
                    }
                ],
            }
        ],
        "supuestos": ["Se asume OAuth existente"],
        "riesgos": ["Integracion con AD legacy"],
        "viabilidad": {
            "veredicto": "viable",
            "razones": "Modulos estandar",
            "sugerencias": "",
        },
    }
    out = parse_agent_output(raw)
    assert out.cliente == "acme"
    assert out.moneda_original == "USD"
    assert len(out.modulos) == 1
    assert out.modulos[0].tareas[0].horas_bajo == 24
    assert out.viabilidad.veredicto == "viable"


def test_parse_agent_output_bajo_mayor_que_alto_falla():
    raw_dict = {
        "schema_version": 1,
        "cliente": "acme",
        "moneda_original": "USD",
        "resumen_ejecutivo": "x",
        "modulos": [
            {
                "nombre": "M1",
                "tareas": [
                    {
                        "desc": "t",
                        "perfil": "backend-sr",
                        "horas_bajo": 50,
                        "horas_alto": 40,
                        "ai_agilizable_pct": 0,
                        "ai_notas": "",
                    }
                ],
            }
        ],
        "supuestos": [],
        "riesgos": [],
        "viabilidad": {"veredicto": "viable", "razones": "", "sugerencias": ""},
    }
    with pytest.raises(ValidationError):
        parse_agent_output(raw_dict)


def test_parse_agent_output_veredicto_invalido_falla():
    raw_dict = {
        "schema_version": 1,
        "cliente": "acme",
        "moneda_original": "USD",
        "resumen_ejecutivo": "x",
        "modulos": [
            {
                "nombre": "M1",
                "tareas": [
                    {
                        "desc": "t",
                        "perfil": "backend-sr",
                        "horas_bajo": 10,
                        "horas_alto": 20,
                        "ai_agilizable_pct": 0,
                        "ai_notas": "",
                    }
                ],
            }
        ],
        "supuestos": [],
        "riesgos": [],
        "viabilidad": {"veredicto": "quiza", "razones": "", "sugerencias": ""},
    }
    with pytest.raises(ValidationError):
        parse_agent_output(raw_dict)


def test_parse_agent_output_moneda_invalida_falla():
    raw_dict = {
        "schema_version": 1,
        "cliente": "acme",
        "moneda_original": "EUR",
        "resumen_ejecutivo": "x",
        "modulos": [
            {
                "nombre": "M1",
                "tareas": [
                    {
                        "desc": "t",
                        "perfil": "backend-sr",
                        "horas_bajo": 10,
                        "horas_alto": 20,
                        "ai_agilizable_pct": 0,
                        "ai_notas": "",
                    }
                ],
            }
        ],
        "supuestos": [],
        "riesgos": [],
        "viabilidad": {"veredicto": "viable", "razones": "", "sugerencias": ""},
    }
    with pytest.raises(ValidationError):
        parse_agent_output(raw_dict)


def test_parse_agent_output_ai_pct_fuera_de_rango_falla():
    raw_dict = {
        "schema_version": 1,
        "cliente": "acme",
        "moneda_original": "USD",
        "resumen_ejecutivo": "x",
        "modulos": [
            {
                "nombre": "M1",
                "tareas": [
                    {
                        "desc": "t",
                        "perfil": "backend-sr",
                        "horas_bajo": 10,
                        "horas_alto": 20,
                        "ai_agilizable_pct": 150,
                        "ai_notas": "",
                    }
                ],
            }
        ],
        "supuestos": [],
        "riesgos": [],
        "viabilidad": {"veredicto": "viable", "razones": "", "sugerencias": ""},
    }
    with pytest.raises(ValidationError):
        parse_agent_output(raw_dict)


def _minimal_raw(**overrides):
    base = {
        "schema_version": 2,
        "cliente": "acme",
        "moneda_original": "USD",
        "resumen_ejecutivo": "test",
        "modulos": [
            {
                "nombre": "M1",
                "tareas": [
                    {
                        "desc": "t",
                        "perfil": "backend-sr",
                        "horas_bajo": 10,
                        "horas_alto": 20,
                        "ai_agilizable_pct": 0,
                        "ai_notas": "",
                    }
                ],
            }
        ],
        "supuestos": [],
        "riesgos": [],
        "viabilidad": {"veredicto": "viable", "razones": "", "sugerencias": ""},
    }
    base.update(overrides)
    return base


def test_parse_agent_output_v1_sigue_siendo_valido():
    """Backwards-compat: schema_version=1 sin campos nuevos parsea con defaults."""
    raw = _minimal_raw(schema_version=1)
    out = parse_agent_output(raw)
    assert out.schema_version == 1
    assert out.modelo_comercial == "proyecto"
    assert out.bolsa_total_horas is None
    assert out.supuestos_internos == []
    assert out.riesgos_internos == []
    assert out.modulos[0].compromiso_horas is None


def test_parse_agent_output_v2_con_bolsa_de_horas():
    raw = _minimal_raw(
        schema_version=2,
        modelo_comercial="bolsa-de-horas",
        bolsa_total_horas=5760,
        supuestos_internos=["KLG cubre el equipo minimo"],
        riesgos_internos=["Costo de oportunidad"],
    )
    raw["modulos"][0]["compromiso_horas"] = 15
    out = parse_agent_output(raw)
    assert out.modelo_comercial == "bolsa-de-horas"
    assert out.bolsa_total_horas == 5760
    assert out.modulos[0].compromiso_horas == 15
    assert out.supuestos_internos == ["KLG cubre el equipo minimo"]
    assert out.riesgos_internos == ["Costo de oportunidad"]


def test_parse_agent_output_modelo_comercial_invalido_falla():
    raw = _minimal_raw(schema_version=2, modelo_comercial="bolsa-magica")
    with pytest.raises(ValidationError):
        parse_agent_output(raw)


def test_parse_agent_output_bolsa_total_horas_negativo_falla():
    raw = _minimal_raw(schema_version=2, bolsa_total_horas=-100)
    with pytest.raises(ValidationError):
        parse_agent_output(raw)


def test_parse_agent_output_schema_version_mayor_al_soportado_falla():
    raw = _minimal_raw(schema_version=99)
    with pytest.raises(ValidationError):
        parse_agent_output(raw)


def test_parse_agent_output_compromiso_horas_negativo_falla():
    raw = _minimal_raw(schema_version=2)
    raw["modulos"][0]["compromiso_horas"] = -1
    with pytest.raises(ValidationError):
        parse_agent_output(raw)


def test_parse_agent_output_moneda_clp_es_valida():
    raw = _minimal_raw(schema_version=4, moneda_original="CLP")
    out = parse_agent_output(raw)
    assert out.moneda_original == "CLP"


def test_parse_agent_output_v4_con_vigencia_completa():
    raw = _minimal_raw(schema_version=4)
    raw["vigencia"] = {"meses_desarrollo": 10, "meses_garantia": 5, "fecha_limite": "2026-12-31"}
    out = parse_agent_output(raw)
    assert out.vigencia.meses_desarrollo == 10
    assert out.vigencia.meses_garantia == 5
    assert out.vigencia.fecha_limite == "2026-12-31"


def test_parse_agent_output_v4_con_vigencia_solo_fecha():
    raw = _minimal_raw(schema_version=4)
    raw["vigencia"] = {"fecha_limite": "2026-12-31"}
    out = parse_agent_output(raw)
    assert out.vigencia.meses_desarrollo is None
    assert out.vigencia.meses_garantia is None
    assert out.vigencia.fecha_limite == "2026-12-31"


def test_parse_agent_output_v4_convenio_marco_y_transferencia():
    raw = _minimal_raw(
        schema_version=4,
        convenio_marco="2239-19-LR23",
        transferencia_codigo_fuente=True,
    )
    out = parse_agent_output(raw)
    assert out.convenio_marco == "2239-19-LR23"
    assert out.transferencia_codigo_fuente is True


def test_parse_agent_output_v4_defaults_backwards_compat():
    """v3 sin campos nuevos parsea con defaults."""
    raw = _minimal_raw(schema_version=3)
    out = parse_agent_output(raw)
    assert out.vigencia is None
    assert out.convenio_marco is None
    assert out.transferencia_codigo_fuente is False


def test_parse_agent_output_vigencia_meses_negativo_falla():
    raw = _minimal_raw(schema_version=4)
    raw["vigencia"] = {"meses_desarrollo": -1}
    with pytest.raises(ValidationError):
        parse_agent_output(raw)


def test_parse_agent_output_v6_sigue_fallando():
    raw = _minimal_raw(schema_version=6)
    with pytest.raises(ValidationError):
        parse_agent_output(raw)


def test_parse_agent_output_v5_con_campos_sdd_valido():
    """Schema v5 acepta los campos SDD nuevos (sdd_reduccion_pct por tarea, bloqueantes_sdd top-level)."""
    raw = _minimal_raw(schema_version=5)
    raw["sdd_viabilidad"] = "restringido"
    raw["bloqueantes_sdd"] = ["B3: docs en plantilla institucional", "B4: metodologia Scrum obligatoria"]
    raw["sdd_notas"] = "SDD aplica con re-formateo de docs al final."
    # Agregar campos SDD a las tareas
    for modulo in raw["modulos"]:
        for tarea in modulo["tareas"]:
            tarea["sdd_reduccion_pct"] = 40
            tarea["sdd_notas"] = "CRUD generado desde OpenAPI."
    out = parse_agent_output(raw)
    assert out.sdd_viabilidad == "restringido"
    assert len(out.bloqueantes_sdd) == 2
    assert out.modulos[0].tareas[0].sdd_reduccion_pct == 40


def test_parse_agent_output_v4_sigue_valido_sin_campos_sdd():
    """Back-compat: agent-output v4 (sin campos SDD) sigue validando; los defaults son seguros."""
    raw = _minimal_raw(schema_version=4)
    out = parse_agent_output(raw)
    assert out.sdd_viabilidad == "viable"
    assert out.bloqueantes_sdd == []
    assert out.modulos[0].tareas[0].sdd_reduccion_pct == 0


def test_tarea_sdd_reduccion_pct_fuera_de_rango_falla():
    """sdd_reduccion_pct debe estar en [0, 70]."""
    raw = _minimal_raw(schema_version=5)
    raw["modulos"][0]["tareas"][0]["sdd_reduccion_pct"] = 80
    with pytest.raises(ValidationError):
        parse_agent_output(raw)
