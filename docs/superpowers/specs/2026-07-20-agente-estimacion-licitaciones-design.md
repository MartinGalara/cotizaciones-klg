# Agente de Estimación de Licitaciones — Diseño

**Proyecto:** cotizaciones-klg
**Fecha:** 2026-07-20
**Estado:** Diseño aprobado, pendiente plan de implementación
**Owner:** Martín Galará (KLG S.A.)

---

## 1. Contexto

KLG S.A. es una software factory que recibe licitaciones (RFPs) de dos partners intermediarios. Actualmente la estimación de esfuerzo se hace manualmente: leer el RFP, desglosar en módulos, estimar horas por módulo, convertir a precio y presentar al partner que a su vez añade su margen antes de facturar al cliente final.

Este proyecto construye un **agente asistido por scripts** que automatiza ese proceso, produce dos entregables por licitación (uno para el partner, uno interno), y acumula aprendizaje capitalizable sobre estimaciones pasadas y correcciones humanas.

### Parámetros de negocio

| Parámetro | Valor |
|-----------|-------|
| Rate KLG al partner | USD 20/h |
| Costo interno KLG | USD 13/h |
| Rate por perfil | No aplica — rate único |
| Monedas de entrada | USD, ARS (blue/oficial), UF chilena |
| Modelo comercial | "Llave en mano" — KLG dirige, partner es intermediario |

### Interfaz

Chat de Claude Code. Sin app propia, sin UI web. El usuario deja documentos en una carpeta, ejecuta un slash-command, revisa outputs generados como archivos markdown en el repo.

---

## 2. Alcance

### In-scope

- Ingesta de licitaciones desde `inbox/` en formatos PDF (con texto seleccionable), DOCX, MD y XLSX.
- Extracción y normalización a markdown.
- Estimación de esfuerzo desglosada por módulo y por tarea (perfil informativo, no cambia precio).
- Rango bajo/alto de horas hombre + estimación con aceleración por IA + tareas específicas donde aplica.
- Conversión de moneda ARS/UF → USD vía APIs públicas (dolarapi.com, mindicador.cl).
- Cálculo de precios: rate KLG, costo, margen sugerido para el partner, monto en moneda original.
- Análisis de viabilidad: veredicto viable / ajustado / no-viable con rationale.
- Dos entregables por licitación:
  - **Externo (partner):** desglose de horas hombre finales por tarea y por perfil.
  - **Interno (KLG):** total en USD, horas ahorrables con IA + tareas específicas, análisis de viabilidad.
- Historial versionado en git por licitación con documentos originales, normalizados, output del agente, correcciones y decisiones.
- Aprendizaje capitalizable: catálogo de módulos típicos, ajustes por cliente y aprendizajes destilados de correcciones — todos actualizados con revisión humana.
- Comando de recotización tras correcciones manuales.
- Comando de aprendizaje que propone (no aplica) updates al catálogo.

### Out-of-scope

- OCR para PDFs escaneados (aborto explícito).
- UI web o aplicación standalone.
- Rates diferenciados por perfil (queda como evolución futura si aparece la necesidad).
- Facturación, gestión de proyectos, timesheets — solo estimación pre-venta.
- Envío automático a los partners.
- Multi-usuario o autenticación.

---

## 3. Arquitectura — tres capas

### Capa 1 — Scripts Python (determinísticos)

Todo lo que tiene una respuesta correcta:

- Parseo de documentos → markdown normalizado.
- Fetch de tipo de cambio (ARS y UF) con cache diario.
- Cálculos numéricos: totales, aplicación de rate, conversión de monedas, márgenes, viabilidad aritmética.
- Renderizado de los dos entregables finales desde templates Jinja2.

### Capa 2 — Agente Claude (`estimador-klg`)

Todo lo que requiere criterio:

- Comprensión del RFP a partir de los markdown normalizados.
- Propuesta de desglose de módulos apoyándose en el catálogo KLG + ajustes por cliente + aprendizajes.
- Estimación de horas bajo/alto por tarea.
- Marcado de tareas AI-agilizables con % de aceleración estimada y notas de por qué.
- Análisis cualitativo de viabilidad (razones y sugerencias).
- **Produce JSON estructurado, no markdown final.** El script se encarga del render.

