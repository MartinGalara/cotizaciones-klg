# Ronda 4 — Multi-moneda, OCR por visión, filtrado de ingesta, sanity checks

**Proyecto:** cotizaciones-klg
**Fecha:** 2026-07-24
**Estado:** Diseño aprobado, pendiente plan de implementación
**Owner:** Martín Galará (KLG S.A.)

---

## 1. Contexto

Rondas 1-3 dejaron el pipeline funcional para una licitación en ARS (gobierno-bsas). Con 4 licitaciones nuevas en el inbox se identificaron gaps que bloquean o degradan seriamente el procesamiento:

| Licitación | Cliente | Moneda | PDFs escaneados | Otros |
|-----------|---------|--------|-----------------|-------|
| gobierno-bsas | GCABA | ARS | no | funciona |
| slep-chiloe | SLEP Chiloé | CLP $60M | 3/4 PDFs | docx OK |
| subsecretaria-energia-chile | Subsec. Energía Chile | UF 1.650 | no | Convenio Marco 2239-19-LR23 |
| aduanas-chile | Servicio Nacional de Aduanas | (probable UF) | 100% (1/1) | mismo Convenio Marco |
| municipalidad-torres-del-paine | Municip. Torres del Paine | CLP $30M | 1/4 PDFs (redundante) | 5 anexos plantilla + 1 decreto que hubo que borrar manualmente |

Se identificaron **10 gaps**, agrupados por urgencia:

- **Bloqueantes (2):** moneda CLP no soportada; PDFs escaneados abortan el pipeline.
- **Alto valor (3):** priorizar contenido legible sobre escaneados redundantes; filtrado de docs no-scope (anexos, decretos, formularios); sanity check de presupuesto irrisorio.
- **Defensivas (5):** vigencia estructurada; convenio marco chileno; glosario de normativa chilena; rol de documento; transferencia código/IP.

El alcance de esta ronda es **cerrar los 10 gaps**.

---

## 2. Alcance

### In-scope

- Agregar `CLP` al enum `moneda_original` del schema.
- Estrategia OCR por **renderizado de páginas + visión del subagent** (sin dependencias system-level).
- Filtrado automático en `parse_docs.py` por patrones de nombre (plantillas, administrativos).
- Priorización cuando hay redundancia legible/escaneado.
- Sanity check de presupuesto que emite warning cuando el rate implícito es sub-costo.
- Campo `vigencia` estructurado (dataclass Pydantic) en el schema.
- Campo `convenio_marco` (str libre) en el schema.
- Campo booleano `transferencia_codigo_fuente` en el schema.
- Rol de documento como frontmatter YAML en los `.md` normalizados.
- Nuevo archivo `catalogo/normativa-chilena.md` con glosario de leyes citadas.
- Update a `catalogo/ajustes-por-cliente.md` con entrada de Convenio Marco 2239-19-LR23.
- Tests para todos los nuevos comportamientos, coverage ≥ 80% en `scripts/lib/`.

### Out-of-scope

- Refactor a moneda genérica con tabla de FX (YAGNI hasta que aparezca otra moneda).
- Instalación de tesseract u otras dependencias system-level para OCR.
- Detección automática de convenio marco (el subagent lo pone si lo detecta).
- Multi-partner con parámetros propios por partner (siguen los defaults).
- Descuento por tramo UTM de Convenio Marco chileno (queda anotado en catálogo).
- OCR de imágenes embebidas en docx (no observado en las 4 licitaciones actuales).

---

## 3. Arquitectura

Cambios distribuidos por capa:

**Schema (`scripts/lib/schema.py`):**
- Bump `MAX_SUPPORTED_SCHEMA_VERSION = 4`.
- `moneda_original` acepta CLP.
- Nueva dataclass `Vigencia` con `meses_desarrollo`, `meses_garantia`, `fecha_limite`.
- `AgentOutput` gana `vigencia`, `convenio_marco`, `transferencia_codigo_fuente`.

