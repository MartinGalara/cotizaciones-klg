# Capability: calcular-precio

## Purpose

Aplicar aritmetica determinista sobre el `agent-output.json`: totales por modulo/global, horas con IA aplicada, USD (rate KLG y costo interno), conversion a moneda original, sugerencias de margen para el partner, y veredicto numerico de viabilidad.

## Requirements

- Todos los calculos residen en `scripts/lib/pricing.py` — el LLM nunca los ejecuta.
- Rate KLG y costo internos vienen de `catalogo/config.yaml`; rate unico (no por perfil).
- Sugerencias de margen partner: lista configurable en `config.yaml` (default 15/20/25 %).
- Viabilidad numerica: `(rate - costo) / rate >= viabilidad_margen_min` → viable, sino no-viable.
- Conversion:
  - USD → USD: identidad.
  - USD → ARS: `usd * fx.ars_blue`.
  - USD → UF: `usd * fx.usd_clp / fx.uf_clp`.
- Errores de FX incompleto abortan con `ValueError` claro.
- Coverage minimo 80 % en `scripts/lib/pricing.py`.
