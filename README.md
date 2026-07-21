# cotizaciones-klg

Agente de estimacion de licitaciones de software para **KLG S.A.**

Toma una licitacion (uno o varios documentos: PDF, DOCX, MD, TXT, XLSX), estima esfuerzo desglosado por modulo/tarea/perfil, aplica pricing y conversion de moneda, y produce dos entregables:

- **Externo:** desglose de horas hombre para pasar al partner.
- **Interno KLG:** total en USD, horas ahorrables por IA, sugerencias de margen al partner, viabilidad.

## Instalacion

Requiere Python 3.11+.

```bash
python -m venv .venv
.venv\Scripts\activate    # Windows PowerShell
# source .venv/bin/activate  # Linux/Mac
pip install -e ".[dev]"
```

Generar los fixtures de tests (unica vez):

```bash
python tests/fixtures/build_fixtures.py
```

Correr los tests:

```bash
pytest
```

## Uso

### 1. Preparar la licitacion

Copia los documentos a `inbox/<cliente>/<slug>/`. Ejemplo:

```
inbox/
└── acme/
    └── portal-clientes/
        ├── licitacion.pdf
        ├── anexo-tecnico.docx
        └── requerimientos.xlsx
```

### 2. Ejecutar `/estimar`

En Claude Code:

```
/estimar inbox/acme/portal-clientes
```

Se crea `estimaciones/acme/YYYY-MM-DD-portal-clientes/` con:

- `docs-originales/` — copia inmutable.
- `docs-normalizados/` — markdown extraido.
- `contexto.md` — brief que consumio el subagent.
- `agent-output.json` — output estructurado del subagent.
- `estimacion-externa.md` — para el partner.
- `estimacion-interna.md` — para KLG.
- `correcciones.md` — vacio, para tus ajustes.
- `decisiones.md` — vacio, para el rationale.

### 3. Revisar y corregir

Abri ambos MDs. Si algo esta mal:

1. Anota el ajuste en `correcciones.md` (ej: "Modulo Auth subestimado, deberian ser 60-90h no 40-60h").
2. Documenta el porque en `decisiones.md`.
3. Ejecuta `/recotizar estimaciones/acme/YYYY-MM-DD-portal-clientes`.

Se regeneran los dos MDs y se preserva la version anterior como `agent-output.v<N>.json`.

### 4. Capitalizar el aprendizaje

Cuando la estimacion esta firme:

```
/aprender estimaciones/acme/YYYY-MM-DD-portal-clientes
```

Te propone diffs al catalogo (modulos tipicos, ajustes por cliente, aprendizajes). Aceptas los que correspondan; el resto se descarta.

## Estructura del proyecto

```
.
├── inbox/                  # (git-ignored) docs a estimar
├── estimaciones/           # historial versionado
├── catalogo/               # config + catalogo KLG
├── templates/              # Jinja2 templates
├── scripts/                # pipeline Python
│   ├── parse_docs.py
│   ├── fetch_fx.py
│   ├── prepare_context.py
│   ├── render_outputs.py
│   └── lib/                # logica de negocio
├── .claude/
│   ├── agents/estimador-klg.md
│   └── commands/{estimar,recotizar,aprender}.md
├── openspec/               # capabilities versionadas
├── tests/                  # pytest
└── docs/superpowers/       # specs y plans del proyecto
```

## Parametros de negocio

Editables en `catalogo/config.yaml`:

- `rate_klg_usd`: precio hora que cobra KLG al partner (default 20).
- `costo_klg_usd`: costo interno hora (default 13).
- `margen_partner_sugerido`: lista de margenes que se muestran como sugerencia al partner (default `[0.15, 0.20, 0.25]`).
- `viabilidad_margen_min`: umbral de margen minimo para considerar la licitacion viable (default 0.25 = 25 %).
- `endpoints`: URLs de las APIs de FX.
- `fx_cache_max_days`: cuanto tolera antiguedad de cache FX si la API cae.

## Convenciones

- Commits: `type: descripcion en espanol`. Tipos: `feat`, `fix`, `refactor`, `docs`, `test`, `chore`, `perf`, `ci`.
- Tests: pytest en `tests/`. Coverage minimo 80 % en `scripts/lib/`.

## Limitaciones

- **Sin OCR**: PDFs escaneados abortan. Convertí a texto antes (Adobe, Word "guardar como") o usa el original digital.
- **Sin UI web**: la interfaz es el chat de Claude Code.
- **Rate unico**: no hay tarifas diferenciadas por perfil (el desglose por perfil es informativo).

Ver el diseno completo en `docs/superpowers/specs/2026-07-20-agente-estimacion-licitaciones-design.md` y el plan de implementacion en `docs/superpowers/plans/2026-07-20-agente-estimacion-licitaciones.md`.