**Pricing (`scripts/lib/pricing.py`):**
- `convertir_a_moneda_original` maneja CLP usando `fx.usd_clp` (ya disponible en cache).
- `ViabilidadReserva` gana `rate_implicito_usd` y `sanity_warning`.
- `calcular_viabilidad_reserva` emite `sanity_warning` cuando el rate implícito queda debajo de `costo_klg_usd`.

**Ingesta (`scripts/lib/parsers.py`, `scripts/parse_docs.py`, nuevo `scripts/lib/ocr.py`, nuevo `scripts/lib/ingesta.py`):**
- `parsers.py::_parse_pdf` retorna tupla `("scanned", None)` en vez de lanzar `EmptyDocumentError` cuando el PDF no tiene texto.
- Nuevo `ocr.py::render_scanned_pdf(pdf_path, out_dir, resolution=180)` que renderiza cada página como PNG.
- Nuevo `ingesta.py` con:
  - `clasificar_rol(nombre)` — devuelve `sustancial | plantilla | administrativo`.
  - `detectar_redundantes(paths)` — devuelve pares (legible, escaneado) con stem similar.
- `parse_docs.py` orquesta la clasificación, priorización y render.

**Subagent (`.claude/agents/estimador-klg.md`):**
- Instrucciones para leer imágenes de docs escaneados con `Read`.
- Instrucciones para detectar `vigencia`, `convenio_marco`, `transferencia_codigo_fuente`.
- Instrucciones para priorizar lectura por `rol` (`sustancial > aclaraciones > administrativo`).

**Prepare context (`scripts/prepare_context.py`):**
- Lee frontmatter YAML de los `.md` normalizados y arma una tabla de "rol de documento" en el brief.
- Carga condicional de `catalogo/normativa-chilena.md` cuando moneda ∈ {CLP, UF}.

**Sanity check:**
- Vive dentro de `calcular_viabilidad_reserva` (no un módulo aparte); se activa cuando `precio_total_pliego` está seteado.

**Templates (`templates/output-interno.md.j2`):**
- Sección nueva "Vigencia" cuando `output.vigencia` está seteada.
- Sección nueva "Transferencia código fuente / IP" cuando `output.transferencia_codigo_fuente` es true.
- Bloque de warning destacado arriba cuando `viabilidad_reserva.sanity_warning` está seteado.
- Fila nueva en la tabla de montos: `Monto en CLP (a TC oficial <usd_clp>)` cuando moneda es CLP.

**Catálogo:**
- Nuevo `catalogo/normativa-chilena.md`.
- Update a `catalogo/ajustes-por-cliente.md`.

---

## 4. Flujo de datos actualizado

Para una licitación con PDFs mixtos (legible + escaneado + plantillas), el flujo es:

**Paso 1 — Ingreso.** El usuario copia todos los docs a `inbox/<cliente>/<slug>/`.

**Paso 2 — `/estimar inbox/<cliente>/<slug>`.**

**2a — `parse_docs.py` (extendido)**:

- Clasifica cada archivo por `rol` (heurística de regex sobre el nombre).
- Detecta pares (legible, escaneado) con stem similar → excluye el escaneado.
- Para cada archivo sustancial:
  - Si es texto (docx, md, txt, pdf con texto) → normaliza a `.md` con frontmatter YAML `rol: sustancial, tipo: <formato>, origen: <nombre-original>`.
  - Si es PDF escaneado → renderiza páginas a `docs-normalizados/<stem>_pages/pag_XX.png` y escribe `<stem>.md` con frontmatter `tipo: pdf-escaneado, paginas: N` y una nota que indica leer las imágenes.
- Copia todo (incluso plantillas y administrativos) a `docs-originales/`.
- Imprime resumen: qué se incluyó, qué se excluyó y por qué.
- Flags CLI: `--incluir-todo` (procesa plantillas/administrativos también), `--sin-priorizacion` (procesa escaneados redundantes también).

