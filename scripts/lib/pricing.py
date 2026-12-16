"""Calculos deterministicos: totales, conversion de moneda, viabilidad."""
from __future__ import annotations

from dataclasses import dataclass, field

from scripts.lib.schema import AgentOutput, Config


@dataclass
class FxSnapshot:
    """Snapshot de tipos de cambio consumido por pricing."""
    ars_blue: float | None
    ars_oficial: float | None
    uf_clp: float | None
    usd_clp: float | None
    fecha: str
    stale_days: int
    ars_mep: float | None = None


@dataclass
class TotalesModulo:
    nombre: str
    horas_bajo: float
    horas_alto: float
    horas_con_ia_bajo: float
    horas_con_ia_alto: float
    compromiso_horas: float  # numero unico para el partner: modulo.compromiso_horas si esta seteado, sino horas_bajo (conservador)
    perfiles: list[str]  # perfiles unicos asignados en las tareas del modulo


@dataclass
class SugerenciaPartner:
    margen_pct: float
    usd_final_bajo: float
    usd_final_alto: float


@dataclass
class ViabilidadReserva:
    """Analisis descendente: desde el precio al cliente, reservando impuestos y partner,
    lo que queda para KLG y si cubre su costo con margen."""
    precio_total_moneda_original: float
    moneda_original: str
    tc_usado: float | None  # None si moneda es USD
    reserva_impuestos_pct: float
    reserva_partner_pct: float
    reserva_impuestos_ars_o_moneda: float
    reserva_partner_ars_o_moneda: float
    klg_neto_moneda_original: float
    klg_neto_usd: float
    klg_costo_usd_bajo: float
    klg_costo_usd_alto: float
    margen_klg_bajo: float  # peor caso: usa costo_alto
    margen_klg_alto: float  # mejor caso: usa costo_bajo
    veredicto: str  # "viable" | "ajustado" | "no-viable"
    rate_implicito_usd: float = 0.0
    sanity_warning: str | None = None


@dataclass
class AnalisisCompetitivo:
    """Descomposicion del techo del pliego en KLG (horas promedio × rate), impuestos,
    partner (ratio fijo sobre KLG) y margen competitivo (lo que sobra).

    Modelo prescriptivo: aplicamos la formula del partner (default 42.86% de KLG,
    equivalente al 30% del limpio del Excel C.UNIX). Si la suma queda debajo del 100%,
    la diferencia es el margen para bajar el precio del pliego y ser competitivos."""
    precio_total_moneda_original: float
    moneda_original: str
    tc_moneda_por_usd: float | None
    horas_promedio: float
    klg_moneda: float
    klg_pct_del_total: float
    impuestos_pct: float
    impuestos_moneda: float
    partner_ratio_sobre_klg: float
    partner_moneda: float
    partner_pct_del_total: float
    suma_comprometida_moneda: float
    suma_comprometida_pct: float
    margen_competitivo_moneda: float
    margen_competitivo_pct: float
    diagnostico: str
    sanity_warning: str | None = None


@dataclass
class AnalisisCompetitivoSDD:
    """Descomposicion analoga a AnalisisCompetitivo pero aplicando el metodo SDD.

    Cada tarea del agent-output tiene un campo `sdd_reduccion_pct` (0-70). Este analisis
    aplica esa reduccion tarea por tarea sobre horas_promedio, obtiene horas_sdd_promedio,
    y recalcula el margen competitivo.

    El campo `sdd_viabilidad` global condiciona cuanto del ahorro se puede aplicar:
    - viable → 100% del ahorro
    - restringido → 90% del ahorro (bloqueantes suaves — docs en plantilla institucional, etc.)
    - no-aplica → 40% del ahorro (bloqueantes duros — prohibicion IA externa, etc.)
    """
    precio_total_moneda_original: float
    moneda_original: str
    tc_moneda_por_usd: float | None
    sdd_viabilidad: str
    factor_viabilidad: float  # 1.0 / 0.9 / 0.4 segun sdd_viabilidad
    bloqueantes_sdd: list[str]
    horas_tradicional_promedio: float
    horas_sdd_promedio: float
    reduccion_horas_absoluta: float
    reduccion_horas_pct: float
    klg_moneda: float
    klg_pct_del_total: float
    impuestos_pct: float
    impuestos_moneda: float
    partner_ratio_sobre_klg: float
    partner_moneda: float
    partner_pct_del_total: float
    suma_comprometida_moneda: float
    suma_comprometida_pct: float
    margen_competitivo_moneda: float
    margen_competitivo_pct: float
    diagnostico: str
    sanity_warning: str | None = None


