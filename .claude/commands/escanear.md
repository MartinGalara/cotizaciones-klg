---
description: Escanea licitaciones nuevas en Mercado Publico. Uso: /escanear [N|marcar CODIGO ESTADO|listar ESTADO]
argument-hint: [N dias | marcar CODIGO ESTADO | listar ESTADO]
---

Objetivo: operar el scanner de Mercado Publico Chile (`scripts/scan_mercado_publico.py`) como comando conversacional, sin que el usuario tenga que acordarse de los flags.

Argumento recibido: `$ARGUMENTS`.

## Parseo del argumento

Determina el modo segun `$ARGUMENTS`:

- **Vacio** → modo rutina: `--desde-ultimo-scan` (la primera vez barre 30 dias, despues el delta desde el ultimo scan con solape de 1 dia).
- **Un numero entero N** (ej. `7`) → `--dias N`.
- **`marcar <CODIGO> <ESTADO>`** → `--marcar <CODIGO> <ESTADO>`. Estados validos: `nueva`, `descartada`, `en_estudio`, `ofertada`, `ganada`, `perdida`.
- **`listar <ESTADO>`** → `--listar <ESTADO>`.
- **Cualquier otra cosa** → responder con el uso y detenerse.

## Ejecucion

Correr el CLI con el venv del repo:

```powershell
.venv\Scripts\python.exe scripts/scan_mercado_publico.py <flags>
```

Capturar stdout completo. Si exit != 0, mostrar el error y detener.

## Reporte al usuario

### Si fue un scan (vacio o N dias)

- Mostrar el breakdown final: cuantos HOT / WARM / COLD aparecieron.
- Si hay HOT, listar los codigos y nombres (truncados a 70 chars).
- Dar el path del markdown generado (`estimaciones/scanner/<timestamp>.md`).
- Mostrar la linea `Estados: ...` para que el usuario vea el estado del cache.
- Sugerir el siguiente paso solo si hay HOT: "Para marcar una como `en_estudio`: /escanear marcar CODIGO en_estudio".

### Si fue `marcar`

- Mostrar la linea `OK: CODIGO -> estado=...` que imprime el CLI.
- No sugerir nada extra.

### Si fue `listar`

- Mostrar el listado completo.
- Si la lista esta vacia, decirlo explicitamente.

## Notas

- El cache (`catalogo/scanner-cache.local.json`) y el ticket (`catalogo/secrets.local.yaml`) estan gitignored. Nunca los commitees.
- El markdown generado en `estimaciones/scanner/` tambien esta gitignored.
- No corras scans redundantes: el modo rutina (`$ARGUMENTS` vacio) ya hace dedupe.
