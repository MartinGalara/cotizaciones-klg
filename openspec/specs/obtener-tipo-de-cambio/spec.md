# Capability: obtener-tipo-de-cambio

## Purpose

Proveer un snapshot fresco (o razonablemente stale) de tipos de cambio ARS y UF para permitir conversion de precios a la moneda original de cada licitacion.

## Requirements

- Fuentes:
  - ARS blue + oficial desde `dolarapi.com`.
  - UF y USD/CLP desde `mindicador.cl`.
- Cache diario en `catalogo/fx-cache.json`. Reutilizar cache del mismo dia si tiene todos los campos.
- Fallback: si APIs caen, usar cache mas reciente hasta `fx_cache_max_days` de antiguedad (7 por default) marcando `stale_days`.
- Si no hay cache o esta demasiado vieja y las APIs fallan: abortar con `RuntimeError("FX no disponible: ...")`.
- La staleness se refleja en los outputs finales via warning.

## Implementation

- `scripts/lib/fx.py`: `fetch_fx_snapshot(config, cache_path, today, http_get=None) -> FxSnapshot`.
- HTTP inyectable para tests. Timeouts razonables (10 s).
- Entry point: `scripts/fetch_fx.py`.