@dataclass
class DescomposicionResidual:
    """Descomposicion residual del precio del pliego: cuanto queda para el partner
    despues de restar impuestos y el costo de KLG al rate acordado.

    Modelo mental: el partner NO reserva un % fijo. Su margen es residual = precio
    total - impuestos - horas_KLG × rate_KLG. Si el residual queda muy alto, la
    competencia probablemente baje el precio del pliego."""
    precio_total_moneda_original: float
    moneda_original: str
    tc_moneda_por_usd: float | None  # cuanto vale 1 USD en moneda_original (None si USD)
    impuestos_pct: float
    impuestos_moneda: float
    neto_disponible_moneda: float  # precio - impuestos, para KLG + partner
    horas_bajo: float
    horas_alto: float
    horas_compromiso: float  # suma de compromiso_horas por modulo
    klg_moneda_bajo: float  # horas_bajo × rate_klg_usd × TC
    klg_moneda_alto: float  # horas_alto × rate_klg_usd × TC
    klg_moneda_compromiso: float
    # Partner residual = neto - klg. Bajo/alto es peor/mejor caso segun horas KLG.
    partner_residual_moneda_bajo: float  # peor caso: KLG usa horas_alto
    partner_residual_moneda_alto: float  # mejor caso: KLG usa horas_bajo
    partner_residual_pct_bajo: float
    partner_residual_pct_alto: float
    semaforo: str  # "verde" | "amarillo_bajo" | "amarillo_alto" | "rojo_bajo" | "rojo_alto" | "mixto"
    diagnostico: str
    sanity_warning: str | None = None


@dataclass
class Totales:
    por_modulo: list[TotalesModulo]
    horas_bajo: float
    horas_alto: float
    horas_con_ia_bajo: float
    horas_con_ia_alto: float
    usd_klg_bajo: float
    usd_klg_alto: float
    costo_bajo: float
    costo_alto: float
    viabilidad_numerica: str  # "viable" | "no-viable"
    # Restriccion estructural KLG: suma(horas infra) / suma(horas totales).
    # "mixto" no cuenta como infra. Si pct_horas_infra >= config.infra_pura_umbral_pct,
    # restriccion_estructural toma el texto del motivo del descarte.
    pct_horas_infra: float = 0.0
    restriccion_estructural: str | None = None
    sugerencias_partner: list[SugerenciaPartner] = field(default_factory=list)
    viabilidad_reserva: ViabilidadReserva | None = None  # DEPRECADO
    descomposicion_residual: DescomposicionResidual | None = None  # DEPRECADO
    analisis_competitivo: AnalisisCompetitivo | None = None
    analisis_competitivo_sdd: "AnalisisCompetitivoSDD | None" = None


def _horas_con_ia(horas: float, pct: float) -> float:
    return horas * (1 - pct / 100)