### Capa 3 — Usuario

Interfaz vía chat:

- Deja documentos en `inbox/<cliente>/<slug>/`.
- Ejecuta `/estimar <ruta-inbox>` en el chat.
- Revisa outputs, edita `correcciones.md` y `decisiones.md`.
- Ejecuta `/recotizar <ruta-estimacion>` para re-generar con las correcciones.
- Ejecuta `/aprender <ruta-estimacion>` cuando la estimación está firme.

### Frontera clave

**El LLM nunca produce números finales al output.** Solo horas estimadas por tarea (input estructurado) que el script totaliza y multiplica. Elimina errores aritméticos y drift entre lo que el agente dice y lo que muestra el entregable.

**Comunicación entre capas:** JSON en disco (`agent-output.json`). Reproducible, versionable, inspeccionable.

---

## 4. Layout de directorios

```
cotizaciones-klg/
├── inbox/                          # docs a estimar (git-ignored)
│   └── <cliente>/<slug>/
│       └── *.pdf, *.docx, ...
│
├── estimaciones/                   # historial versionado
│   └── <cliente>/YYYY-MM-DD-<slug>/
│       ├── docs-originales/        # copia inmutable
│       ├── docs-normalizados/      # markdown extraído
│       ├── contexto.md             # brief al agente
│       ├── agent-output.json       # salida estructurada del LLM
│       ├── agent-output.v<N>.json  # versiones anteriores tras recotizar
│       ├── estimacion-externa.md   # entregable partner
│       ├── estimacion-interna.md   # entregable KLG
│       ├── correcciones.md         # ajustes manuales
│       ├── decisiones.md           # rationale
│       └── run.log                 # trazabilidad de ejecución
│
├── catalogo/
│   ├── modulos-tipicos.md          # taxonomía + rangos históricos
│   ├── ajustes-por-cliente.md      # patrones por partner
│   ├── aprendizajes.md             # destilado curado de correcciones
│   ├── fx-cache.json               # cache diario de tipos de cambio
│   └── config.yaml                 # rate, costo, márgenes, endpoints FX
│
├── templates/
│   ├── output-externo.md.j2
│   └── output-interno.md.j2
│
├── scripts/
│   ├── parse_docs.py               # inbox → docs-normalizados/
│   ├── fetch_fx.py                 # APIs → cache
│   ├── prepare_context.py          # arma contexto.md
│   ├── render_outputs.py           # JSON + templates → 2 MDs
│   └── lib/
│       ├── parsers.py              # pdfplumber, python-docx, openpyxl
│       ├── fx.py                   # clientes APIs + cache TTL
│       ├── pricing.py              # rate, margen, viabilidad numérica
│       └── schema.py               # pydantic models
│
├── .claude/
│   ├── agents/
│   │   └── estimador-klg.md        # subagent
│   └── commands/
│       ├── estimar.md              # /estimar
│       ├── recotizar.md            # /recotizar
│       └── aprender.md             # /aprender
│
├── openspec/                       # capabilities del agente versionadas
│   ├── changes/
│   └── specs/
│
├── tests/
│   ├── test_parsers.py
│   ├── test_fx.py
│   ├── test_pricing.py
│   ├── test_schema.py
│   └── fixtures/
│
├── docs/superpowers/specs/         # este archivo
│
├── pyproject.toml
├── .python-version
└── README.md
```

**Notas:**

- `inbox/` git-ignored. Los originales se copian a `estimaciones/.../docs-originales/`.
- `estimaciones/` versionado — es el corazón del aprendizaje.
- `catalogo/config.yaml` guarda parámetros de negocio. Editable sin tocar código.
- Templates Jinja2 separan forma de contenido.
- `agent-output.json` con schema Pydantic — fallo ruidoso si el LLM devuelve algo malformado.

---

## 5. Flujo de datos end-to-end

**Paso 1 — Ingreso.** El usuario copia documentos a `inbox/<cliente>/<slug>/`.

**Paso 2 — `/estimar inbox/<cliente>/<slug>`** dispara la secuencia siguiente.

