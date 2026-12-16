"""Modelos Pydantic para configuracion y agent-output.json."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, Field, model_validator


MAX_SUPPORTED_SCHEMA_VERSION = 5

REQUIRED_ENDPOINTS = frozenset({"ars_dolarapi", "uf_mindicador", "dolar_mindicador"})


class Config(BaseModel):
    rate_klg_usd: float = Field(gt=0)
    costo_klg_usd: float = Field(gt=0)
    margen_partner_sugerido: list[float] = Field(min_length=1)
    viabilidad_margen_min: float = Field(ge=0, le=1)
    impuestos_reserva_pct: float = Field(default=0.20, ge=0, le=1)
    partner_reserva_pct: float = Field(default=0.30, ge=0, le=1)  # deprecado
    partner_residual_ideal: list[float] = Field(default_factory=lambda: [0.15, 0.30])  # deprecado
    # Ratio del partner sobre lo que KLG cobra. Default 0.4286 = 30/70 (partner 30% del ingreso limpio,
    # KLG 70%, ratio partner/KLG = 30/70 ≈ 42.86%). Referencia: Excel de C.UNIX.
    partner_ratio_sobre_klg: float = Field(default=0.4286, ge=0, le=1)
    # Si el porcentaje de horas de modulos categoria="infra" supera este umbral,
    # el pipeline fuerza viabilidad "no-viable" (proyecto predominantemente infra,
    # fuera de scope KLG). "mixto" no cuenta como infra.
    infra_pura_umbral_pct: float = Field(default=0.70, ge=0, le=1)
    endpoints: dict[str, str]
    fx_cache_max_days: int = Field(ge=1)
    schema_version: int = Field(ge=1, le=MAX_SUPPORTED_SCHEMA_VERSION)

    @model_validator(mode="after")
    def _endpoints_requeridos(self) -> "Config":
        missing = REQUIRED_ENDPOINTS - set(self.endpoints)
        if missing:
            raise ValueError(
                f"config.yaml: faltan endpoints requeridos: {sorted(missing)}. "
                f"Requeridos: {sorted(REQUIRED_ENDPOINTS)}"
            )
        return self

    @model_validator(mode="after")
    def _partner_residual_ideal_valido(self) -> "Config":
        r = self.partner_residual_ideal
        if len(r) != 2 or r[0] >= r[1] or r[0] < 0 or r[1] > 1:
            raise ValueError(
                f"config.yaml: partner_residual_ideal debe ser [min, max] con 0 <= min < max <= 1. Recibido: {r}"
            )
        return self

    @model_validator(mode="after")
    def _reservas_no_superan_100(self) -> "Config":
        total = self.impuestos_reserva_pct + self.partner_reserva_pct
        if total >= 1:
            raise ValueError(
                f"config.yaml: impuestos_reserva_pct + partner_reserva_pct = {total:.0%} "
                "deja 0% o menos para KLG. Reducir uno o ambos."
            )
        return self


class Tarea(BaseModel):
    desc: str = Field(min_length=1)
    perfil: str = Field(min_length=1)
    horas_bajo: float = Field(gt=0)
    horas_alto: float = Field(gt=0)
    ai_agilizable_pct: float = Field(ge=0, le=100)
    ai_notas: str = ""
    # SDD (schema v5+): cuanto reduce esta tarea con el metodo SDD KLG.
    # Se aplica sobre (horas_bajo+horas_alto)/2 para calcular el escenario SDD.
    # Rango 0-70; usar tabla de catalogo/sdd-klg.md §2 como referencia.
    sdd_reduccion_pct: float = Field(default=0, ge=0, le=70)
    sdd_notas: str = ""

    @model_validator(mode="after")
    def _bajo_menor_o_igual_alto(self) -> "Tarea":
        if self.horas_bajo > self.horas_alto:
            raise ValueError(
                f"horas_bajo ({self.horas_bajo}) no puede ser mayor que horas_alto ({self.horas_alto})"
            )
        return self


class Modulo(BaseModel):
    nombre: str = Field(min_length=1)
    tareas: list[Tarea] = Field(min_length=1)
    compromiso_horas: float | None = Field(default=None, gt=0)
    # Categoria del modulo para la regla estructural de infra-pura.
    # "software" = desarrollo/customizacion/analytics (default).
    # "infra" = hosting puro, despliegues sin codigo nuevo, admin de servidor, mantencion de hardware.
    # "mixto" = ambos (ej: DevOps continuo con mejoras, soporte+bug-fixing).
    # Si suma(horas infra) / suma(horas totales) >= config.infra_pura_umbral_pct, el pipeline fuerza no-viable.
    categoria: Literal["software", "infra", "mixto"] = "software"


class Viabilidad(BaseModel):
    veredicto: Literal["viable", "ajustado", "no-viable"]
    razones: str = ""
    sugerencias: str = ""


class Vigencia(BaseModel):
    meses_desarrollo: float | None = Field(default=None, gt=0)
    meses_garantia: float | None = Field(default=None, ge=0)
    fecha_limite: str | None = None


ModeloComercial = Literal["proyecto", "bolsa-de-horas", "staff-augmentation"]

SddViabilidad = Literal["viable", "restringido", "no-aplica"]


class AgentOutput(BaseModel):
    schema_version: int = Field(ge=1, le=MAX_SUPPORTED_SCHEMA_VERSION)
    cliente: str = Field(min_length=1)
    moneda_original: Literal["USD", "ARS", "UF", "CLP"]
    modelo_comercial: ModeloComercial = "proyecto"
    bolsa_total_horas: float | None = Field(default=None, gt=0)
    precio_total_pliego: float | None = Field(default=None, gt=0)
    vigencia: Vigencia | None = None
    convenio_marco: str | None = None
    transferencia_codigo_fuente: bool = False
    resumen_ejecutivo: str = Field(min_length=1)
    modulos: list[Modulo] = Field(min_length=1)
    supuestos: list[str] = []
    riesgos: list[str] = []
    supuestos_internos: list[str] = []
    riesgos_internos: list[str] = []
    viabilidad: Viabilidad
    # SDD (schema v5+): estado de viabilidad global del metodo SDD sobre este pliego.
    # "viable" = sin bloqueantes; "restringido" = bloqueantes suaves (docs/metodologia/confidencialidad
    # de datos productivos); "no-aplica" = bloqueantes duros (prohibicion IA externa, auditoria manual).
    sdd_viabilidad: SddViabilidad = "viable"
    # Clausulas verbatim del pliego que restringen o impiden SDD. Cada entrada deberia citar
    # brevemente la seccion (ej: "§5.2: prohibicion de uso de IA externa").
    bloqueantes_sdd: list[str] = []
    sdd_notas: str = ""


def load_config(path: Path) -> Config:
    with path.open(encoding="utf-8") as fh:
        raw = yaml.safe_load(fh)
    return Config.model_validate(raw)


def parse_agent_output(raw: str | dict) -> AgentOutput:
    if isinstance(raw, str):
        raw = json.loads(raw)
    return AgentOutput.model_validate(raw)
