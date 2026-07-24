---
description: Genera desglose de tareas por perfil x etapa sobre una estimacion ya renderizada. Uso: /revisar-desglose <ruta-estimacion>
argument-hint: <ruta-estimacion>
---

Objetivo: producir `desglose-por-perfil.md` en la carpeta de una estimacion ya validada, para verificacion humana de horas por perfil y etapa.

Argumento recibido: `$ARGUMENTS`. Debe ser una ruta a un subdirectorio de `estimaciones/` con `agent-output.json` y `estimacion-interna.md` ya generados.

## Paso 1 — Validar argumento

- Verifica que `$ARGUMENTS` existe y contiene `agent-output.json` y `estimacion-interna.md`.
- Si falta cualquiera de los dos, detente y avisa que primero hay que correr `/estimar`.

## Paso 2 — Check de margen competitivo

- Lee `estimacion-interna.md`.
- Buscá la seccion "Analisis competitivo del precio del pliego".
- Extrae el valor de "Margen competitivo" (fila final de la tabla).
- Si el margen es < 0%: **detente** y reporta: "Margen competitivo negativo (<X>%). El desglose por perfil solo se genera para licitaciones con margen ≥ 0%. Si necesitas el desglose para negociar bajada con el partner, pasa `--forzar` como argumento adicional."
- Si `$ARGUMENTS` contiene `--forzar`, saltea este check.
- Si el margen es ≥ 0%: continua.

## Paso 3 — Fecha de hoy

- Ejecuta `Get-Date -Format yyyy-MM-dd` (PowerShell) o `date -I` (bash) para obtener `<hoy>` en formato `YYYY-MM-DD`.

## Paso 4 — Invocar subagent revisor-desglose-klg

Delega al subagent `revisor-desglose-klg` con este prompt:

> Genera el desglose por perfil x etapa para la licitacion en `$ARGUMENTS` (sin el flag `--forzar` si estaba). Lee `agent-output.json`, `contexto.md`, `docs-normalizados/*.md` (para detectar etapas del pliego) y `estimacion-interna.md` (para el analisis competitivo). Produci `desglose-por-perfil.md` en la misma carpeta. Sigue el formato de tu system prompt. Fecha del analisis: <hoy>.

## Paso 5 — Verificar salida

- Confirma que `desglose-por-perfil.md` fue creado.
- Muestra al usuario:
  - Path al archivo generado.
  - Resumen de una linea: horas totales por perfil (top 3).
  - Cantidad de "Puntos de atencion" que planteo el revisor (si hay).