**2a — `parse_docs.py`.**
- Detecta formato de cada archivo, extrae texto a `docs-normalizados/*.md`.
- Copia originales a `docs-originales/`.
- Crea `estimaciones/<cliente>/YYYY-MM-DD-<slug>/`.
- Aborta con error explícito si algún doc falla el parseo.

**2b — `fetch_fx.py`.**
- Trae ARS blue+oficial (dolarapi.com) y UF chilena (mindicador.cl).
- Cachea en `catalogo/fx-cache.json` por día.
- Sin internet: usa cache más reciente si < 7 días y marca staleness; si no, aborta.

**2c — `prepare_context.py`.**
- Construye `contexto.md` con: fecha, cliente, moneda detectada en el RFP, FX del día, rate/costo/margen desde `config.yaml`, y contenido de `modulos-tipicos.md` + `ajustes-por-cliente.md` + `aprendizajes.md`.

**2d — Claude invoca al subagent `estimador-klg`.**
- Consume `contexto.md` + todos los `docs-normalizados/*.md`.
- Produce `agent-output.json` validado por Pydantic. Ejemplo (valores sintéticos):

```json
{
  "cliente": "acme-corp",
  "moneda_original": "ARS",
  "resumen_ejecutivo": "…",
  "modulos": [
    {
      "nombre": "Autenticación y RBAC",
      "tareas": [
        {
          "desc": "Login SSO",
          "perfil": "backend-sr",
          "horas_bajo": 24,
          "horas_alto": 40,
          "ai_agilizable_pct": 30,
          "ai_notas": "boilerplate scaffolding, tests"
        }
      ]
    }
  ],
  "supuestos": ["…"],
  "riesgos": ["…"],
  "viabilidad": {
    "veredicto": "viable | ajustado | no-viable",
    "razones": "…",
    "sugerencias": "…"
  }
}
```

- El agente **no** calcula totales ni USD.

**2e — `render_outputs.py`.**
- Carga `agent-output.json` + `config.yaml` + FX.
- Cálculos determinísticos en `pricing.py`:
  - Totales por módulo y globales (rango bajo/alto).
  - Total con IA = `Σ horas × (1 − ai_agilizable_pct/100)`.
  - USD a KLG = `horas × 20`.
  - Costo interno = `horas × 13`.
  - Monto sugerido en moneda original = `USD × FX` (con nota del tipo de cambio usado).
  - Rango sugerido al partner: +15% / +20% / +25% sobre USD KLG.
  - Viabilidad numérica: si el rango cubre costo + margen razonable.
- Renderiza `estimacion-externa.md` y `estimacion-interna.md` con Jinja2.
- Claude imprime resumen en el chat con links a los archivos.

**Paso 3 — Revisión y corrección.**
- El usuario edita `correcciones.md` con notas concretas.
- Documenta rationale en `decisiones.md`.
- Ejecuta `/recotizar estimaciones/<...>`.
- El command re-invoca al agente incluyendo `correcciones.md` en el contexto → nuevo `agent-output.json` → re-render.
- Preserva `agent-output.v<N>.json` para trazabilidad.

**Paso 4 — `/aprender <ruta>`.**
- Un subagent (o el mismo en modo "aprender") lee `estimacion-externa.md` + `estimacion-interna.md` + `correcciones.md` + `decisiones.md`.
- Propone updates a `modulos-tipicos.md`, `ajustes-por-cliente.md` o `aprendizajes.md`.
- **No los aplica automático:** muestra diff, el usuario confirma. Evita contaminación del catálogo.

---

## 6. Manejo de errores

Regla general: **ningún error se convierte en un output parcial pero pasable.** O sale bien o no sale.

**Parseo (`parse_docs.py`)**
- PDF sin texto extraíble (escaneado): aborta con mensaje `PDF sin texto: <archivo>. Convertí a texto antes de reintentar (OCR fuera de scope)`.
- Formato no soportado: aborta listando formatos aceptados.
- Doc corrupto: aborta propagando la excepción original.

**FX (`fetch_fx.py`)**
- API caída / timeout: usa cache reciente (< 7 días) o aborta.
- Cache stale marcado en el output: `⚠ FX del YYYY-MM-DD (X días de antigüedad)`.

