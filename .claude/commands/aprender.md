---
description: Destila aprendizajes de una estimacion firme y propone updates al catalogo. Uso: /aprender <ruta-estimacion>
argument-hint: <ruta-estimacion>
---

Objetivo: leer una estimacion cerrada + correcciones + decisiones y proponer (no aplicar) actualizaciones al catalogo KLG.

Argumento: `$ARGUMENTS`. Carpeta bajo `estimaciones/`.

## Paso 1 — Validaciones

- Verifica que existen: `agent-output.json`, `estimacion-externa.md`, `estimacion-interna.md`.
- Si existe `correcciones.md` y `decisiones.md`, mejor (son la fuente rica de aprendizaje).

## Paso 2 — Leer material

Abri y lee todos los archivos anteriores mas el catalogo actual:

- `catalogo/modulos-tipicos.md`
- `catalogo/ajustes-por-cliente.md`
- `catalogo/aprendizajes.md`

## Paso 3 — Destilar aprendizajes

Extrae de las correcciones + decisiones patrones que puedan generalizarse:

- **Rangos historicos ajustables:** ¿alguna tarea/modulo con horas que ajusten los rangos del catalogo?
- **Ajustes por cliente:** ¿algun patron especifico de este cliente?
- **Aprendizajes generales:** ¿alguna leccion no atada a un modulo especifico?

## Paso 4 — Presentar diffs propuestos

Para cada archivo del catalogo con cambios propuestos, mostra al usuario un diff en formato markdown:

```
### Cambios propuestos a `catalogo/modulos-tipicos.md`

- Login SSO: rango actual `24–48 h` → propuesto `28–56 h`.
  Razon: correccion en licitacion 2026-07-20 acme (subestimacion de 15 %).

### Cambios propuestos a `catalogo/aprendizajes.md`

+ RFPs con requerimientos formulados como user stories rara vez cubren edge cases → aplicar +15 % de contingencia en modulos con >5 stories.
```

## Paso 5 — Pedir confirmacion

Pregunta al usuario cual/es cambios acepta. Aplica solo los aceptados.

Al aplicar:
- Usa `Edit` para insertar/reemplazar en el archivo del catalogo correspondiente.
- Referencia la estimacion origen en el texto agregado (ej: "_actualizado a partir de estimaciones/acme/2026-07-20-portal, 2026-07-20_").

## Paso 6 — Commit

Tras aplicar, ejecuta:

```bash
git add catalogo/
git commit -m "feat: aprendizajes destilados desde <ruta-estimacion>"
```

## Regla dura

**Nunca modifiques el catalogo sin confirmacion explicita del usuario.** El diff es la salida principal; los cambios aplicados son la consecuencia de un si explicito.
