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


def _horas_con_ia(horas: float, pct: float) -> float:
    return horas * (1 - pct / 100)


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