def calcular_viabilidad_reserva(
    precio_total: float,
    moneda: str,
    fx: FxSnapshot,
    tc_ars: str,
    config: Config,
    costo_klg_usd_bajo: float,
    costo_klg_usd_alto: float,
    horas_bajo: float | None = None,
) -> ViabilidadReserva:
    """Analisis descendente de viabilidad.

    Reserva impuestos_reserva_pct y partner_reserva_pct sobre el precio total al cliente.
    Lo que queda (klg_neto) se convierte a USD y se compara contra el costo interno KLG.
    Un margen (klg_neto - costo) / klg_neto por debajo del minimo → no-viable;
    dentro de 0.10 de holgura → ajustado; por encima → viable.
    """
    imp_pct = config.impuestos_reserva_pct
    partner_pct = config.partner_reserva_pct

    reserva_imp = precio_total * imp_pct
    reserva_partner = precio_total * partner_pct
    klg_neto = precio_total - reserva_imp - reserva_partner

    if moneda == "USD":
        klg_neto_usd = klg_neto
        tc_valor: float | None = None
    elif moneda == "ARS":
        tc_valor = _resolver_tc_ars(fx, tc_ars)
        klg_neto_usd = klg_neto / tc_valor
    elif moneda == "CLP":
        if fx.usd_clp is None:
            raise ValueError("FX USD/CLP no disponible para conversion")
        tc_valor = fx.usd_clp
        klg_neto_usd = klg_neto / tc_valor
    elif moneda == "UF":
        if fx.usd_clp is None or fx.uf_clp is None:
            raise ValueError("FX UF/CLP incompleto para conversion")
        # 1 UF vale uf_clp CLP; 1 USD vale usd_clp CLP; entonces 1 UF vale (uf_clp / usd_clp) USD.
        tc_valor = fx.uf_clp / fx.usd_clp
        klg_neto_usd = klg_neto * tc_valor
    else:
        raise ValueError(f"Moneda no soportada: {moneda}")

    if klg_neto_usd <= 0:
        margen_bajo = margen_alto = -1.0
    else:
        margen_bajo = (klg_neto_usd - costo_klg_usd_alto) / klg_neto_usd  # peor caso
        margen_alto = (klg_neto_usd - costo_klg_usd_bajo) / klg_neto_usd  # mejor caso

    min_margen = config.viabilidad_margen_min
    if margen_bajo >= min_margen:
        veredicto = "viable"
    elif margen_alto >= min_margen:
        veredicto = "ajustado"
    else:
        veredicto = "no-viable"

    # Sanity check: rate implícito vs costo interno
    rate_implicito = 0.0
    sanity_warning: str | None = None
    if horas_bajo and horas_bajo > 0:
        rate_implicito = klg_neto_usd / horas_bajo
        if rate_implicito < config.costo_klg_usd:
            sanity_warning = (
                f"Rate implicito ({rate_implicito:.2f} USD/h) por debajo del costo interno "
                f"({config.costo_klg_usd} USD/h). Cualquier hora entregada genera perdida."
            )

    return ViabilidadReserva(
        precio_total_moneda_original=precio_total,
        moneda_original=moneda,
        tc_usado=tc_valor,
        reserva_impuestos_pct=imp_pct,
        reserva_partner_pct=partner_pct,
        reserva_impuestos_ars_o_moneda=reserva_imp,
        reserva_partner_ars_o_moneda=reserva_partner,
        klg_neto_moneda_original=klg_neto,
        klg_neto_usd=klg_neto_usd,
        klg_costo_usd_bajo=costo_klg_usd_bajo,
        klg_costo_usd_alto=costo_klg_usd_alto,
        margen_klg_bajo=margen_bajo,
        margen_klg_alto=margen_alto,
        veredicto=veredicto,
        rate_implicito_usd=rate_implicito,
        sanity_warning=sanity_warning,
    )


