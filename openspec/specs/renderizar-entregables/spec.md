# Capability: renderizar-entregables

## Purpose

Generar dos archivos markdown finales por estimacion — uno para el partner (externo) y uno interno para KLG — a partir del `agent-output.json` validado y los calculos deterministicos.

## Requirements

- Templates en `templates/*.md.j2` (Jinja2 con `StrictUndefined`).
- Externo: desglose horas hombre por modulo/tarea/perfil, totales rango. Sin USD ni costo interno.
- Interno: totales USD (rate KLG y costo interno), horas con IA + tareas agilizables detalladas, sugerencias de precio al partner (margenes multiples), monto en moneda original si aplica, viabilidad numerica + cualitativa, supuestos y riesgos.
- Falla ruidosa si el template referencia un campo no provisto.
- Numeros formateados con precision razonable (0 decimales para horas, 2 para USD).
- Entry point: `scripts/render_outputs.py`.
