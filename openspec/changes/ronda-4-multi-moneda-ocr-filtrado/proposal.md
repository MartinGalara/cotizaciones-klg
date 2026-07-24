# Change: ronda-4-multi-moneda-ocr-filtrado

## Why

Con 4 licitaciones nuevas en el inbox (SLEP Chiloe, Subsec. Energia Chile, Aduanas Chile, Municipalidad Torres del Paine) se identificaron 10 gaps que impedian o degradaban el pipeline:

- **Bloqueantes:** moneda CLP no soportada (bloquea SLEP y Torres del Paine); PDFs escaneados abortan el pipeline (bloquea Aduanas y parcialmente Torres del Paine).
- **Alto valor:** filtrar plantillas y decretos administrativos automaticamente; priorizar contenido legible sobre escaneados redundantes; sanity check de presupuesto irrisorio.
- **Defensivas:** vigencia estructurada, convenio marco, glosario de normativa chilena, rol de documento, transferencia de codigo fuente.

## What Changes

### Schema v4 (backwards compat con v3)

- `moneda_original` acepta `CLP`.
- Nueva dataclass `Vigencia` con `meses_desarrollo`, `meses_garantia`, `fecha_limite`.
- `AgentOutput` gana `vigencia`, `convenio_marco`, `transferencia_codigo_fuente`.
- Bump `MAX_SUPPORTED_SCHEMA_VERSION = 4`.

### Pricing

- `convertir_a_moneda_original` maneja CLP con `fx.usd_clp`.
- `ViabilidadReserva` gana `rate_implicito_usd` y `sanity_warning`.
- `calcular_viabilidad_reserva` computa el rate implicito (klg_neto_usd / horas_bajo) y emite warning si queda debajo del costo interno.

### Ingesta (OCR por vision + filtrado)

- Nueva libreria `scripts/lib/ocr.py` con `render_scanned_pdf(pdf, out_dir, resolution=180)`.
- Nueva libreria `scripts/lib/ingesta.py` con `clasificar_rol(nombre)` y `detectar_redundantes(paths, threshold=0.4)`.
- `parsers.py::_parse_pdf` retorna `SCANNED_PDF_MARKER` en vez de lanzar `EmptyDocumentError` para PDFs sin texto.
- `parse_docs.py` integra clasificacion (plantilla/administrativo/sustancial), priorizacion (legible sobre escaneado redundante), y render de escaneados a PNGs.
- `parse_docs.py` escribe frontmatter YAML en cada `.md` normalizado (`rol`, `tipo`, `origen`, opcional `paginas`).
- Flags CLI nuevos: `--incluir-todo`, `--sin-priorizacion`.

### Prepare context

- Lee frontmatter YAML de cada `.md` normalizado y arma tabla "Rol de documentos" en el brief.
- Detecta heuristicamente si la licitacion es chilena (por menciones a UF, CLP, unidades de fomento, pesos chilenos) y carga `catalogo/normativa-chilena.md` al contexto.

### Templates

- `output-interno.md.j2` con:
  - Bloque destacado de sanity warning al principio si aplica.
  - Fila `Monto en CLP (a TC oficial <usd_clp>)` cuando moneda es CLP.
  - Seccion "Vigencia" cuando `output.vigencia` esta seteada.
  - Seccion "Transferencia de codigo fuente / IP" cuando el flag es true.

### Subagent

- Prompt actualizado con schema v4 (nuevos campos).
- Instrucciones para leer imagenes de PDFs escaneados con `Read`.
- Instrucciones para detectar vigencia, convenio marco, transferencia de codigo fuente.
- Instrucciones para priorizar lectura por rol.

### Catalogo

- Nuevo `catalogo/normativa-chilena.md` con glosario de leyes chilenas + contexto de facturacion + Mercado Publico.
- Update a `catalogo/ajustes-por-cliente.md` con entradas de Convenio Marco 2239-19-LR23, municipalidades chilenas y SLEPs.

## Migration

- Backwards compat total: `agent-output.json` v3 (gobierno-bsas) sigue parseando con defaults sensatos en los campos nuevos.
- `catalogo/config.yaml` no requiere cambios (los defaults nuevos son en Pydantic).
- Estimaciones existentes se re-renderizan sin problema; para aprovechar nuevos campos, agregar a mano en el JSON o re-invocar al subagent con `/recotizar`.

## Fuera de scope

- Refactor a moneda generica con tabla FX (YAGNI hasta que aparezca otra moneda).
- Instalacion de tesseract u otra dep system-level.
- Deteccion automatica de convenio marco (el subagent lo pone si aparece explicitamente).
- Multi-partner con parametros propios (siguen los defaults globales).
- Descuento por tramo UTM aplicado automaticamente al precio (queda anotado en catalogo para tratamiento manual).

## Impact

- Capabilities afectadas: `parsear-documentos` (OCR marker), `calcular-precio` (CLP + sanity), `estimar-modulos` (schema v4 + prompt v4), `renderizar-entregables` (secciones nuevas en interno), nueva capability implicita `filtrar-ingesta`.
- Tests: +7 schema, +5 pricing, +4 ocr, +8 ingesta, +3 parsers, +3 parse_docs_script, +2 prepare_context, +4 render_outputs. Suite completa pasa con coverage ≥ 80%.