def calcular_totales(output: AgentOutput, config: Config) -> Totales:
    por_modulo: list[TotalesModulo] = []
    horas_bajo_total = 0.0
    horas_alto_total = 0.0
    horas_ia_bajo_total = 0.0
    horas_ia_alto_total = 0.0
    horas_infra_bajo = 0.0

    for modulo in output.modulos:
        m_bajo = sum(t.horas_bajo for t in modulo.tareas)
        m_alto = sum(t.horas_alto for t in modulo.tareas)
        if modulo.categoria == "infra":
            horas_infra_bajo += m_bajo
        m_ia_bajo = sum(_horas_con_ia(t.horas_bajo, t.ai_agilizable_pct) for t in modulo.tareas)
        m_ia_alto = sum(_horas_con_ia(t.horas_alto, t.ai_agilizable_pct) for t in modulo.tareas)
        compromiso = modulo.compromiso_horas if modulo.compromiso_horas is not None else m_bajo
        perfiles_unicos: list[str] = []
        for t in modulo.tareas:
            if t.perfil not in perfiles_unicos:
                perfiles_unicos.append(t.perfil)
        por_modulo.append(TotalesModulo(
            nombre=modulo.nombre,
            horas_bajo=m_bajo,
            horas_alto=m_alto,
            horas_con_ia_bajo=m_ia_bajo,
            horas_con_ia_alto=m_ia_alto,
            compromiso_horas=compromiso,
            perfiles=perfiles_unicos,
        ))
        horas_bajo_total += m_bajo
        horas_alto_total += m_alto
        horas_ia_bajo_total += m_ia_bajo
        horas_ia_alto_total += m_ia_alto

    usd_klg_bajo = horas_bajo_total * config.rate_klg_usd
    usd_klg_alto = horas_alto_total * config.rate_klg_usd
    costo_bajo = horas_bajo_total * config.costo_klg_usd
    costo_alto = horas_alto_total * config.costo_klg_usd

    margen_real = (config.rate_klg_usd - config.costo_klg_usd) / config.rate_klg_usd
    viabilidad_num = "viable" if margen_real >= config.viabilidad_margen_min else "no-viable"

    pct_infra = (horas_infra_bajo / horas_bajo_total) if horas_bajo_total > 0 else 0.0
    restriccion_estructural: str | None = None
    if pct_infra >= config.infra_pura_umbral_pct:
        restriccion_estructural = (
            f"infra-pura: {pct_infra:.0%} de las horas son infraestructura "
            f"(umbral {config.infra_pura_umbral_pct:.0%}). "
            "KLG es software factory; proyectos predominantemente infra quedan fuera de scope."
        )

    sugerencias = [
        SugerenciaPartner(
            margen_pct=m,
            usd_final_bajo=usd_klg_bajo * (1 + m),
            usd_final_alto=usd_klg_alto * (1 + m),
        )
        for m in config.margen_partner_sugerido
    ]

    return Totales(
        por_modulo=por_modulo,
        horas_bajo=horas_bajo_total,
        horas_alto=horas_alto_total,
        horas_con_ia_bajo=horas_ia_bajo_total,
        horas_con_ia_alto=horas_ia_alto_total,
        usd_klg_bajo=usd_klg_bajo,
        usd_klg_alto=usd_klg_alto,
        costo_bajo=costo_bajo,
        costo_alto=costo_alto,
        viabilidad_numerica=viabilidad_num,
        pct_horas_infra=pct_infra,
        restriccion_estructural=restriccion_estructural,
        sugerencias_partner=sugerencias,
    )


def convertir_a_moneda_original(usd: float, moneda: str, fx: FxSnapshot, tc: str = "blue") -> float:
    """Convierte USD a moneda original.

    Para ARS, `tc` selecciona el tipo de cambio: "blue", "oficial" o "mep" (default "blue").
    Para USD y UF, `tc` es ignorado.
    """
    if moneda == "USD":
        return usd
    if moneda == "ARS":
        tc_valor = _resolver_tc_ars(fx, tc)
        return usd * tc_valor
    if moneda == "CLP":
        if fx.usd_clp is None:
            raise ValueError("FX USD/CLP no disponible para conversion")
        return usd * fx.usd_clp
    if moneda == "UF":
        if fx.usd_clp is None or fx.uf_clp is None:
            raise ValueError("FX UF/CLP incompleto para conversion (requiere usd_clp y uf_clp)")
        return usd * fx.usd_clp / fx.uf_clp
    raise ValueError(f"Moneda no soportada: {moneda}")