**Agente (`estimador-klg`)**
- Output no valida contra schema: reintenta 1 vez con el error como feedback; si vuelve a fallar, guarda raw en `agent-output.raw.json` y aborta con instrucciones para revisión manual.
- Módulo sin tareas o tareas sin horas: aborta.
- Total absurdo (< 8 h o > 10.000 h): warning explícito para revisión humana, no aborta.

**Render (`render_outputs.py`)**
- Falla de template Jinja2: aborta con línea del error.
- Config faltante: aborta con nombre del campo esperado.

**Logging:** cada `/estimar` deja `estimaciones/<...>/run.log` con timestamps, versiones de FX usadas y stdout/stderr de cada paso.

---

## 7. Testing

Foco en las partes determinísticas. El LLM no se testea automáticamente — se valida por revisión humana.

**Unit tests (pytest)**
- `test_parsers.py`: fixtures sintéticas (PDF/DOCX/XLSX generados) → texto esperado. Cubre tablas, encabezados, listas.
- `test_fx.py`: mocks de dolarapi y mindicador. Verifica cache TTL, staleness warning, fallback.
- `test_pricing.py`: tabla de casos horas + rate + margen + FX → totales exactos.
- `test_schema.py`: valida JSONs bien formados y detecta malformados esperables.

**Contract test del agente**
- Un test smoke con RFP sintético mínimo → verifica que el agente produce JSON schema-válido. No testea valores de horas.

**No E2E automatizado.** Validación end-to-end humana sobre licitaciones históricas.

**Coverage target:** 80% en `scripts/lib/`.

---

## 8. Integración con OpenSpec

OpenSpec versiona las capabilities del agente. Cada capability recibe su carpeta bajo `openspec/specs/`, y cada evolución entra como `openspec/changes/<change-name>/`.

Capabilities iniciales previstas:

- `parsear-documentos` — soporte de formatos, normalización.
- `obtener-tipo-de-cambio` — fuentes, cache, staleness.
- `estimar-modulos` — comportamiento del subagent, schema del output.
- `calcular-precio` — rate, márgenes, viabilidad numérica.
- `renderizar-entregables` — templates y forma final.
- `aprender-de-correcciones` — flujo del comando `/aprender`.

Cada mejora significativa al agente (nuevo formato soportado, nuevo cálculo, nuevo template) entra como openspec change antes de implementarse.

---

## 9. Riesgos y mitigaciones

| Riesgo | Impacto | Mitigación |
|--------|---------|-----------|
| LLM produce horas inconsistentes entre licitaciones similares | Erosión de calidad de estimación | Catálogo + aprendizajes + comparación explícita con historial en `contexto.md` |
| PDF escaneado bloquea el flujo | Aborto sin salida | Documentar workaround (OCR manual o export desde el generador original); considerar OCR como capability futura |
| APIs de FX caídas simultáneamente | Bloqueo o valores stale | Cache local + fallback + warning explícito en el output |
| Contaminación del catálogo por aprendizajes malos | Estimaciones futuras sesgadas | `/aprender` propone, no aplica; usuario aprueba con diff visible |
| Schema del agente cambia y rompe históricos | Reproducibilidad rota | Schema versionado en `scripts/lib/schema.py`; JSONs viejos permanecen legibles con versión declarada en el archivo |
| Errores aritméticos del LLM en outputs | Precios incorrectos al partner | Frontera dura: LLM no calcula totales, solo horas |

---

## 10. Convenciones y restricciones

- Convenciones de commit: seguir `~/.claude/rules/project-conventions.md`. Este repo no tiene ticket EISLCOBIMI-XX, se usan commits sin prefijo (`type: descripción`).
- No hay ruta `/modules` en este proyecto; la restricción global sobre `/modules` no aplica.
- Todos los archivos escritos son UTF-8, LF.
- Python target: 3.11+.

---

## 11. Definición de "listo"

El diseño se considera implementado cuando:

- `/estimar`, `/recotizar` y `/aprender` funcionan end-to-end sobre una licitación real.
- Los dos entregables markdown se generan correctamente con números coherentes.
- El catálogo se actualiza vía flujo de aprobación humana.
- Tests unitarios verdes con ≥ 80 % de coverage en `scripts/lib/`.
- README raíz documenta el flujo completo con un ejemplo.
- Al menos una capability inicial vive en `openspec/specs/`.
