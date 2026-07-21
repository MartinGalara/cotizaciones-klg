# Change: refinar-entregables-ronda2

## Why

Round 1 (`refinar-entregables`) resolvio los tres problemas mas visibles del entregable externo (rango de horas, perfil por tarea, riesgos internos filtrados). Round 2 aborda los 5 findings menores restantes del final review que quedaron en el ledger, salvo el recargo 24x7 (descartado por decision de negocio: KLG no aplica recargo al partner).

## What Changes

### Multiple TC ARS

- Nuevo campo `FxSnapshot.ars_mep` (opcional, default `None`).
- `_fetch_ars` ahora captura tambien el dolar "bolsa" (MEP) desde dolarapi.
- `convertir_a_moneda_original` acepta parametro `tc: str = "blue"` con opciones `"blue" | "oficial" | "mep"`.
- `render_outputs.py` computa las 3 conversiones cuando `moneda_original == "ARS"` y las inyecta como dict `montos_ars` al template.
- Template interno muestra los 3 TC (oficial, blue, MEP) con sus valores efectivos para que el usuario elija cual comunicar.
- Cache `fx-cache.json` agrega la key `ars_mep`. Cache antigua sin ese campo dispara refetch automatico.

### Cross-check `schema_version`

- `AgentOutput.schema_version: Field(ge=1, le=2)` (bound superior).
- Constante `MAX_SUPPORTED_SCHEMA_VERSION = 2` en `schema.py`.
- `Config.schema_version: Field(ge=1, le=MAX_SUPPORTED_SCHEMA_VERSION)`.
- `render_outputs.py` warn a stderr si `output.schema_version != cfg.schema_version` (drift entre config y agent-output).
- `catalogo/config.yaml` bump a `schema_version: 2`.

### Filename collision en `parse_docs`

- `parse_docs.py` construye nombre plano `subdir_stem.ext` a partir del path relativo al inbox.
- Archivos en la raiz del inbox mantienen su nombre (una sola parte).
- Dos archivos con mismo stem en subcarpetas distintas ya no se pisan.

### URL de dolar-CLP desde config

- `_fetch_dolar_clp` acepta parametro `url` (antes hardcoded).
- `catalogo/config.yaml` agrega `endpoints.dolar_mindicador`.

### Validacion de endpoints requeridos

- Constante `REQUIRED_ENDPOINTS = frozenset({"ars_dolarapi", "uf_mindicador", "dolar_mindicador"})` en `schema.py`.
- `Config._endpoints_requeridos` valida presencia de las 3 claves al cargar el YAML.
- `config.yaml` sin alguna de esas claves aborta con mensaje explicito.

## Fuera de scope

- **Recargo 24×7 sobre costo interno.** Descartado: KLG no aplica recargo al partner. El rate/costo unico sigue reflejando promedio anual.

## Migration

- Cache antigua sin `ars_mep` funciona (dispara refetch la primer vez que se pide fresh; fallback stale mantiene valores previos con `ars_mep=None` y solo se muestra el TC blue).
- `config.yaml` sin `dolar_mindicador` aborta con mensaje claro. Fix: agregar la clave.
- Estimaciones existentes (`agent-output.json` v1 o v2) siguen renderizando; para ARS solo muestran blue si el cache tiene 1 TC, o los 3 si el cache es fresco.

## Impact

- Capabilities afectadas: `obtener-tipo-de-cambio` (MEP + URL config), `calcular-precio` (tc param), `renderizar-entregables` (multi-TC display), `estimar-modulos` (schema version cross-check).
- Tests: +2 schema, +6 pricing, +2 fx, +1 parse_docs. 64/64 pasan, coverage 94.39%.