def _resolver_tc_ars(fx: FxSnapshot, tc: str) -> float:
    if tc == "blue":
        if fx.ars_blue is None:
            raise ValueError("FX ARS blue no disponible para conversion")
        return fx.ars_blue
    if tc == "oficial":
        if fx.ars_oficial is None:
            raise ValueError("FX ARS oficial no disponible para conversion")
        return fx.ars_oficial
    if tc == "mep":
        if fx.ars_mep is None:
            raise ValueError("FX ARS MEP no disponible para conversion")
        return fx.ars_mep
    raise ValueError(f"Tipo de cambio ARS no soportado: {tc}. Usar 'blue', 'oficial' o 'mep'.")


def _tc_moneda_por_usd(moneda: str, fx: FxSnapshot, tc_ars: str = "blue") -> float | None:
    """Cuanto vale 1 USD en la moneda dada. None si moneda es USD."""
    if moneda == "USD":
        return None
    if moneda == "ARS":
        return _resolver_tc_ars(fx, tc_ars)
    if moneda == "CLP":
        if fx.usd_clp is None:
            raise ValueError("FX USD/CLP no disponible para conversion")
        return fx.usd_clp
    if moneda == "UF":
        if fx.usd_clp is None or fx.uf_clp is None:
            raise ValueError("FX UF/CLP incompleto para conversion")
        # 1 USD vale (usd_clp / uf_clp) UF
        return fx.usd_clp / fx.uf_clp
    raise ValueError(f"Moneda no soportada: {moneda}")


def _clasificar_semaforo_residual(
    pct_bajo: float, pct_alto: float, ideal: list[float]
) -> tuple[str, str]:
    """Clasifica el rango [pct_bajo, pct_alto] contra el rango ideal [verde_min, verde_max].

    Zonas (usa una holgura fija de 10 puntos porcentuales fuera del verde):
      rojo_bajo:      pct_alto <= verde_min - 0.10
      amarillo_bajo:  verde_min - 0.10 < pct_alto < verde_min  (todo por debajo pero cerca)
      verde:          [pct_bajo, pct_alto] contenido en [verde_min, verde_max]
      amarillo_alto:  verde_max < pct_bajo < verde_max + 0.15  (todo por encima pero cerca)
      rojo_alto:      pct_bajo >= verde_max + 0.15
      mixto:          el rango cruza fronteras

    Devuelve (semaforo, diagnostico_texto).
    """
    verde_min, verde_max = ideal[0], ideal[1]
    holgura_bajo = 0.10
    holgura_alto = 0.15

    if pct_alto < 0:
        return (
            "rojo_bajo",
            f"Partner residual negativo (peor caso {pct_bajo*100:.1f}%, mejor caso {pct_alto*100:.1f}%). "
            "El precio del pliego no alcanza para pagar KLG al rate acordado — no viable.",
        )
    # Todo por debajo del ideal
    if pct_alto < verde_min:
        if pct_alto <= verde_min - holgura_bajo:
            return (
                "rojo_bajo",
                f"Partner residual muy chico ({pct_bajo*100:.1f}% – {pct_alto*100:.1f}%). "
                f"Menor al minimo ideal ({verde_min*100:.0f}%). El partner probablemente no acepta la oferta.",
            )
        return (
            "amarillo_bajo",
            f"Partner residual apretado ({pct_bajo*100:.1f}% – {pct_alto*100:.1f}%). "
            f"Cerca pero debajo del ideal ({verde_min*100:.0f}%–{verde_max*100:.0f}%). El partner puede desestimar.",
        )
    # Todo por encima del ideal
    if pct_bajo > verde_max:
        if pct_bajo >= verde_max + holgura_alto:
            return (
                "rojo_alto",
                f"Partner residual muy grande ({pct_bajo*100:.1f}% – {pct_alto*100:.1f}%). "
                f"Mayor al ideal ({verde_min*100:.0f}%–{verde_max*100:.0f}%). "
                "La competencia probablemente presente ofertas menores y KLG pierde la licitacion.",
            )
        return (
            "amarillo_alto",
            f"Partner residual comodo ({pct_bajo*100:.1f}% – {pct_alto*100:.1f}%). "
            f"Encima del ideal ({verde_min*100:.0f}%–{verde_max*100:.0f}%). Evaluar bajar precio o negociar con partner.",
        )
    # Todo dentro del verde
    if pct_bajo >= verde_min and pct_alto <= verde_max:
        return (
            "verde",
            f"Partner residual en sweet spot ({pct_bajo*100:.1f}% – {pct_alto*100:.1f}% dentro de "
            f"{verde_min*100:.0f}%–{verde_max*100:.0f}%). Oferta competitiva probable.",
        )
    # Cruza fronteras
    return (
        "mixto",
        f"Partner residual variable ({pct_bajo*100:.1f}% – {pct_alto*100:.1f}%). Cruza el rango ideal "
        f"({verde_min*100:.0f}%–{verde_max*100:.0f}%). Depende del escenario real de horas.",
    )


