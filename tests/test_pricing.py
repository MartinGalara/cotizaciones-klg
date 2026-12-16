import pytest

from scripts.lib.pricing import (
    calcular_analisis_competitivo,
    calcular_analisis_competitivo_sdd,
    calcular_descomposicion_residual,
    calcular_totales,
    calcular_viabilidad_reserva,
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
        schema_version=3,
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


# ---------------------------------------------------------------------------
# calcular_viabilidad_reserva
# ---------------------------------------------------------------------------


def _fx_ars_completa():
    return FxSnapshot(
        ars_blue=1540.0, ars_oficial=1500.0, ars_mep=1515.0,
        uf_clp=None, usd_clp=None, fecha="2026-07-21", stale_days=0,
    )


def test_reserva_ars_calcula_klg_neto_correctamente():
    cfg = _cfg().model_copy(update={"impuestos_reserva_pct": 0.20, "partner_reserva_pct": 0.30})
    fx = _fx_ars_completa()
    # Precio pliego ARS 316.800.000, 20% imp + 30% partner = 50%. KLG neto ARS = 158.400.000.
    # A TC blue 1540 → USD 102.857,14.
    r = calcular_viabilidad_reserva(
        precio_total=316_800_000, moneda="ARS", fx=fx, tc_ars="blue",
        config=cfg, costo_klg_usd_bajo=60_000, costo_klg_usd_alto=90_000,
        horas_bajo=5000,
    )
    assert r.reserva_impuestos_ars_o_moneda == pytest.approx(63_360_000)
    assert r.reserva_partner_ars_o_moneda == pytest.approx(95_040_000)
    assert r.klg_neto_moneda_original == pytest.approx(158_400_000)
    assert r.klg_neto_usd == pytest.approx(158_400_000 / 1540)
    assert r.tc_usado == 1540.0


def test_reserva_veredicto_viable_cuando_margen_peor_caso_supera_min():
    cfg = _cfg().model_copy(update={"impuestos_reserva_pct": 0.20, "partner_reserva_pct": 0.30, "viabilidad_margen_min": 0.25})
    fx = _fx_ars_completa()
    # KLG neto USD ~ 102857. Costo alto 60000 → margen = (102857-60000)/102857 = 41,7%.
    r = calcular_viabilidad_reserva(
        precio_total=316_800_000, moneda="ARS", fx=fx, tc_ars="blue",
        config=cfg, costo_klg_usd_bajo=40_000, costo_klg_usd_alto=60_000,
        horas_bajo=5000,
    )
    assert r.veredicto == "viable"


def test_reserva_veredicto_ajustado_cuando_peor_caso_no_alcanza_pero_mejor_si():
    cfg = _cfg().model_copy(update={"impuestos_reserva_pct": 0.20, "partner_reserva_pct": 0.30, "viabilidad_margen_min": 0.25})
    fx = _fx_ars_completa()
    # KLG neto USD ~ 102857.
    # Con costo_alto=90000: margen peor = 12,5% (< 25%). Con costo_bajo=70000: margen mejor = 32% (> 25%). → ajustado.
    r = calcular_viabilidad_reserva(
        precio_total=316_800_000, moneda="ARS", fx=fx, tc_ars="blue",
        config=cfg, costo_klg_usd_bajo=70_000, costo_klg_usd_alto=90_000,
        horas_bajo=5000,
    )
    assert r.veredicto == "ajustado"


def test_reserva_veredicto_no_viable_cuando_ni_mejor_caso_alcanza():
    cfg = _cfg().model_copy(update={"impuestos_reserva_pct": 0.20, "partner_reserva_pct": 0.30, "viabilidad_margen_min": 0.25})
    fx = _fx_ars_completa()
    # Costo alto = 100000 y bajo = 95000. Margen mejor = (102857-95000)/102857 = 7,6% < 25%.
    r = calcular_viabilidad_reserva(
        precio_total=316_800_000, moneda="ARS", fx=fx, tc_ars="blue",
        config=cfg, costo_klg_usd_bajo=95_000, costo_klg_usd_alto=100_000,
        horas_bajo=5000,
    )
    assert r.veredicto == "no-viable"


def test_reserva_usd_no_convierte():
    cfg = _cfg().model_copy(update={"impuestos_reserva_pct": 0.20, "partner_reserva_pct": 0.30})
    fx = FxSnapshot(ars_blue=None, ars_oficial=None, ars_mep=None, uf_clp=None, usd_clp=None, fecha="2026-07-20", stale_days=0)
    r = calcular_viabilidad_reserva(
        precio_total=200_000, moneda="USD", fx=fx, tc_ars="blue",
        config=cfg, costo_klg_usd_bajo=40_000, costo_klg_usd_alto=60_000,
        horas_bajo=5000,
    )
    # 200k - 20% - 30% = 100k USD
    assert r.klg_neto_usd == pytest.approx(100_000)
    assert r.tc_usado is None


def test_reserva_klg_neto_negativo_falla_viabilidad():
    cfg = _cfg().model_copy(update={"impuestos_reserva_pct": 0.60, "partner_reserva_pct": 0.30})
    fx = _fx_ars_completa()
    r = calcular_viabilidad_reserva(
        precio_total=100_000_000, moneda="ARS", fx=fx, tc_ars="blue",
        config=cfg, costo_klg_usd_bajo=50_000, costo_klg_usd_alto=60_000,
        horas_bajo=5000,
    )
    # 100M ARS - 60% - 30% = 10M ARS KLG neto = ~6493 USD, contra costo 60k → margen negativo.
    assert r.veredicto == "no-viable"


def test_convertir_a_clp_multiplica_por_usd_clp():
    fx = FxSnapshot(
        ars_blue=None, ars_oficial=None, ars_mep=None,
        uf_clp=None, usd_clp=950.0, fecha="2026-07-24", stale_days=0,
    )
    assert convertir_a_moneda_original(100.0, "CLP", fx) == pytest.approx(95_000.0)


def test_convertir_clp_sin_usd_clp_falla():
    fx = FxSnapshot(
        ars_blue=None, ars_oficial=None, ars_mep=None,
        uf_clp=None, usd_clp=None, fecha="2026-07-24", stale_days=0,
    )
    with pytest.raises(ValueError, match="USD/CLP"):
        convertir_a_moneda_original(100.0, "CLP", fx)


def _fx_ars_completa_r4():
    return FxSnapshot(
        ars_blue=1540.0, ars_oficial=1500.0, ars_mep=1515.0,
        uf_clp=None, usd_clp=None, fecha="2026-07-24", stale_days=0,
    )


def test_reserva_rate_implicito_se_calcula():
    """rate_implicito = klg_neto_usd / horas_bajo"""
    cfg = _cfg().model_copy(update={"impuestos_reserva_pct": 0.20, "partner_reserva_pct": 0.30})
    fx = _fx_ars_completa_r4()
    r = calcular_viabilidad_reserva(
        precio_total=316_800_000, moneda="ARS", fx=fx, tc_ars="blue",
        config=cfg, costo_klg_usd_bajo=60_000, costo_klg_usd_alto=90_000,
        horas_bajo=5000,
    )
    # klg_neto_usd = 158_400_000 / 1540 ≈ 102_857
    # rate_implicito = 102_857 / 5000 ≈ 20.57
    assert r.rate_implicito_usd == pytest.approx(102_857.14 / 5000, rel=1e-3)


def test_reserva_sanity_warning_cuando_rate_implicito_debajo_costo():
    """rate implicito bajo y costo interno 13 → warning."""
    cfg = _cfg().model_copy(update={"impuestos_reserva_pct": 0.20, "partner_reserva_pct": 0.30, "costo_klg_usd": 13.0})
    fx = _fx_ars_completa_r4()
    # Con precio muy chico: precio_total=100_000_000 ARS, klg_neto = 50_000_000, klg_neto_usd = 50_000_000/1540 ≈ 32_467
    # Si horas_bajo=10_000 → rate = 3.25 USD/h < 13 → warning
    r = calcular_viabilidad_reserva(
        precio_total=100_000_000, moneda="ARS", fx=fx, tc_ars="blue",
        config=cfg, costo_klg_usd_bajo=100_000, costo_klg_usd_alto=130_000,
        horas_bajo=10_000,
    )
    assert r.sanity_warning is not None
    assert "por debajo" in r.sanity_warning.lower() or "insuficiente" in r.sanity_warning.lower()


def test_reserva_sanity_warning_es_none_cuando_rate_cubre_costo():
    cfg = _cfg().model_copy(update={"impuestos_reserva_pct": 0.20, "partner_reserva_pct": 0.30, "costo_klg_usd": 13.0})
    fx = _fx_ars_completa_r4()
    r = calcular_viabilidad_reserva(
        precio_total=316_800_000, moneda="ARS", fx=fx, tc_ars="blue",
        config=cfg, costo_klg_usd_bajo=60_000, costo_klg_usd_alto=90_000,
        horas_bajo=5000,
    )
    assert r.sanity_warning is None


# ---------------------------------------------------------------------------
# calcular_descomposicion_residual
# ---------------------------------------------------------------------------


def _fx_uf():
    return FxSnapshot(
        ars_blue=None, ars_oficial=None, ars_mep=None,
        uf_clp=40844.79, usd_clp=946.24, fecha="2026-07-24", stale_days=0,
    )


def test_descomposicion_residual_uf_aduanas_partner_amarillo_alto():
    """Caso real Aduanas: precio 4752 UF, KLG 3112-4104 h → partner residual 40-50% (amarillo_alto)."""
    cfg = _cfg().model_copy(update={
        "impuestos_reserva_pct": 0.20,
        "partner_residual_ideal": [0.15, 0.30],
        "rate_klg_usd": 20.0,
    })
    d = calcular_descomposicion_residual(
        precio_total=4752, moneda="UF", fx=_fx_uf(), config=cfg,
        horas_bajo=3112, horas_alto=4104, horas_compromiso=3390,
    )
    # TC USD → UF = usd_clp / uf_clp = 946.24 / 40844.79 ≈ 0.02317
    assert d.tc_moneda_por_usd == pytest.approx(946.24 / 40844.79, rel=1e-4)
    assert d.impuestos_moneda == pytest.approx(950.4)  # 4752 * 0.20
    assert d.neto_disponible_moneda == pytest.approx(3801.6)  # 4752 - 950.4
    # KLG bajo = 3112 * 20 * 0.02317 ≈ 1441.9 UF
    assert d.klg_moneda_bajo == pytest.approx(3112 * 20 * (946.24 / 40844.79), rel=1e-3)
    # Partner residual: bajo = neto - klg_alto (peor caso), alto = neto - klg_bajo (mejor)
    assert d.partner_residual_moneda_bajo == pytest.approx(d.neto_disponible_moneda - d.klg_moneda_alto)
    assert d.partner_residual_moneda_alto == pytest.approx(d.neto_disponible_moneda - d.klg_moneda_bajo)
    # % dentro del rango 40-50 → amarillo_alto (>30% ideal max, pero <45% del holgura alto)
    assert 0.35 < d.partner_residual_pct_bajo < 0.50
    assert d.semaforo == "amarillo_alto"
    assert "comodo" in d.diagnostico.lower() or "encima" in d.diagnostico.lower()


def test_descomposicion_residual_ars_partner_verde():
    """Caso: precio ARS 100M, TC 1000, KLG horas → residual 20-25% (verde)."""
    fx = FxSnapshot(
        ars_blue=1000.0, ars_oficial=None, ars_mep=None,
        uf_clp=None, usd_clp=None, fecha="2026-07-24", stale_days=0,
    )
    cfg = _cfg().model_copy(update={
        "impuestos_reserva_pct": 0.20,
        "partner_residual_ideal": [0.15, 0.30],
        "rate_klg_usd": 20.0,
    })
    # precio 100M ARS, neto = 80M ARS. Necesito KLG entre ~48M y ~56M ARS para partner residual 24-32%.
    # 48M ARS = 48000 USD = 2400 h. 56M ARS = 56000 USD = 2800 h.
    d = calcular_descomposicion_residual(
        precio_total=100_000_000, moneda="ARS", fx=fx, config=cfg,
        horas_bajo=2400, horas_alto=2800, horas_compromiso=2600,
    )
    # KLG bajo = 2400 * 20 * 1000 = 48M; alto = 56M
    # residual bajo (peor) = 80M - 56M = 24M → 24% del total → verde
    # residual alto (mejor) = 80M - 48M = 32M → 32% → arriba de 30, amarillo_alto
    # → mixto (cruza frontera)
    assert d.semaforo in ("verde", "mixto")


def test_descomposicion_residual_partner_rojo_bajo():
    """Caso: precio muy chico, KLG casi consume todo. Partner residual <5% → rojo_bajo."""
    fx = FxSnapshot(
        ars_blue=None, ars_oficial=None, ars_mep=None,
        uf_clp=None, usd_clp=946.24, fecha="2026-07-24", stale_days=0,
    )
    cfg = _cfg().model_copy(update={
        "impuestos_reserva_pct": 0.20,
        "partner_residual_ideal": [0.15, 0.30],
    })
    # 30M CLP, KLG ~30k USD ≈ 28M CLP. Partner residual = 30M - 6M imp - 28M = -4M. Rojo (negativo).
    d = calcular_descomposicion_residual(
        precio_total=30_000_000, moneda="CLP", fx=fx, config=cfg,
        horas_bajo=1500, horas_alto=1500, horas_compromiso=1500,
    )
    assert d.semaforo == "rojo_bajo"
    assert d.sanity_warning is not None


def test_descomposicion_residual_partner_rojo_alto():
    """Caso: precio inflado vs KLG chico → partner residual >45% → rojo_alto."""
    fx = FxSnapshot(
        ars_blue=None, ars_oficial=None, ars_mep=None,
        uf_clp=40844.79, usd_clp=946.24, fecha="2026-07-24", stale_days=0,
    )
    cfg = _cfg().model_copy(update={
        "impuestos_reserva_pct": 0.20,
        "partner_residual_ideal": [0.15, 0.30],
    })
    # 10000 UF, KLG 500 h ≈ 232 UF. Partner residual = 10000 - 2000 imp - 232 = 7768 UF ≈ 78%. Rojo alto.
    d = calcular_descomposicion_residual(
        precio_total=10_000, moneda="UF", fx=fx, config=cfg,
        horas_bajo=500, horas_alto=500, horas_compromiso=500,
    )
    assert d.semaforo == "rojo_alto"


def test_descomposicion_residual_usd_no_convierte():
    """Con moneda USD, tc_moneda_por_usd = None y todo se calcula en USD."""
    fx = FxSnapshot(
        ars_blue=None, ars_oficial=None, ars_mep=None,
        uf_clp=None, usd_clp=None, fecha="2026-07-24", stale_days=0,
    )
    cfg = _cfg().model_copy(update={
        "impuestos_reserva_pct": 0.20,
        "partner_residual_ideal": [0.15, 0.30],
        "rate_klg_usd": 20.0,
    })
    d = calcular_descomposicion_residual(
        precio_total=100_000, moneda="USD", fx=fx, config=cfg,
        horas_bajo=2000, horas_alto=2000, horas_compromiso=2000,
    )
    assert d.tc_moneda_por_usd is None
    # KLG = 2000 * 20 = 40k. Neto = 80k. Residual = 40k → 40% → amarillo_alto
    assert d.klg_moneda_bajo == pytest.approx(40_000)
    assert d.partner_residual_moneda_bajo == pytest.approx(40_000)
    assert d.partner_residual_pct_bajo == pytest.approx(0.40)


def test_descomposicion_residual_sanity_dispara_si_klg_supera_neto():
    """KLG cost > neto disponible → sanity warning."""
    fx = FxSnapshot(
        ars_blue=None, ars_oficial=None, ars_mep=None,
        uf_clp=None, usd_clp=None, fecha="2026-07-24", stale_days=0,
    )
    cfg = _cfg().model_copy(update={
        "impuestos_reserva_pct": 0.20,
        "partner_residual_ideal": [0.15, 0.30],
        "rate_klg_usd": 20.0,
    })
    d = calcular_descomposicion_residual(
        precio_total=10_000, moneda="USD", fx=fx, config=cfg,
        horas_bajo=1000, horas_alto=1000, horas_compromiso=1000,
    )
    assert d.sanity_warning is not None
    assert d.partner_residual_moneda_bajo < 0


# ---------------------------------------------------------------------------
# calcular_analisis_competitivo
# ---------------------------------------------------------------------------


def test_analisis_competitivo_aduanas_uf_saludable():
    """Caso real Aduanas: 4752 UF, KLG 3112-4104 h (promedio 3608), ratio partner 0.4286.
    Debe dar margen competitivo saludable (~30%)."""
    fx = FxSnapshot(
        ars_blue=None, ars_oficial=None, ars_mep=None,
        uf_clp=40844.79, usd_clp=946.24, fecha="2026-07-24", stale_days=0,
    )
    cfg = _cfg().model_copy(update={
        "impuestos_reserva_pct": 0.20,
        "partner_ratio_sobre_klg": 0.4286,
        "rate_klg_usd": 20.0,
    })
    a = calcular_analisis_competitivo(
        precio_total=4752, moneda="UF", fx=fx, config=cfg,
        horas_bajo=3112, horas_alto=4104,
    )
    assert a.horas_promedio == pytest.approx(3608)
    # KLG = 3608 × 20 × (946.24/40844.79) ≈ 1671.71
    assert a.klg_moneda == pytest.approx(3608 * 20 * (946.24 / 40844.79), rel=1e-3)
    # Impuestos = 4752 × 0.20 = 950.4
    assert a.impuestos_moneda == pytest.approx(950.4)
    # Partner = KLG × 0.4286
    assert a.partner_moneda == pytest.approx(a.klg_moneda * 0.4286, rel=1e-3)
    # Suma = KLG + imp + partner
    assert a.suma_comprometida_moneda == pytest.approx(a.klg_moneda + a.impuestos_moneda + a.partner_moneda)
    # Margen = 4752 - suma
    assert a.margen_competitivo_moneda == pytest.approx(4752 - a.suma_comprometida_moneda)
    # Debe ser saludable (>15%)
    assert a.margen_competitivo_pct > 0.15
    assert a.sanity_warning is None
    assert "saludable" in a.diagnostico.lower()


def test_analisis_competitivo_dispara_sanity_cuando_suma_supera_total():
    """Caso: KLG chico pero ratio partner alto → suma supera 100%."""
    fx = FxSnapshot(
        ars_blue=None, ars_oficial=None, ars_mep=None,
        uf_clp=None, usd_clp=None, fecha="2026-07-24", stale_days=0,
    )
    cfg = _cfg().model_copy(update={
        "impuestos_reserva_pct": 0.20,
        "partner_ratio_sobre_klg": 1.0,  # partner igual que KLG
        "rate_klg_usd": 20.0,
    })
    # 1000 USD, KLG 100 h × 20 = 2000. Impuestos = 200. Partner = 2000. Suma = 4200 vs 1000
    a = calcular_analisis_competitivo(
        precio_total=1000, moneda="USD", fx=fx, config=cfg,
        horas_bajo=100, horas_alto=100,
    )
    assert a.margen_competitivo_moneda < 0
    assert a.sanity_warning is not None
    assert "no cierra" in a.diagnostico.lower() or "sin margen" in a.diagnostico.lower()


def test_analisis_competitivo_margen_apretado_5_15pct():
    """Caso: margen entre 5-15% → apretado."""
    fx = FxSnapshot(
        ars_blue=None, ars_oficial=None, ars_mep=None,
        uf_clp=None, usd_clp=None, fecha="2026-07-24", stale_days=0,
    )
    cfg = _cfg().model_copy(update={
        "impuestos_reserva_pct": 0.20,
        "partner_ratio_sobre_klg": 0.4286,
        "rate_klg_usd": 20.0,
    })
    # Ajusto para tener margen entre 5-15%. Suma ideal ~90%.
    # Total = 1000 USD. Impuestos = 200. Partner ratio 0.4286 sobre KLG.
    # Necesito KLG + 0.4286*KLG = 700 → 1.4286*KLG = 700 → KLG = 490 → horas = 24.5
    a = calcular_analisis_competitivo(
        precio_total=1000, moneda="USD", fx=fx, config=cfg,
        horas_bajo=27, horas_alto=27,  # KLG = 540
    )
    # suma = 540 + 200 + 540*0.4286 = 540 + 200 + 231 = 971. margen = 29 (2.9%)
    # Recalculo: quiero margen ~10%, entonces suma ~900. KLG = (900-200)/1.4286 = 490 → horas = 24.5
    a = calcular_analisis_competitivo(
        precio_total=1000, moneda="USD", fx=fx, config=cfg,
        horas_bajo=24, horas_alto=25,  # promedio 24.5, KLG = 490
    )
    # KLG = 24.5 × 20 = 490. Imp = 200. Partner = 490 × 0.4286 = 210. Suma = 900. Margen = 100 (10%)
    assert 0.05 <= a.margen_competitivo_pct < 0.15
    assert "apretado" in a.diagnostico.lower()


def test_analisis_competitivo_margen_minimo_menos_5pct():
    """Caso: margen entre 0-5% → mínimo/riesgoso."""
    fx = FxSnapshot(
        ars_blue=None, ars_oficial=None, ars_mep=None,
        uf_clp=None, usd_clp=None, fecha="2026-07-24", stale_days=0,
    )
    cfg = _cfg().model_copy(update={
        "impuestos_reserva_pct": 0.20,
        "partner_ratio_sobre_klg": 0.4286,
        "rate_klg_usd": 20.0,
    })
    # Total 1000. Quiero suma 970-1000 (margen 0-3%).
    # KLG × 1.4286 + 200 = 980 → KLG = 546 → horas = 27.3
    a = calcular_analisis_competitivo(
        precio_total=1000, moneda="USD", fx=fx, config=cfg,
        horas_bajo=27, horas_alto=28,  # promedio 27.5, KLG = 550
    )
    # KLG = 550, Imp = 200, Partner = 236, Suma = 986. Margen = 14 (1.4%)
    assert 0 < a.margen_competitivo_pct < 0.05
    assert "minimo" in a.diagnostico.lower() or "riesgoso" in a.diagnostico.lower()


def test_analisis_competitivo_usd_no_convierte():
    """Con moneda USD, tc_moneda_por_usd = None."""
    fx = FxSnapshot(
        ars_blue=None, ars_oficial=None, ars_mep=None,
        uf_clp=None, usd_clp=None, fecha="2026-07-24", stale_days=0,
    )
    cfg = _cfg().model_copy(update={
        "impuestos_reserva_pct": 0.20,
        "partner_ratio_sobre_klg": 0.4286,
        "rate_klg_usd": 20.0,
    })
    a = calcular_analisis_competitivo(
        precio_total=100_000, moneda="USD", fx=fx, config=cfg,
        horas_bajo=1000, horas_alto=1000,
    )
    assert a.tc_moneda_por_usd is None
    assert a.klg_moneda == pytest.approx(20_000)  # 1000 × 20


def test_analisis_competitivo_horas_promedio_correcta():
    """Verifica que se toma el promedio de horas, no el bajo o alto."""
    fx = FxSnapshot(
        ars_blue=None, ars_oficial=None, ars_mep=None,
        uf_clp=None, usd_clp=None, fecha="2026-07-24", stale_days=0,
    )
    cfg = _cfg().model_copy(update={"rate_klg_usd": 20.0, "partner_ratio_sobre_klg": 0.5})
    a = calcular_analisis_competitivo(
        precio_total=100_000, moneda="USD", fx=fx, config=cfg,
        horas_bajo=1000, horas_alto=3000,  # promedio = 2000
    )
    assert a.horas_promedio == 2000
    assert a.klg_moneda == pytest.approx(2000 * 20)


# ---------------------------------------------------------------------------
# calcular_analisis_competitivo_sdd
# ---------------------------------------------------------------------------


def _output_con_sdd(sdd_viabilidad="viable", reduccion=40):
    """Output sintetico con reducciones SDD por tarea."""
    return AgentOutput(
        schema_version=5,
        cliente="acme",
        moneda_original="USD",
        precio_total_pliego=100_000,
        resumen_ejecutivo="test SDD",
        modulos=[
            Modulo(
                nombre="M1",
                tareas=[
                    Tarea(
                        desc="crud users", perfil="backend-sr",
                        horas_bajo=100, horas_alto=200,  # prom 150
                        ai_agilizable_pct=50, ai_notas="",
                        sdd_reduccion_pct=reduccion, sdd_notas="CRUD auto-generado",
                    ),
                    Tarea(
                        desc="ux research", perfil="ux",
                        horas_bajo=50, horas_alto=100,  # prom 75
                        ai_agilizable_pct=0, ai_notas="",
                        sdd_reduccion_pct=5, sdd_notas="Humano 100%",
                    ),
                ],
            ),
        ],
        viabilidad=Viabilidad(veredicto="viable", razones="", sugerencias=""),
        sdd_viabilidad=sdd_viabilidad,
        bloqueantes_sdd=[],
    )


def test_sdd_viable_aplica_reduccion_completa():
    """Con sdd_viabilidad=viable, el factor es 1.0 → reduccion completa."""
    fx = FxSnapshot(
        ars_blue=None, ars_oficial=None, ars_mep=None,
        uf_clp=None, usd_clp=None, fecha="2026-08-13", stale_days=0,
    )
    cfg = _cfg().model_copy(update={"rate_klg_usd": 20.0, "partner_ratio_sobre_klg": 0.4286})
    out = _output_con_sdd(sdd_viabilidad="viable", reduccion=40)
    a = calcular_analisis_competitivo_sdd(out, precio_total=100_000, moneda="USD", fx=fx, config=cfg)
    # Tarea 1: prom 150, reduccion 40% × 1.0 = 40% → 150 × 0.6 = 90h
    # Tarea 2: prom 75, reduccion 5% × 1.0 = 5% → 75 × 0.95 = 71.25h
    # Total SDD = 161.25h vs. tradicional 225h
    assert a.horas_tradicional_promedio == pytest.approx(225)
    assert a.horas_sdd_promedio == pytest.approx(161.25)
    assert a.factor_viabilidad == 1.0
    assert a.reduccion_horas_pct == pytest.approx((225 - 161.25) / 225)


def test_sdd_restringido_reduce_ahorro_al_90pct():
    """Con sdd_viabilidad=restringido, el factor es 0.9 → ahorro reducido al 90%."""
    fx = FxSnapshot(
        ars_blue=None, ars_oficial=None, ars_mep=None,
        uf_clp=None, usd_clp=None, fecha="2026-08-13", stale_days=0,
    )
    cfg = _cfg().model_copy(update={"rate_klg_usd": 20.0, "partner_ratio_sobre_klg": 0.4286})
    out = _output_con_sdd(sdd_viabilidad="restringido", reduccion=40)
    a = calcular_analisis_competitivo_sdd(out, precio_total=100_000, moneda="USD", fx=fx, config=cfg)
    # Tarea 1: prom 150, reduccion 40% × 0.9 = 36% → 150 × 0.64 = 96h
    # Tarea 2: prom 75, reduccion 5% × 0.9 = 4.5% → 75 × 0.955 = 71.625h
    assert a.factor_viabilidad == 0.9
    assert a.horas_sdd_promedio == pytest.approx(167.625)


def test_sdd_no_aplica_reduce_ahorro_al_40pct():
    """Con sdd_viabilidad=no-aplica (bloqueantes duros), el factor es 0.4."""
    fx = FxSnapshot(
        ars_blue=None, ars_oficial=None, ars_mep=None,
        uf_clp=None, usd_clp=None, fecha="2026-08-13", stale_days=0,
    )
    cfg = _cfg().model_copy(update={"rate_klg_usd": 20.0, "partner_ratio_sobre_klg": 0.4286})
    out = _output_con_sdd(sdd_viabilidad="no-aplica", reduccion=40)
    a = calcular_analisis_competitivo_sdd(out, precio_total=100_000, moneda="USD", fx=fx, config=cfg)
    # Tarea 1: prom 150, reduccion 40% × 0.4 = 16% → 150 × 0.84 = 126h
    # Tarea 2: prom 75, reduccion 5% × 0.4 = 2% → 75 × 0.98 = 73.5h
    assert a.factor_viabilidad == 0.4
    assert a.horas_sdd_promedio == pytest.approx(199.5)


def test_sdd_output_v4_sin_campos_sdd_no_reduce_nada():
    """Back-compat: output v4 tiene sdd_reduccion_pct=0 en todas las tareas → horas_sdd = horas_tradicional."""
    fx = FxSnapshot(
        ars_blue=None, ars_oficial=None, ars_mep=None,
        uf_clp=None, usd_clp=None, fecha="2026-08-13", stale_days=0,
    )
    cfg = _cfg()
    out = _output_dos_modulos()  # esta fixture no setea sdd_*
    a = calcular_analisis_competitivo_sdd(out, precio_total=100_000, moneda="USD", fx=fx, config=cfg)
    assert a.horas_sdd_promedio == a.horas_tradicional_promedio
    assert a.reduccion_horas_absoluta == 0
    assert a.reduccion_horas_pct == 0


def test_sdd_margen_saludable_diagnostico():
    """Cuando SDD abre margen ≥15%, el diagnostico dice 'saludable'."""
    fx = FxSnapshot(
        ars_blue=None, ars_oficial=None, ars_mep=None,
        uf_clp=None, usd_clp=None, fecha="2026-08-13", stale_days=0,
    )
    cfg = _cfg().model_copy(update={"rate_klg_usd": 20.0, "partner_ratio_sobre_klg": 0.4286})
    # Precio 100k, reducciones muy fuertes para que quede margen alto.
    out = _output_con_sdd(sdd_viabilidad="viable", reduccion=70)
    a = calcular_analisis_competitivo_sdd(out, precio_total=100_000, moneda="USD", fx=fx, config=cfg)
    if a.margen_competitivo_pct >= 0.15:
        assert "saludable" in a.diagnostico.lower()


def test_sdd_margen_negativo_reporta_sanity_warning():
    """Si aun con SDD el margen queda negativo, sanity_warning se activa."""
    fx = FxSnapshot(
        ars_blue=None, ars_oficial=None, ars_mep=None,
        uf_clp=None, usd_clp=None, fecha="2026-08-13", stale_days=0,
    )
    cfg = _cfg().model_copy(update={"rate_klg_usd": 20.0, "partner_ratio_sobre_klg": 0.4286})
    # Precio muy bajo relativo a las horas → no cierra ni con SDD.
    out = _output_con_sdd(sdd_viabilidad="viable", reduccion=10)  # solo 10% reduccion
    a = calcular_analisis_competitivo_sdd(out, precio_total=1_000, moneda="USD", fx=fx, config=cfg)
    assert a.margen_competitivo_pct < 0
    assert a.sanity_warning is not None


# --- restriccion estructural infra-pura ---

def _output_modulos_por_categoria(categorias):
    """Crea un output con N modulos, cada uno con 100h bajo, segun categorias dadas."""
    return AgentOutput(
        schema_version=1,
        cliente="acme",
        moneda_original="USD",
        resumen_ejecutivo="test",
        modulos=[
            Modulo(
                nombre=f"M{i}",
                categoria=cat,
                tareas=[
                    Tarea(desc="t", perfil="backend-sr", horas_bajo=100, horas_alto=100,
                          ai_agilizable_pct=0, ai_notas=""),
                ],
            )
            for i, cat in enumerate(categorias)
        ],
        viabilidad=Viabilidad(veredicto="viable", razones="", sugerencias=""),
    )


def test_pct_infra_cero_cuando_no_hay_modulos_infra():
    output = _output_modulos_por_categoria(["software", "software"])
    totales = calcular_totales(output, _cfg())
    assert totales.pct_horas_infra == 0.0
    assert totales.restriccion_estructural is None


def test_pct_infra_100_cuando_todo_es_infra():
    output = _output_modulos_por_categoria(["infra", "infra"])
    totales = calcular_totales(output, _cfg())
    assert totales.pct_horas_infra == 1.0
    assert totales.restriccion_estructural is not None
    assert "infra-pura" in totales.restriccion_estructural


def test_pct_infra_50_no_dispara_descarte_con_umbral_default_70():
    output = _output_modulos_por_categoria(["software", "infra"])
    totales = calcular_totales(output, _cfg())
    assert totales.pct_horas_infra == 0.5
    assert totales.restriccion_estructural is None


def test_pct_infra_igual_al_umbral_dispara_descarte():
    # 7 infra + 3 software = 70 0.000000e+00xacto
    output = _output_modulos_por_categoria(["infra"]*7 + ["software"]*3)
    totales = calcular_totales(output, _cfg())
    assert totales.pct_horas_infra == 0.7
    assert totales.restriccion_estructural is not None


def test_mixto_no_cuenta_como_infra():
    output = _output_modulos_por_categoria(["mixto", "mixto", "mixto"])
    totales = calcular_totales(output, _cfg())
    assert totales.pct_horas_infra == 0.0
    assert totales.restriccion_estructural is None


def test_umbral_configurable_mas_estricto():
    cfg_estricto = _cfg().model_copy(update={"infra_pura_umbral_pct": 0.30})
    output = _output_modulos_por_categoria(["software", "infra"])
    totales = calcular_totales(output, cfg_estricto)
    assert totales.restriccion_estructural is not None  # 50% >= 30%


def test_modulo_sin_categoria_default_es_software():
    # Backward-compat: outputs viejos sin categoria explicita
    output = AgentOutput(
        schema_version=1, cliente="acme", moneda_original="USD",
        resumen_ejecutivo="t",
        modulos=[Modulo(nombre="M1", tareas=[
            Tarea(desc="t", perfil="backend-sr", horas_bajo=100, horas_alto=100,
                  ai_agilizable_pct=0, ai_notas=""),
        ])],
        viabilidad=Viabilidad(veredicto="viable", razones="", sugerencias=""),
    )
    totales = calcular_totales(output, _cfg())
    assert totales.pct_horas_infra == 0.0
