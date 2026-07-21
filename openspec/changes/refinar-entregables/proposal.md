# Change: refinar-entregables

## Why

El entregable externo (partner) tenia tres problemas negociales serios:

1. Mostraba **rango de horas** — el partner cherry-pickea el minimo para su calculo interno.
2. Mostraba **perfil por tarea** — le da al partner un mapa detallado para cuestionar linea por linea o cotizar con otro proveedor.
3. Mostraba los **mismos supuestos y riesgos** que el interno — algunos son problemas de KLG que no deberian compartirse (costo de oportunidad, riesgo cambiario, participacion como subcontratista).

Ademas, para licitaciones donde el pliego fija monto total (tipo "bolsa de horas"), la estructura de sugerencias-de-margen-partner no aplica: el precio al cliente esta clavado por el pliego, no lo negocia el partner.

El interno tambien tenia problemas:

- No comparaba las horas KLG contra la bolsa del pliego cuando aplica — este es EL numero critico.
- Bug de formato en la tabla "Monto en ARS" (aparecia como tabla suelta).

## What Changes

### Schema v1 → v2 (backwards compat: v1 sigue parseando)

- `AgentOutput.modelo_comercial: Literal["proyecto", "bolsa-de-horas", "staff-augmentation"] = "proyecto"`.
- `AgentOutput.bolsa_total_horas: float | None = None` — solo cuando el pliego fija horas totales.
- `AgentOutput.supuestos_internos: list[str] = []` y `AgentOutput.riesgos_internos: list[str] = []`.
- `Modulo.compromiso_horas: float | None = None` — numero unico visible al partner por modulo.

### Pricing library

- `TotalesModulo` gana dos campos derivados: `compromiso_horas` (usa el explicito del modulo o `horas_bajo` como default conservador) y `perfiles` (lista unica de perfiles del modulo).

### Template externo (rediseñado)

- Ya no muestra rango bajo/alto — muestra **un solo numero por modulo** (`compromiso_horas`).
- Ya no muestra perfil por tarea — muestra **una lista de perfiles asignados por modulo**.
- Alcance por modulo se muestra como bullet list (descriptivo), no como tabla con horas.
- Solo muestra `supuestos` y `riesgos` (los "publicos"). Nunca los `_internos`.
- Si `bolsa_total_horas` esta seteado, aclara que la distribucion es sobre la bolsa fija del pliego.

### Template interno

- Nueva columna "Compromiso al partner" en la tabla de totales.
- Nueva seccion "Comparacion con la bolsa del pliego" cuando `bolsa_total_horas` esta seteado, con status dentro/excede por escenario.
- Nueva seccion "Gap para el partner" (reemplaza sugerencias-de-margen cuando el modelo es `bolsa-de-horas`).
- Split visible de supuestos: publicos (visibles al partner) + internos KLG (no compartidos). Idem riesgos.
- Fix del bug de tabla Monto en ARS (ahora es una fila mas de la tabla principal, no un bloque suelto).

### Subagent prompt

- Documenta los tres `modelo_comercial` con criterio de deteccion.
- Explica cuando setear `compromiso_horas` explicitamente vs. dejar el default.
- Instrucciones concretas para split supuestos/riesgos publicos vs. internos.

## Migration

Backwards compat total:
- `agent-output.json` con `schema_version: 1` sigue parseando; los campos nuevos usan defaults (`modelo_comercial = "proyecto"`, listas vacias, compromiso = horas_bajo).
- Estimaciones existentes (como `gobierno-bsas/2026-07-21-gestion-participantes`) pueden re-renderizarse con el nuevo template sin re-invocar al subagent.

Para aprovechar los nuevos campos en estimaciones existentes: `/recotizar <ruta>` con `correcciones.md` que instruya al subagent a actualizar segun schema v2.

## Impact

- Capabilities afectadas: `estimar-modulos` (schema+prompt), `renderizar-entregables` (templates), `calcular-precio` (TotalesModulo).
- Tests: 6 nuevos tests de schema, 3 nuevos de pricing, 1 test de render actualizado. 53 tests pasan, coverage 93.96 %.