def calcular_descomposicion_residual(
    precio_total: float,
    moneda: str,
    fx: FxSnapshot,
    config: Config,
    horas_bajo: float,
    horas_alto: float,
    horas_compromiso: float,
    tc_ars: str = "blue",
) -> DescomposicionResidual:
    """Descomposicion residual: cuanto queda para el partner despues de impuestos y KLG.

    Modelo:
      neto = precio_total - impuestos (impuestos = precio_total × impuestos_reserva_pct)
      klg_moneda = horas × rate_klg_usd × TC_moneda_por_usd (TC en moneda original)
      partner_residual = neto - klg_moneda

    Bajo/alto se define por horas KLG:
      - partner_residual_bajo (peor caso partner): usa horas_alto (KLG mas caro)
      - partner_residual_alto (mejor caso partner): usa horas_bajo (KLG mas barato)
    """
    imp_pct = config.impuestos_reserva_pct
    impuestos = precio_total * imp_pct
    neto = precio_total - impuestos

    tc = _tc_moneda_por_usd(moneda, fx, tc_ars)  # None si USD
    rate = config.rate_klg_usd

    if tc is None:
        klg_bajo = horas_bajo * rate
        klg_alto = horas_alto * rate
        klg_compromiso = horas_compromiso * rate
    else:
        klg_bajo = horas_bajo * rate * tc
        klg_alto = horas_alto * rate * tc
        klg_compromiso = horas_compromiso * rate * tc

    partner_bajo = neto - klg_alto  # peor caso: KLG usa horas_alto
    partner_alto = neto - klg_bajo  # mejor caso: KLG usa horas_bajo
    pct_bajo = partner_bajo / precio_total if precio_total > 0 else 0.0
    pct_alto = partner_alto / precio_total if precio_total > 0 else 0.0

    semaforo, diagnostico = _clasificar_semaforo_residual(pct_bajo, pct_alto, config.partner_residual_ideal)

    sanity: str | None = None
    if partner_bajo < 0:
        sanity = (
            f"Precio del pliego insuficiente: en el peor caso KLG solo consume "
            f"{klg_alto:.2f} {moneda}, dejando {partner_bajo:.2f} {moneda} negativos para el partner. "
            "Ni siquiera cubre KLG a rate acordado."
        )

    return DescomposicionResidual(
        precio_total_moneda_original=precio_total,
        moneda_original=moneda,
        tc_moneda_por_usd=tc,
        impuestos_pct=imp_pct,
        impuestos_moneda=impuestos,
        neto_disponible_moneda=neto,
        horas_bajo=horas_bajo,
        horas_alto=horas_alto,
        horas_compromiso=horas_compromiso,
        klg_moneda_bajo=klg_bajo,
        klg_moneda_alto=klg_alto,
        klg_moneda_compromiso=klg_compromiso,
        partner_residual_moneda_bajo=partner_bajo,
        partner_residual_moneda_alto=partner_alto,
        partner_residual_pct_bajo=pct_bajo,
        partner_residual_pct_alto=pct_alto,
        semaforo=semaforo,
        diagnostico=diagnostico,
        sanity_warning=sanity,
    )


