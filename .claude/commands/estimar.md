---
description: Estima esfuerzo de una licitacion desde inbox. Uso: /estimar <ruta-inbox>
argument-hint: <ruta-inbox>
---

Objetivo: procesar una licitacion end-to-end desde `inbox/<cliente>/<slug>/` hasta los dos entregables MD.

Argumento recibido: `$ARGUMENTS`. Debe ser una ruta a un subdirectorio de `inbox/` con documentos.

Ejecuta esta secuencia estrictamente en orden. Si cualquier paso falla, detente y reporta el error.

## Paso 1 — Validar argumento

- Verifica que `$ARGUMENTS` existe como directorio y contiene documentos.
- Extrae `<cliente>` y `<slug>` del path: `inbox/<cliente>/<slug>` → cliente=carpeta padre, slug=carpeta final.

## Paso 2 — Fecha de hoy

- Ejecuta `Get-Date -Format yyyy-MM-dd` (PowerShell) o `date -I` (bash) para obtener `<hoy>` en formato `YYYY-MM-DD`.

## Paso 3 — Parsear documentos

```bash
python -m scripts.parse_docs "$ARGUMENTS" --cliente <cliente> --slug <slug> --hoy <hoy>
```

Verifica exit 0. Si falla, detente.

## Paso 4 — Fetch FX + preparar contexto

```bash
python -m scripts.prepare_context "estimaciones/<hoy>/<cliente>/<slug>" --hoy <hoy>
```

## Paso 5 — Invocar subagent estimador-klg

Delega al subagent `estimador-klg` con el prompt siguiente. Le pasas la ruta absoluta a la estimacion, no el contexto inline.

Prompt al subagent:

> Estima esta licitacion. Carpeta de trabajo: `estimaciones/<hoy>/<cliente>/<slug>`. Leé `contexto.md` y todos los `docs-normalizados/*.md`. Producí `agent-output.json` en esa misma carpeta siguiendo tu schema. No calcules totales ni USD.

## Paso 6 — Validar `agent-output.json`

Verifica que existe y valida contra el schema:

```bash
python -c "import json,sys; from scripts.lib.schema import parse_agent_output; parse_agent_output(json.load(open('estimaciones/<hoy>/<cliente>/<slug>/agent-output.json',encoding='utf-8')))"
```

Si falla la validacion, reintenta una vez pidiendo al subagent que corrija el error especifico. Si vuelve a fallar, guarda el JSON como `agent-output.raw.json` y detente reportando el error.

## Paso 7 — Renderizar entregables

```bash
python -m scripts.render_outputs "estimaciones/<hoy>/<cliente>/<slug>" --hoy <hoy>
```

## Paso 8 — Auto-desglose si margen competitivo ≥ 0%

- Lee `estimaciones/<hoy>/<cliente>/<slug>/estimacion-interna.md`.
- Buscá la seccion "Analisis competitivo del precio del pliego" y extrae el valor de "Margen competitivo" (fila final de la tabla, columna "% del total").
- Si el margen es ≥ 0% (incluye 0.0%), delega al subagent `revisor-desglose-klg` con el prompt:

  > Genera el desglose por perfil x etapa para la licitacion en `estimaciones/<hoy>/<cliente>/<slug>`. Lee `agent-output.json`, `contexto.md`, `docs-normalizados/*.md` y `estimacion-interna.md`. Produci `desglose-por-perfil.md` en la misma carpeta. Sigue el formato de tu system prompt. Fecha del analisis: <hoy>.

- Si el margen es < 0% o no hay `precio_total_pliego`, saltea este paso silenciosamente (no es un error).

## Paso 9 — Reporte al usuario

Imprimi en el chat:

- Path de `estimacion-externa.md` (para el partner).
- Path de `estimacion-interna.md` (para KLG).
- Si se genero `desglose-por-perfil.md`, mencionalo tambien.
- Resumen ultra-breve: total horas bajo/alto, USD KLG bajo/alto, veredicto de viabilidad, margen competitivo (si aplica).
- Indica que se puede editar `correcciones.md` y correr `/recotizar` si hace falta.