**2b — `fetch_fx.py`**: sin cambios.

**2c — `prepare_context.py` (extendido)**:

- Lee frontmatter YAML de cada `.md` normalizado.
- Arma en `contexto.md` una tabla "Rol de documentos":

  ```
  | Archivo | Rol | Tipo |
  |---------|-----|------|
  | EETT-...md | sustancial | pdf-texto |
  | intencion_sellos.md | sustancial | pdf-escaneado |
  ```

- Si detecta moneda ∈ {CLP, UF} en el TDR, carga `catalogo/normativa-chilena.md` al contexto.
- Sigue cargando `ajustes-por-cliente.md` como siempre.

**2d — Subagent `estimador-klg` (extendido)**:

- Lee `contexto.md` + docs sustanciales primero, aclaraciones al final.
- Para docs con `tipo: pdf-escaneado`, lee las imágenes en `<stem>_pages/pag_XX.png` una por una con `Read`.
- Detecta y setea (además de lo v3):
  - `vigencia` — según lo que el pliego indique (meses, fase, fecha límite).
  - `convenio_marco` — código si aparece explícitamente.
  - `transferencia_codigo_fuente` — true si el RFP lo exige.
- Escribe `agent-output.json` con `schema_version: 4`.

**2e — `render_outputs.py`**:

- `calcular_viabilidad_reserva` computa `rate_implicito_usd` y setea `sanity_warning` si aplica.
- Template interno muestra las nuevas secciones (vigencia, transferencia, sanity warning).
- Si moneda es CLP, muestra fila `Monto en CLP (a TC oficial)`.

**Paso 3, 4 — Revisión/corrección y aprender**: sin cambios.

---

## 5. Manejo de errores

Nuevos:

- **PDF escaneado + Pillow falla al renderizar página**: aborta con mensaje explícito. Antes cualquier fallo de Pillow abortaría el pipeline; ahora tenemos manejo específico.
- **Sanity check dispara**: no aborta, solo agrega el warning en el output interno. El subagent sigue estimando módulos.
- **CLP sin usd_clp en cache**: aborta con `ValueError("FX USD/CLP no disponible para conversion")`. Debería no pasar en la práctica porque el cache siempre trae `usd_clp` desde Ronda 2, pero es defensa.
- **Frontmatter YAML corrupto**: si un `.md` de `docs-normalizados/` tiene YAML malformado, `prepare_context.py` sigue procesando (asume `rol: desconocido`) y emite warning.

Regla general (sin cambios): ningún error se convierte en output parcial. O sale bien o no sale.

---

## 6. Testing

**Coverage target sigue en ≥80% de `scripts/lib/`.**

Nuevos tests:

**`test_schema.py`:**
- CLP válido en `moneda_original`.
- `Vigencia` con solo `meses_desarrollo` / solo `fecha_limite` / los tres.
- `transferencia_codigo_fuente` default = False.
- `schema_version=4` válido; `schema_version=5` falla.
- `convenio_marco` es str libre opcional.

**`test_pricing.py`:**
- `convertir_a_moneda_original(usd=100, "CLP", fx=<con usd_clp=950>) == 95000`.
- Falla si `fx.usd_clp is None` para CLP.
- `sanity_warning` se emite cuando rate implícito < costo_klg.
- `sanity_warning is None` cuando rate implícito ≥ costo_klg.

**`test_parsers.py`:**
- PDF sin texto retorna `("scanned", None)` (no lanza `EmptyDocumentError`).
- PDF con texto sigue devolviendo string como antes.

**`test_ocr.py` (nuevo):**
- `render_scanned_pdf` sobre un fixture escaneado devuelve N PNGs de tamaño esperado.
- Cleanup de directorio de output si falla.