def calcular_analisis_competitivo(
    precio_total: float,
    moneda: str,
    fx: FxSnapshot,
    config: Config,
    horas_bajo: float,
    horas_alto: float,
    tc_ars: str = "blue",
) -> AnalisisCompetitivo:
    """Analisis del margen competitivo asumiendo el modelo prescriptivo del partner.

    Fija KLG = horas_promedio × rate_klg × TC.
    Fija impuestos = precio_total × impuestos_reserva_pct.
    Fija partner = KLG × partner_ratio_sobre_klg.
    Margen competitivo = precio_total - (KLG + impuestos + partner).

    Si el margen es positivo, ese es el espacio para bajar el precio del pliego
    (o para absorber recortes del partner). Si es negativo, la formula no cierra.
    """
    horas_prom = (horas_bajo + horas_alto) / 2
    tc = _tc_moneda_por_usd(moneda, fx, tc_ars)
    rate = config.rate_klg_usd

    if tc is None:
        klg = horas_prom * rate
    else:
        klg = horas_prom * rate * tc

    imp = precio_total * config.impuestos_reserva_pct
    partner_ratio = config.partner_ratio_sobre_klg
    partner = klg * partner_ratio

    suma = klg + imp + partner
    margen = precio_total - suma

    def _pct(v: float) -> float:
        return v / precio_total if precio_total > 0 else 0.0

    klg_pct = _pct(klg)
    imp_pct = config.impuestos_reserva_pct
    partner_pct = _pct(partner)
    suma_pct = _pct(suma)
    margen_pct = _pct(margen)

    if margen < 0:
        sanity_warning = (
            f"Suma comprometida ({suma:.2f} {moneda}, {suma_pct*100:.1f}%) supera el techo "
            f"del pliego ({precio_total:.2f}). La formula no cierra — KLG + impuestos + partner "
            "(a ratio configurado) excede lo disponible."
        )
        diagnostico = (
            f"Sin margen competitivo: la suma KLG + impuestos + partner ({suma_pct*100:.1f}%) supera "
            "el 100% del techo del pliego. Descartar u obtener descuento del partner."
        )
    elif margen_pct < 0.05:
        sanity_warning = None
        diagnostico = (
            f"Margen competitivo minimo ({margen_pct*100:.1f}%). Riesgoso — cualquier oferta "
            "competitiva similar te saca de la ecuacion."
        )
    elif margen_pct < 0.15:
        sanity_warning = None
        diagnostico = (
            f"Margen competitivo apretado ({margen_pct*100:.1f}%). Podes participar pero con poco espacio "
            "para bajar el precio."
        )
    else:
        sanity_warning = None
        diagnostico = (
            f"Margen competitivo saludable ({margen_pct*100:.1f}%). Podes bajar el precio del pliego "
            "para ser mas competitivo, o negociar mejor pago a KLG con el partner."
        )

    return AnalisisCompetitivo(
        precio_total_moneda_original=precio_total,
        moneda_original=moneda,
        tc_moneda_por_usd=tc,
        horas_promedio=horas_prom,
        klg_moneda=klg,
        klg_pct_del_total=klg_pct,
        impuestos_pct=imp_pct,
        impuestos_moneda=imp,
        partner_ratio_sobre_klg=partner_ratio,
        partner_moneda=partner,
        partner_pct_del_total=partner_pct,
        suma_comprometida_moneda=suma,
        suma_comprometida_pct=suma_pct,
        margen_competitivo_moneda=margen,
        margen_competitivo_pct=margen_pct,
        diagnostico=diagnostico,
        sanity_warning=sanity_warning,
    )


# ---------------------------------------------------------------------------
# calcular_analisis_competitivo_sdd (schema v5+)
# ---------------------------------------------------------------------------


_FACTOR_VIABILIDAD_SDD = {
    "viable": 1.0,
    "restringido": 0.9,
    "no-aplica": 0.4,
}


