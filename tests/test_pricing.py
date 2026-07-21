import pytest

from scripts.lib.pricing import (
    calcular_totales,
    convertir_a_moneda_original,
    FxSnapshot,
    TotalesModulo,
)
from scripts.lib.schema import (
    AgentOutput,
    Config,
    Modulo,
    Tarea,
    Viabilidad,
)


def _cfg():
    return Config(
        rate_klg_usd=20.0,
        costo_klg_usd=13.0,
        margen_partner_sugerido=[0.15, 0.20, 0.25],
        viabilidad_margen_min=0.25,
        endpoints={"ars_dolarapi": "x", "uf_mindicador": "y", "dolar_mindicador": "z"},
        fx_cache_max_days=7,
        schema_version=2,
    )


def _output_dos_modulos():
    return AgentOutput(
        schema_version=1,
        cliente="acme",
        moneda_original="USD",
        resumen_ejecutivo="test",
        modulos=[
            Modulo(
                nombre="M1",
                tareas=[
                    Tarea(desc="t1", perfil="backend-sr", horas_bajo=10, horas_alto=20, ai_agilizable_pct=50, ai_notas=""),
                    Tarea(desc="t2", perfil="frontend-ssr", horas_bajo=20, horas_alto=40, ai_agilizable_pct=0, ai_notas=""),
                ],
            ),
            Modulo(
                nombre="M2",
                tareas=[
                    Tarea(desc="t3", perfil="qa", horas_bajo=8, horas_alto=16, ai_agilizable_pct=25, ai_notas=""),
                ],
            ),
        ],
        supuestos=[],
        riesgos=[],
        viabilidad=Viabilidad(veredicto="viable", razones="", sugerencias=""),
    )


def test_totales_por_modulo_suma_horas():
    totales = calcular_totales(_output_dos_modulos(), _cfg())
    m1 = totales.por_modulo[0]
    assert m1.nombre == "M1"
    assert m1.horas_bajo == 30
    assert m1.horas_alto == 60


def test_compromiso_horas_default_es_horas_bajo():
    totales = calcular_totales(_output_dos_modulos(), _cfg())
    m1 = totales.por_modulo[0]
    m2 = totales.por_modulo[1]
    assert m1.compromiso_horas == 30
    assert m2.compromiso_horas == 8


def test_compromiso_horas_usa_valor_explicito_del_modulo():
    output = _output_dos_modulos()
    output.modulos[0].compromiso_horas = 45
    totales = calcular_totales(output, _cfg())
    assert totales.por_modulo[0].compromiso_horas == 45
    assert totales.por_modulo[1].compromiso_horas == 8


def test_perfiles_unicos_por_modulo_preserva_orden():
    totales = calcular_totales(_output_dos_modulos(), _cfg())
    assert totales.por_modulo[0].perfiles == ["backend-sr", "frontend-ssr"]
    assert totales.por_modulo[1].perfiles == ["qa"]


def test_totales_globales_suman_todos_los_modulos():
    totales = calcular_totales(_output_dos_modulos(), _cfg())
    assert totales.horas_bajo == 38
    assert totales.horas_alto == 76


def test_horas_con_ia_aplican_pct_por_tarea():
    totales = calcular_totales(_output_dos_modulos(), _cfg())
    # M1 t1: 10*(1-0.5)=5 / 20*(1-0.5)=10
    # M1 t2: 20*1=20 / 40*1=40
    # M2 t3: 8*(1-0.25)=6 / 16*(1-0.25)=12
    assert totales.horas_con_ia_bajo == 31
    assert totales.horas_con_ia_alto == 62


def test_usd_klg_es_horas_por_rate():
    totales = calcular_totales(_output_dos_modulos(), _cfg())
    assert totales.usd_klg_bajo == 38 * 20
    assert totales.usd_klg_alto == 76 * 20


def test_costo_interno_es_horas_por_costo():
    totales = calcular_totales(_output_dos_modulos(), _cfg())
    assert totales.costo_bajo == 38 * 13
    assert totales.costo_alto == 76 * 13


def test_sugerencias_partner_aplica_cada_margen():
    totales = calcular_totales(_output_dos_modulos(), _cfg())
    assert len(totales.sugerencias_partner) == 3
    s15 = totales.sugerencias_partner[0]
    assert s15.margen_pct == 0.15
    assert s15.usd_final_bajo == pytest.approx(38 * 20 * 1.15)
    assert s15.usd_final_alto == pytest.approx(76 * 20 * 1.15)


