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
    sugerencias_partner: list[SugerenciaPartner] = field(default_factory=list)
    viabilidad_reserva: ViabilidadReserva | None = None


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

    for modulo in output.modulos:
        m_bajo = sum(t.horas_bajo for t in modulo.tareas)
        m_alto = sum(t.horas_alto for t in modulo.tareas)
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
