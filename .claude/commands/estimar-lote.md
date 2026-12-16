---
description: Corre el pipeline de /estimar sobre TODAS las subcarpetas no vacias de un inbox de lote. Uso: /estimar-lote <inbox/mp-FECHA/>
argument-hint: <inbox/mp-FECHA/>
---

Objetivo: barrido batch. Procesa en una sola pasada todas las licitaciones cuyos adjuntos ya estan en `inbox/mp-<FECHA>/<N>/`. Las carpetas vacias se interpretan como licitaciones descartadas por el usuario y se saltean.

Argumento recibido: `$ARGUMENTS`. Debe ser una ruta a `inbox/mp-<FECHA>/` (la carpeta padre que contiene las subcarpetas numeradas).

## Paso 0 — Validar argumento

- Verifica que `$ARGUMENTS` existe y es un directorio.
- Extrae `<cliente>` = nombre basename del argumento (ej: `mp-2026-12-16`).
- Obtiene `<hoy>` = fecha de hoy (`Get-Date -Format yyyy-MM-dd` en PowerShell).

## Paso 1 — Listar subcarpetas a procesar

Lista las subcarpetas de `$ARGUMENTS` ordenadas numericamente (`1/`, `2/`, `3/`, ...). Para cada una, contar cuantos archivos tiene:

- **Vacia (0 archivos):** saltear. Marcar en la tabla final como "descartada".
- **No vacia:** procesar segun los pasos 2-7.

Mantener un acumulador de resultados por licitacion (numero, status, veredicto, path).

## Paso 2 — Por cada subcarpeta no vacia: parsear documentos

```bash
python -m scripts.parse_docs "inbox/<cliente>/<N>" --cliente <cliente> --slug <N> --hoy <hoy>
```

Si el exit es != 0, marcar la licitacion como "ERROR_PARSE" en el acumulador y continuar con la siguiente. **No detener el lote.**

## Paso 3 — Preparar contexto

```bash
python -m scripts.prepare_context "estimaciones/<hoy>/<cliente>/<N>" --hoy <hoy>
```

Si falla, marcar "ERROR_CONTEXT" y seguir.

## Paso 4 — Invocar subagent estimador-klg

Delega al subagent `estimador-klg` con el prompt:

> Estima esta licitacion. Carpeta de trabajo: `estimaciones/<hoy>/<cliente>/<N>`. Leé `contexto.md` y todos los `docs-normalizados/*.md`. Producí `agent-output.json` en esa misma carpeta siguiendo tu schema. No calcules totales ni USD.

## Paso 5 — Validar agent-output.json

```bash
python -c "import json; from scripts.lib.schema import parse_agent_output; parse_agent_output(json.load(open('estimaciones/<hoy>/<cliente>/<N>/agent-output.json',encoding='utf-8')))"
```

Si falla, reintentar UNA vez al subagent pidiendo que corrija el error especifico. Si vuelve a fallar, marcar "ERROR_SCHEMA" y seguir.

## Paso 6 — Renderizar entregables

```bash
python -m scripts.render_outputs "estimaciones/<hoy>/<cliente>/<N>" --hoy <hoy>
```

## Paso 7 — Auto-desglose si margen competitivo >= 0%

- Lee `estimaciones/<hoy>/<cliente>/<N>/estimacion-interna.md`.
- Busca en "Analisis competitivo del precio del pliego" el "Margen competitivo" (fila final, columna % del total).
- Si margen >= 0% (incluye 0.0%), delega al subagent `revisor-desglose-klg`:

  > Genera el desglose por perfil x etapa para la licitacion en `estimaciones/<hoy>/<cliente>/<N>`. Lee `agent-output.json`, `contexto.md`, `docs-normalizados/*.md` y `estimacion-interna.md`. Produci `desglose-por-perfil.md` en la misma carpeta. Fecha del analisis: <hoy>.

- Si no, saltear silenciosamente.

## Paso 8 — Capturar veredicto para la tabla final

Del `estimacion-interna.md` extraer:
- Veredicto cualitativo (subagent): `viable | ajustado | no-viable`.
- Descarte estructural si aparece banner "DESCARTE ESTRUCTURAL" (infra-pura o presencialidad).
- Margen competitivo si existe.

Marcar la licitacion en el acumulador con status "OK" y los valores extraidos.

## Paso 8b — Marcar estado en cache del scanner

Para cerrar el loop con el scanner (que las procesadas no reaparezcan en el proximo scan), marcar el estado segun veredicto:

- Veredicto `no-viable` o descarte estructural → `descartada`
- Veredicto `viable` o `ajustado` → `en_estudio`
- `ERROR_*` → no marcar (queda `nueva` para reintento)

```bash
python -m scripts.scan_mercado_publico --marcar <CODIGO> descartada
# o:
python -m scripts.scan_mercado_publico --marcar <CODIGO> en_estudio
```

El `<CODIGO>` viene del `agent-output.json.licitacion.codigo_mercado_publico` o del mapping del HTML del scanner. Si no se puede inferir, saltear este paso silenciosamente (no frena el lote).

## Paso 9 — Reporte final al usuario

Al terminar el loop, imprimi UNA SOLA tabla markdown:

```
| # | Codigo | Status | Veredicto | Margen comp. | Horas | Path interno |
|---|--------|--------|-----------|-------------|-------|-------------|
| 1 | ...    | OK     | viable    | +12.5%       | 320-480 | estimaciones/... |
| 2 | ...    | OK     | no-viable (infra-pura) | -   | 180-240 | estimaciones/... |
| 3 | ...    | descartada | - | - | - | - |
| 4 | ...    | ERROR_SCHEMA | - | - | - | estimaciones/... (revisar) |
```

El codigo de licitacion lo inferis buscando en el ultimo HTML del scanner (`estimaciones/scanner/*.html`) el mapping numero -> codigo. Si no esta claro, dejar la columna vacia y usar solo el numero.

Debajo de la tabla, 2 lineas de resumen:
- "X licitaciones viables, Y ajustadas, Z no-viables, W descartadas, E errores."
- Sugerir: para cada viable, revisar `estimacion-externa.md` antes de enviar al partner.

No corras `/recotizar` automaticamente. Si el usuario quiere ajustar alguna puntual, usa `/recotizar <ruta>` manualmente.

## Notas

- El cache FX debe estar fresco. Si `prepare_context` falla por FX stale, correr `python -m scripts.fetch_fx --hoy <hoy>` antes de reintentar.
- Los errores por licitacion NO frenan el lote — el objetivo es tener resultados para todas las procesables.
- Si el lote tarda mucho (15+ licitaciones), ir reportando progreso cada 5 procesadas.