def test_viabilidad_numerica_viable_cuando_margen_supera_minimo():
    totales = calcular_totales(_output_dos_modulos(), _cfg())
    # margen real = (20-13)/20 = 0.35 >= 0.25 => viable
    assert totales.viabilidad_numerica == "viable"


def test_viabilidad_numerica_no_viable_cuando_costo_supera_rate():
    cfg = _cfg().model_copy(update={"costo_klg_usd": 18.0, "viabilidad_margen_min": 0.25})
    totales = calcular_totales(_output_dos_modulos(), cfg)
    # margen = (20-18)/20 = 0.10 < 0.25
    assert totales.viabilidad_numerica == "no-viable"


def test_convertir_a_ars_multiplica_por_blue():
    fx = FxSnapshot(ars_blue=1200.0, ars_oficial=900.0, uf_clp=None, usd_clp=None, fecha="2026-07-20", stale_days=0)
    assert convertir_a_moneda_original(100.0, "ARS", fx) == pytest.approx(120000.0)


def test_convertir_a_uf_usa_usd_clp_dividido_uf_clp():
    fx = FxSnapshot(ars_blue=None, ars_oficial=None, uf_clp=37000.0, usd_clp=950.0, fecha="2026-07-20", stale_days=0)
    # 100 USD * 950 CLP/USD / 37000 CLP/UF = 2.5675...
    assert convertir_a_moneda_original(100.0, "UF", fx) == pytest.approx(100 * 950 / 37000)


def test_convertir_usd_a_usd_devuelve_mismo_valor():
    fx = FxSnapshot(ars_blue=None, ars_oficial=None, uf_clp=None, usd_clp=None, fecha="2026-07-20", stale_days=0)
    assert convertir_a_moneda_original(100.0, "USD", fx) == 100.0


def test_convertir_ars_sin_fx_falla():
    fx = FxSnapshot(ars_blue=None, ars_oficial=None, uf_clp=None, usd_clp=None, fecha="2026-07-20", stale_days=0)
    with pytest.raises(ValueError):
        convertir_a_moneda_original(100.0, "ARS", fx)


def test_convertir_uf_falta_usd_clp_falla():
    fx = FxSnapshot(ars_blue=None, ars_oficial=None, uf_clp=37000.0, usd_clp=None, fecha="2026-07-20", stale_days=0)
    with pytest.raises(ValueError):
        convertir_a_moneda_original(100.0, "UF", fx)


def test_convertir_ars_con_tc_oficial():
    fx = FxSnapshot(ars_blue=1200.0, ars_oficial=900.0, ars_mep=1050.0, uf_clp=None, usd_clp=None, fecha="2026-07-20", stale_days=0)
    assert convertir_a_moneda_original(100.0, "ARS", fx, tc="oficial") == pytest.approx(90000.0)


def test_convertir_ars_con_tc_mep():
    fx = FxSnapshot(ars_blue=1200.0, ars_oficial=900.0, ars_mep=1050.0, uf_clp=None, usd_clp=None, fecha="2026-07-20", stale_days=0)
    assert convertir_a_moneda_original(100.0, "ARS", fx, tc="mep") == pytest.approx(105000.0)


def test_convertir_ars_con_tc_default_es_blue():
    fx = FxSnapshot(ars_blue=1200.0, ars_oficial=900.0, ars_mep=1050.0, uf_clp=None, usd_clp=None, fecha="2026-07-20", stale_days=0)
    assert convertir_a_moneda_original(100.0, "ARS", fx) == pytest.approx(120000.0)


def test_convertir_ars_tc_invalido_falla():
    fx = FxSnapshot(ars_blue=1200.0, ars_oficial=900.0, ars_mep=1050.0, uf_clp=None, usd_clp=None, fecha="2026-07-20", stale_days=0)
    with pytest.raises(ValueError, match="Tipo de cambio"):
        convertir_a_moneda_original(100.0, "ARS", fx, tc="ccl")


def test_convertir_ars_mep_sin_valor_falla():
    fx = FxSnapshot(ars_blue=1200.0, ars_oficial=900.0, ars_mep=None, uf_clp=None, usd_clp=None, fecha="2026-07-20", stale_days=0)
    with pytest.raises(ValueError, match="MEP"):
        convertir_a_moneda_original(100.0, "ARS", fx, tc="mep")


def test_convertir_ars_oficial_sin_valor_falla():
    fx = FxSnapshot(ars_blue=1200.0, ars_oficial=None, ars_mep=None, uf_clp=None, usd_clp=None, fecha="2026-07-20", stale_days=0)
    with pytest.raises(ValueError, match="oficial"):
        convertir_a_moneda_original(100.0, "ARS", fx, tc="oficial")