**`test_ingesta.py` (nuevo):**
- `clasificar_rol("ANEXO_1_...")` → `plantilla`.
- `clasificar_rol("Decreto_A-511...")` → `administrativo`.
- `clasificar_rol("EETT-...")` → `sustancial`.
- `detectar_redundantes(...)` sobre 2 archivos con stem similar (uno legible, otro escaneado) devuelve el par.
- No detecta redundancia entre 2 legibles.

**`test_parse_docs_script.py`:**
- Escenario Torres del Paine: inbox con EETT.pdf (texto) + ESPECIFICACIONES.pdf (escaneado) + ANEXO_1.docx + Decreto.pdf → resultado: solo EETT en `docs-normalizados/`, resumen lista los 3 excluidos.
- Flag `--incluir-todo` procesa plantillas.

**`test_render_outputs.py`:**
- Template incluye sección "Vigencia" cuando `output.vigencia` presente.
- Template incluye sección "Transferencia código" cuando el flag es true.
- Template muestra `sanity_warning` como bloque destacado cuando aplica.
- Template muestra fila `Monto en CLP` cuando moneda es CLP.

**Fixtures adicionales:**
- `tests/fixtures/sample_scanned.pdf` — generar con ReportLab un PDF con solo imágenes (sin texto). Ya tenemos `reportlab` como dev dep.

---

## 7. Migration + backwards compat

- Schema v3 (agent-output.json de gobierno-bsas actual) sigue parseando: los 5 campos nuevos (`vigencia`, `convenio_marco`, `transferencia_codigo_fuente`, `sanity_warning` en `ViabilidadReserva`, `rate_implicito_usd`) tienen defaults sensatos.
- Cache FX no cambia (`usd_clp` ya está desde Ronda 2).
- `catalogo/config.yaml` no requiere cambios (defaults en Pydantic).
- Estimaciones existentes (`gobierno-bsas`) se re-renderizan sin cambio de contenido.
- Nuevo módulo `scripts/lib/ocr.py`: usa Pillow (transitiva de reportlab, ya instalado).

---

## 8. Riesgos y mitigaciones

| Riesgo | Impacto | Mitigación |
|--------|---------|-----------|
| Fuzzy match de redundancia falsos positivos (dos docs legítimamente distintos con stems similares) | Se omite doc con contenido único | Threshold conservador (0.7+); flag `--sin-priorizacion` para override; log claro |
| Sub-agente con vision consume muchos tokens en licitación con muchos PDFs escaneados | Costo alto por estimación | Heurística de filtrado ya reduce esto; documentar el trade-off en README |
| Regex de clasificación de rol produce falsos positivos | Docs sustanciales se excluyen | Patrones conservadores; flag `--incluir-todo`; resumen del script muestra siempre qué se excluyó |
| Vigencia expresada de formas raras (semanas, semestres) | Subagent no la captura bien | Documentar en el prompt: si hay ambigüedad, dejar en supuestos |
| Muchas licitaciones futuras en CLP con TC oficial que varía diario | Cache stale muestra números viejos | Ya cubierto por Ronda 2 (`stale_days` warning) |
| Subagent lee mal una imagen de PDF escaneado (contenido crítico) | Estimación errónea | Advertir en el interno cuando ≥50% del contenido viene de docs escaneados |

---

## 9. Definición de "listo"

- Los 10 gaps identificados están cerrados.
- `pytest --cov=scripts/lib --cov-fail-under=80` pasa.
- Las 4 licitaciones actuales en `inbox/` se pueden procesar sin errores manuales (Aduanas requerirá vision-read por el subagent).
- Schema v3 sigue parseando (backwards compat).
- Openspec change document creado en `openspec/changes/ronda-4-multi-moneda-ocr-filtrado/proposal.md`.
- Al menos una estimación end-to-end verificada con una licitación real (probablemente Torres del Paine o SLEP Chiloé para probar CLP + filtrado; Aduanas para probar OCR).