def _diagnostico_sdd(margen_pct: float) -> tuple[str | None, str]:
    """Genera sanity_warning y diagnostico para el escenario SDD.
    Espeja los umbrales de calcular_analisis_competitivo."""
    if margen_pct < 0:
        w = "Con SDD la suma comprometida sigue superando el techo del pliego."
        d = (
            f"Escenario SDD sin margen ({margen_pct*100:.1f}%). El metodo SDD no alcanza para cerrar la ecuacion; "
            "revisar bloqueantes o combinar con otras palancas (ratio partner, rate)."
        )
    elif margen_pct < 0.05:
        w = None
        d = (
            f"Escenario SDD con margen minimo ({margen_pct*100:.1f}%). Cierra apenas — cualquier "
            "oferta competitiva similar te saca de la ecuacion."
        )
    elif margen_pct < 0.15:
        w = None
        d = (
            f"Escenario SDD con margen apretado ({margen_pct*100:.1f}%). Cierra con poco espacio "
            "para bajar el precio."
        )
    else:
        w = None
        d = (
            f"Escenario SDD con margen saludable ({margen_pct*100:.1f}%). El metodo SDD abre espacio real "
            "para bajar el precio o negociar mejor con el partner."
        )
    return w, d


def calcular_analisis_competitivo_sdd(
    output: AgentOutput,
    precio_total: float,
    moneda: str,
    fx: FxSnapshot,
    config: Config,
    tc_ars: str = "blue",
) -> AnalisisCompetitivoSDD:
    """Escenario SDD: aplica `sdd_reduccion_pct` por tarea sobre horas promedio.

    Regla: horas_sdd_tarea = horas_prom_tarea × (1 - sdd_reduccion_pct/100 × factor_viabilidad).
    El factor_viabilidad reduce el ahorro global segun bloqueantes detectados en el pliego.

    Si el output es schema v4 (sin campos SDD), todas las reducciones son 0 → horas_sdd = horas_tradicional.
    """
    factor = _FACTOR_VIABILIDAD_SDD.get(output.sdd_viabilidad, 1.0)

    horas_trad_total = 0.0
    horas_sdd_total = 0.0
    for modulo in output.modulos:
        for tarea in modulo.tareas:
            h_prom = (tarea.horas_bajo + tarea.horas_alto) / 2
            reduccion_efectiva = (tarea.sdd_reduccion_pct / 100.0) * factor
            h_sdd = h_prom * (1 - reduccion_efectiva)
            horas_trad_total += h_prom
            horas_sdd_total += h_sdd

    reduccion_abs = horas_trad_total - horas_sdd_total
    reduccion_pct = reduccion_abs / horas_trad_total if horas_trad_total > 0 else 0.0

    tc = _tc_moneda_por_usd(moneda, fx, tc_ars)
    rate = config.rate_klg_usd
    klg = horas_sdd_total * rate if tc is None else horas_sdd_total * rate * tc

    imp = precio_total * config.impuestos_reserva_pct
    partner_ratio = config.partner_ratio_sobre_klg
    partner = klg * partner_ratio
    suma = klg + imp + partner
    margen = precio_total - suma

    def _pct(v: float) -> float:
        return v / precio_total if precio_total > 0 else 0.0

    sanity, diag = _diagnostico_sdd(_pct(margen))

    return AnalisisCompetitivoSDD(
        precio_total_moneda_original=precio_total,
        moneda_original=moneda,
        tc_moneda_por_usd=tc,
        sdd_viabilidad=output.sdd_viabilidad,
        factor_viabilidad=factor,
        bloqueantes_sdd=list(output.bloqueantes_sdd),
        horas_tradicional_promedio=horas_trad_total,
        horas_sdd_promedio=horas_sdd_total,
        reduccion_horas_absoluta=reduccion_abs,
        reduccion_horas_pct=reduccion_pct,
        klg_moneda=klg,
        klg_pct_del_total=_pct(klg),
        impuestos_pct=config.impuestos_reserva_pct,
        impuestos_moneda=imp,
        partner_ratio_sobre_klg=partner_ratio,
        partner_moneda=partner,
        partner_pct_del_total=_pct(partner),
        suma_comprometida_moneda=suma,
        suma_comprometida_pct=_pct(suma),
        margen_competitivo_moneda=margen,
        margen_competitivo_pct=_pct(margen),
        diagnostico=diag,
        sanity_warning=sanity,
    )
