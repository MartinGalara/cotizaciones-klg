# Capability: estimar-modulos

## Purpose

Producir un desglose estructurado de esfuerzo (modulos → tareas con horas bajo/alto, perfil, % agilizable con IA) a partir de una licitacion parseada y el catalogo KLG.

## Requirements

- Subagent `estimador-klg` (`.claude/agents/estimador-klg.md`) lee `contexto.md` + `docs-normalizados/` y escribe `agent-output.json`.
- Schema estricto validado por Pydantic (`scripts/lib/schema.py`).
- El subagent **no** calcula totales, USD ni conversiones — solo horas por tarea y metadata cualitativa (supuestos, riesgos, viabilidad cualitativa).
- Rangos por tarea con granularidad 8-80 h. Sub-macro-tareas evitadas.
- Marca `ai_agilizable_pct` con criterios documentados en el system prompt.
- Detecta moneda original del RFP (ARS / UF / USD).
- En recotizacion, consume tambien `correcciones.md`.

## Implementation

- Subagent en `.claude/agents/estimador-klg.md`.
- Schema en `scripts/lib/schema.py` (Pydantic v2, `Literal` para enums, validador cross-field para `horas_bajo <= horas_alto`).
- Version del schema declarada en `agent-output.json` (`schema_version: 1`).
