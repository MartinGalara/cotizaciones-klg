# Capability: aprender-de-correcciones

## Purpose

Destilar patrones reusables desde una estimacion cerrada + sus correcciones humanas hacia el catalogo (`modulos-tipicos.md`, `ajustes-por-cliente.md`, `aprendizajes.md`).

## Requirements

- Slash command `/aprender <ruta-estimacion>`.
- Lee `estimacion-externa.md`, `estimacion-interna.md`, `correcciones.md`, `decisiones.md`, y el catalogo actual.
- **Propone diffs; no aplica automaticamente.** El usuario confirma cual/es aceptar.
- Cada cambio aplicado incluye referencia a la estimacion origen y fecha.
- Al aplicar cambios, hace un commit con mensaje `feat: aprendizajes destilados desde <ruta>`.

## Rationale

Aplicar aprendizajes automaticamente contaminaria el catalogo con ruido. El humano es el filtro necesario para que los aprendizajes sean utiles y no reactivos a un caso extremo.
