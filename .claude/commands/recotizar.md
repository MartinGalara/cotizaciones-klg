---
description: Recotiza una estimacion aplicando correcciones humanas. Uso: /recotizar <ruta-estimacion>
argument-hint: <ruta-estimacion>
---

Objetivo: re-invocar al subagent estimador incluyendo `correcciones.md` en el contexto y regenerar los entregables.

Argumento recibido: `$ARGUMENTS`. Debe ser una carpeta bajo `estimaciones/<cliente>/<fecha>-<slug>/`.

## Paso 1 — Validaciones

- Verifica que existe `$ARGUMENTS/agent-output.json`.
- Verifica que existe `$ARGUMENTS/correcciones.md` con contenido.
- Si no existe `correcciones.md`, detente pidiendo al usuario que lo cree primero.

## Paso 2 — Versionar el JSON actual

Cuenta `N` = cantidad de archivos `agent-output.v*.json` existentes. Renombra el actual:

```powershell
Move-Item "$ARGUMENTS/agent-output.json" "$ARGUMENTS/agent-output.v<N+1>.json"
```

## Paso 3 — Obtener fecha de hoy

`Get-Date -Format yyyy-MM-dd` → `<hoy>`.

## Paso 4 — Refrescar contexto

```bash
python -m scripts.prepare_context "$ARGUMENTS" --hoy <hoy>
```

## Paso 5 — Invocar subagent con correcciones

Delega al subagent `estimador-klg`:

> Recotiza esta licitacion aplicando las correcciones humanas. Carpeta: `$ARGUMENTS`. Además de `contexto.md` y `docs-normalizados/`, leé `correcciones.md` — contiene ajustes puntuales que debes aplicar. Producí un nuevo `agent-output.json` en esa carpeta. Las versiones anteriores estan en `agent-output.v*.json` como referencia si te ayudan.

## Paso 6 — Validar y renderizar

Igual que `/estimar` pasos 6 y 7.

## Paso 7 — Reporte

Imprimi diff resumido entre la version anterior (`agent-output.v<N+1>.json`) y la nueva (`agent-output.json`):

- Cambios en total de horas bajo/alto.
- Modulos agregados / eliminados.
- Cambios en veredicto de viabilidad.

Sugeri al usuario ejecutar `/aprender $ARGUMENTS` si la estimacion ya esta firme.
