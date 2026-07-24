# Ronda 4 — Multi-moneda, OCR por visión, filtrado de ingesta, sanity checks — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Extender el pipeline para soportar (a) moneda CLP, (b) PDFs escaneados vía renderizado + visión del subagent, (c) filtrado automático de docs no-scope y priorización de legibles sobre escaneados redundantes, (d) sanity check de presupuesto irrisorio, y (e) 5 mejoras defensivas (vigencia estructurada, convenio marco, glosario normativa chilena, rol de documento, transferencia código/IP).

**Architecture:** Schema v4 con campos opcionales (backwards compat con v3). Nueva librería `ocr.py` que renderiza PDFs escaneados como PNGs para el subagent con visión. Nueva librería `ingesta.py` con clasificación heurística por regex y detección de redundancia por fuzzy match. Sanity check dentro de `calcular_viabilidad_reserva`. Catálogo enriquecido con normativa chilena y convenio marco.

**Tech Stack:** Python 3.11+, Pydantic v2, pdfplumber (ya en uso), Pillow (transitiva de reportlab, ya instalado para renderizar), reportlab (dev dep, ya instalado — para el fixture escaneado), Jinja2 con StrictUndefined, PyYAML, pytest.

## Global Constraints

- Python 3.11+ (declarado en `.python-version` y `pyproject.toml`).
- UTF-8, LF line-endings en todo archivo que se escriba.
- Commit messages en Spanish: `type: descripción`. Never `Co-Authored-By`. No `--no-verify`.
- Coverage target: ≥ 80% en `scripts/lib/`, verificado con `pytest --cov=scripts/lib --cov-fail-under=80`.
- `MAX_SUPPORTED_SCHEMA_VERSION = 4` en `schema.py`.
- Backwards compat: `agent-output.json` schema v3 (gobierno-bsas) sigue parseando; nuevos campos opcionales con defaults.
- Frontera dura sigue vigente: el LLM produce solo horas por tarea; totales/USD/conversiones en `scripts/lib/pricing.py`.
- Scripts abortan con `sys.exit(1)` en error; nunca output parcial.
- Python interpreter: `.venv/Scripts/python.exe`.
- El sanity check no aborta el pipeline, solo emite warning en el output interno.

---

### Task 1: Schema v4 — CLP + Vigencia + convenio_marco + transferencia_codigo_fuente

**Files:**
- Modify: `scripts/lib/schema.py`
- Modify: `tests/test_schema.py`

**Interfaces:**
- Consumes: nada nuevo.
- Produces:
  - `MAX_SUPPORTED_SCHEMA_VERSION = 4` (module-level constant).
  - `Vigencia` (Pydantic BaseModel) con: `meses_desarrollo: float | None`, `meses_garantia: float | None`, `fecha_limite: str | None`.
  - `AgentOutput.moneda_original` acepta `"USD" | "ARS" | "UF" | "CLP"`.
  - `AgentOutput.vigencia: Vigencia | None = None`.
  - `AgentOutput.convenio_marco: str | None = None`.
  - `AgentOutput.transferencia_codigo_fuente: bool = False`.

- [ ] **Step 1: Escribir tests fallando en `tests/test_schema.py`**

Agregar al final del archivo:

```python
def test_parse_agent_output_moneda_clp_es_valida():
    raw = _minimal_raw(schema_version=4, moneda_original="CLP")
    out = parse_agent_output(raw)
    assert out.moneda_original == "CLP"


def test_parse_agent_output_v4_con_vigencia_completa():
    raw = _minimal_raw(schema_version=4)
    raw["vigencia"] = {"meses_desarrollo": 10, "meses_garantia": 5, "fecha_limite": "2026-12-31"}
    out = parse_agent_output(raw)
    assert out.vigencia.meses_desarrollo == 10
    assert out.vigencia.meses_garantia == 5
    assert out.vigencia.fecha_limite == "2026-12-31"


def test_parse_agent_output_v4_con_vigencia_solo_fecha():
    raw = _minimal_raw(schema_version=4)
    raw["vigencia"] = {"fecha_limite": "2026-12-31"}
    out = parse_agent_output(raw)
    assert out.vigencia.meses_desarrollo is None
    assert out.vigencia.meses_garantia is None
    assert out.vigencia.fecha_limite == "2026-12-31"


def test_parse_agent_output_v4_convenio_marco_y_transferencia():
    raw = _minimal_raw(
        schema_version=4,
        convenio_marco="2239-19-LR23",
        transferencia_codigo_fuente=True,
    )
    out = parse_agent_output(raw)
    assert out.convenio_marco == "2239-19-LR23"
    assert out.transferencia_codigo_fuente is True


def test_parse_agent_output_v4_defaults_backwards_compat():
    """v3 sin campos nuevos parsea con defaults."""
    raw = _minimal_raw(schema_version=3)
    out = parse_agent_output(raw)
    assert out.vigencia is None
    assert out.convenio_marco is None
    assert out.transferencia_codigo_fuente is False


def test_parse_agent_output_vigencia_meses_negativo_falla():
    raw = _minimal_raw(schema_version=4)
    raw["vigencia"] = {"meses_desarrollo": -1}
    with pytest.raises(ValidationError):
        parse_agent_output(raw)


def test_parse_agent_output_v5_sigue_fallando():
    raw = _minimal_raw(schema_version=5)
    with pytest.raises(ValidationError):
        parse_agent_output(raw)
```

Y en el helper del archivo `_config_yaml_completo`, actualizar `schema_version: 3` → `schema_version: 4` para que el test existente `test_load_config_reads_yaml` siga pasando con el bump. Ubicar la línea:

```python
        "schema_version: 3\n"
```

Y reemplazar por:

```python
        "schema_version: 4\n"
```

Además, `test_load_config_schema_version_mayor_al_soportado_falla` que hoy usa `schema_version=4`, cambiar a `schema_version=5`:

```python
    cfg_file.write_text(_config_yaml_completo().replace("schema_version: 4", "schema_version: 5"), encoding="utf-8")
```

- [ ] **Step 2: Correr los tests para confirmar que fallan**

```bash
.venv/Scripts/python.exe -m pytest tests/test_schema.py -v
```

Expected: FAIL — algunos con `AttributeError` (Vigencia no existe), otros con `ValidationError` (CLP no está en enum).

- [ ] **Step 3: Actualizar `scripts/lib/schema.py`**

Reemplazar la constante `MAX_SUPPORTED_SCHEMA_VERSION`:

```python
MAX_SUPPORTED_SCHEMA_VERSION = 4
```

Agregar la clase `Vigencia` antes de `AgentOutput`:

```python
class Vigencia(BaseModel):
    meses_desarrollo: float | None = Field(default=None, gt=0)
    meses_garantia: float | None = Field(default=None, ge=0)
    fecha_limite: str | None = None  # ISO YYYY-MM-DD
```

Modificar `AgentOutput`:

```python
class AgentOutput(BaseModel):
    schema_version: int = Field(ge=1, le=MAX_SUPPORTED_SCHEMA_VERSION)
    cliente: str = Field(min_length=1)
    moneda_original: Literal["USD", "ARS", "UF", "CLP"]
    modelo_comercial: ModeloComercial = "proyecto"
    bolsa_total_horas: float | None = Field(default=None, gt=0)
    precio_total_pliego: float | None = Field(default=None, gt=0)
    vigencia: Vigencia | None = None
    convenio_marco: str | None = None
    transferencia_codigo_fuente: bool = False
    resumen_ejecutivo: str = Field(min_length=1)
    modulos: list[Modulo] = Field(min_length=1)
    supuestos: list[str] = []
    riesgos: list[str] = []
    supuestos_internos: list[str] = []
    riesgos_internos: list[str] = []
    viabilidad: Viabilidad
```

- [ ] **Step 4: Correr los tests para confirmar que pasan**

```bash
.venv/Scripts/python.exe -m pytest tests/test_schema.py -v
```

Expected: PASS (todos los tests, viejos + los 7 nuevos).

- [ ] **Step 5: Commit**

```bash
git add scripts/lib/schema.py tests/test_schema.py
git commit -m "feat: schema v4 con CLP, Vigencia, convenio_marco y transferencia_codigo_fuente"
```

---

### Task 2: Pricing CLP + sanity check en ViabilidadReserva

**Files:**
- Modify: `scripts/lib/pricing.py`
- Modify: `tests/test_pricing.py`
- Modify: `scripts/render_outputs.py` (pasar `horas_bajo` al llamado)

**Interfaces:**
- Consumes: `FxSnapshot`, `Config` de Task 1.
- Produces:
  - `convertir_a_moneda_original(usd, "CLP", fx)` retorna `usd * fx.usd_clp`.
  - `ViabilidadReserva.rate_implicito_usd: float`.
  - `ViabilidadReserva.sanity_warning: str | None`.
  - `calcular_viabilidad_reserva(...)` acepta `horas_bajo: float | None = None`, calcula `rate_implicito` y setea `sanity_warning`.

- [ ] **Step 1: Escribir tests fallando en `tests/test_pricing.py`**

Agregar al final:

```python
def test_convertir_a_clp_multiplica_por_usd_clp():
    fx = FxSnapshot(
        ars_blue=None, ars_oficial=None, ars_mep=None,
        uf_clp=None, usd_clp=950.0, fecha="2026-07-24", stale_days=0,
    )
    assert convertir_a_moneda_original(100.0, "CLP", fx) == pytest.approx(95_000.0)


def test_convertir_clp_sin_usd_clp_falla():
    fx = FxSnapshot(
        ars_blue=None, ars_oficial=None, ars_mep=None,
        uf_clp=None, usd_clp=None, fecha="2026-07-24", stale_days=0,
    )
    with pytest.raises(ValueError, match="USD/CLP"):
        convertir_a_moneda_original(100.0, "CLP", fx)


def _fx_ars_completa_r4():
    return FxSnapshot(
        ars_blue=1540.0, ars_oficial=1500.0, ars_mep=1515.0,
        uf_clp=None, usd_clp=None, fecha="2026-07-24", stale_days=0,
    )


def test_reserva_rate_implicito_se_calcula():
    """rate_implicito = klg_neto_usd / horas_bajo"""
    cfg = _cfg().model_copy(update={"impuestos_reserva_pct": 0.20, "partner_reserva_pct": 0.30})
    fx = _fx_ars_completa_r4()
    r = calcular_viabilidad_reserva(
        precio_total=316_800_000, moneda="ARS", fx=fx, tc_ars="blue",
        config=cfg, costo_klg_usd_bajo=60_000, costo_klg_usd_alto=90_000,
        horas_bajo=5000,
    )
    # klg_neto_usd = 158_400_000 / 1540 ≈ 102_857
    # rate_implicito = 102_857 / 5000 ≈ 20.57
    assert r.rate_implicito_usd == pytest.approx(102_857.14 / 5000, rel=1e-3)


def test_reserva_sanity_warning_cuando_rate_implicito_debajo_costo():
    """rate implicito bajo y costo interno 13 → warning."""
    cfg = _cfg().model_copy(update={"impuestos_reserva_pct": 0.20, "partner_reserva_pct": 0.30, "costo_klg_usd": 13.0})
    fx = _fx_ars_completa_r4()
    # Con precio muy chico: precio_total=100_000_000 ARS, klg_neto = 50_000_000, klg_neto_usd = 50_000_000/1540 ≈ 32_467
    # Si horas_bajo=10_000 → rate = 3.25 USD/h < 13 → warning
    r = calcular_viabilidad_reserva(
        precio_total=100_000_000, moneda="ARS", fx=fx, tc_ars="blue",
        config=cfg, costo_klg_usd_bajo=100_000, costo_klg_usd_alto=130_000,
        horas_bajo=10_000,
    )
    assert r.sanity_warning is not None
    assert "por debajo" in r.sanity_warning.lower() or "insuficiente" in r.sanity_warning.lower()


def test_reserva_sanity_warning_es_none_cuando_rate_cubre_costo():
    cfg = _cfg().model_copy(update={"impuestos_reserva_pct": 0.20, "partner_reserva_pct": 0.30, "costo_klg_usd": 13.0})
    fx = _fx_ars_completa_r4()
    r = calcular_viabilidad_reserva(
        precio_total=316_800_000, moneda="ARS", fx=fx, tc_ars="blue",
        config=cfg, costo_klg_usd_bajo=60_000, costo_klg_usd_alto=90_000,
        horas_bajo=5000,
    )
    assert r.sanity_warning is None
```

También los tests existentes que llaman a `calcular_viabilidad_reserva` sin `horas_bajo` deben actualizarse. Modificar los 6 tests de la Ronda 3 (`test_reserva_ars_calcula_klg_neto_correctamente`, `test_reserva_veredicto_viable_cuando_margen_peor_caso_supera_min`, `test_reserva_veredicto_ajustado_cuando_peor_caso_no_alcanza_pero_mejor_si`, `test_reserva_veredicto_no_viable_cuando_ni_mejor_caso_alcanza`, `test_reserva_usd_no_convierte`, `test_reserva_klg_neto_negativo_falla_viabilidad`) para agregar `horas_bajo=5000` (o el número que aplique) al llamado.

- [ ] **Step 2: Correr los tests para confirmar que fallan**

```bash
.venv/Scripts/python.exe -m pytest tests/test_pricing.py -v
```

Expected: FAIL — tests nuevos fallan porque `calcular_viabilidad_reserva` no acepta `horas_bajo`, `ViabilidadReserva` no tiene `rate_implicito_usd` ni `sanity_warning`, y `convertir_a_moneda_original` no maneja CLP.

- [ ] **Step 3: Actualizar `scripts/lib/pricing.py`**

Extender la dataclass `ViabilidadReserva`:

```python
@dataclass
class ViabilidadReserva:
    precio_total_moneda_original: float
    moneda_original: str
    tc_usado: float | None
    reserva_impuestos_pct: float
    reserva_partner_pct: float
    reserva_impuestos_ars_o_moneda: float
    reserva_partner_ars_o_moneda: float
    klg_neto_moneda_original: float
    klg_neto_usd: float
    klg_costo_usd_bajo: float
    klg_costo_usd_alto: float
    margen_klg_bajo: float
    margen_klg_alto: float
    veredicto: str
    rate_implicito_usd: float = 0.0
    sanity_warning: str | None = None
```

Extender `convertir_a_moneda_original` para CLP. Ubicar el bloque `if moneda == "UF":` y agregar antes:

```python
    if moneda == "CLP":
        if fx.usd_clp is None:
            raise ValueError("FX USD/CLP no disponible para conversion")
        return usd * fx.usd_clp
```

Extender `calcular_viabilidad_reserva`:

```python
def calcular_viabilidad_reserva(
    precio_total: float,
    moneda: str,
    fx: FxSnapshot,
    tc_ars: str,
    config: Config,
    costo_klg_usd_bajo: float,
    costo_klg_usd_alto: float,
    horas_bajo: float | None = None,
) -> ViabilidadReserva:
    imp_pct = config.impuestos_reserva_pct
    partner_pct = config.partner_reserva_pct

    reserva_imp = precio_total * imp_pct
    reserva_partner = precio_total * partner_pct
    klg_neto = precio_total - reserva_imp - reserva_partner

    if moneda == "USD":
        klg_neto_usd = klg_neto
        tc_valor: float | None = None
    elif moneda == "ARS":
        tc_valor = _resolver_tc_ars(fx, tc_ars)
        klg_neto_usd = klg_neto / tc_valor
    elif moneda == "CLP":
        if fx.usd_clp is None:
            raise ValueError("FX USD/CLP no disponible para conversion")
        tc_valor = fx.usd_clp
        klg_neto_usd = klg_neto / tc_valor
    elif moneda == "UF":
        if fx.usd_clp is None or fx.uf_clp is None:
            raise ValueError("FX UF/CLP incompleto para conversion")
        tc_valor = fx.uf_clp / fx.usd_clp
        klg_neto_usd = klg_neto * tc_valor
    else:
        raise ValueError(f"Moneda no soportada: {moneda}")

    if klg_neto_usd <= 0:
        margen_bajo = margen_alto = -1.0
    else:
        margen_bajo = (klg_neto_usd - costo_klg_usd_alto) / klg_neto_usd
        margen_alto = (klg_neto_usd - costo_klg_usd_bajo) / klg_neto_usd

    min_margen = config.viabilidad_margen_min
    if margen_bajo >= min_margen:
        veredicto = "viable"
    elif margen_alto >= min_margen:
        veredicto = "ajustado"
    else:
        veredicto = "no-viable"

    # Sanity check: rate implícito vs costo interno
    rate_implicito = 0.0
    sanity_warning: str | None = None
    if horas_bajo and horas_bajo > 0:
        rate_implicito = klg_neto_usd / horas_bajo
        if rate_implicito < config.costo_klg_usd:
            sanity_warning = (
                f"Rate implicito ({rate_implicito:.2f} USD/h) por debajo del costo interno "
                f"({config.costo_klg_usd} USD/h). Cualquier hora entregada genera perdida."
            )

    return ViabilidadReserva(
        precio_total_moneda_original=precio_total,
        moneda_original=moneda,
        tc_usado=tc_valor,
        reserva_impuestos_pct=imp_pct,
        reserva_partner_pct=partner_pct,
        reserva_impuestos_ars_o_moneda=reserva_imp,
        reserva_partner_ars_o_moneda=reserva_partner,
        klg_neto_moneda_original=klg_neto,
        klg_neto_usd=klg_neto_usd,
        klg_costo_usd_bajo=costo_klg_usd_bajo,
        klg_costo_usd_alto=costo_klg_usd_alto,
        margen_klg_bajo=margen_bajo,
        margen_klg_alto=margen_alto,
        veredicto=veredicto,
        rate_implicito_usd=rate_implicito,
        sanity_warning=sanity_warning,
    )
```

- [ ] **Step 4: Actualizar el caller en `scripts/render_outputs.py`**

Ubicar la llamada a `calcular_viabilidad_reserva` y agregar `horas_bajo=totales.horas_bajo`:

```python
        if output.precio_total_pliego is not None:
            totales.viabilidad_reserva = calcular_viabilidad_reserva(
                precio_total=output.precio_total_pliego,
                moneda=output.moneda_original,
                fx=fx,
                tc_ars="blue",
                config=cfg,
                costo_klg_usd_bajo=totales.costo_bajo,
                costo_klg_usd_alto=totales.costo_alto,
                horas_bajo=totales.horas_bajo,
            )
```

- [ ] **Step 5: Correr los tests para confirmar que pasan**

```bash
.venv/Scripts/python.exe -m pytest tests/test_pricing.py -v
```

Expected: PASS.

- [ ] **Step 6: Correr la suite completa (regresión)**

```bash
.venv/Scripts/python.exe -m pytest --cov=scripts/lib --cov-fail-under=80
```

Expected: PASS, coverage ≥ 80%.

- [ ] **Step 7: Commit**

```bash
git add scripts/lib/pricing.py tests/test_pricing.py scripts/render_outputs.py
git commit -m "feat: pricing con CLP y sanity check de rate implicito"
```

---

### Task 3: OCR library — render de PDFs escaneados a PNGs

**Files:**
- Create: `scripts/lib/ocr.py`
- Create: `tests/test_ocr.py`
- Modify: `tests/fixtures/build_fixtures.py` (nuevo fixture `sample_scanned.pdf`)

**Interfaces:**
- Consumes: `pdfplumber` (ya en uso), Pillow (transitiva de reportlab).
- Produces:
  - `render_scanned_pdf(pdf_path: Path, out_dir: Path, resolution: int = 180) -> list[Path]` — renderiza cada página como PNG y devuelve lista de paths.

- [ ] **Step 1: Extender `tests/fixtures/build_fixtures.py`**

Agregar función al final:

```python
def build_scanned_pdf():
    """PDF escaneado sintético: solo formas geometricas, sin texto extraible."""
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.colors import gray
    path = HERE / "sample_scanned.pdf"
    c = canvas.Canvas(str(path), pagesize=A4)
    for i in range(3):
        c.setFillColor(gray)
        c.rect(50 + i*20, 400, 300, 100, fill=1)
        c.circle(300, 600, 50, fill=1)
        c.showPage()
    c.save()
```

Y en el `if __name__ == "__main__":` bloque, agregar:

```python
    build_scanned_pdf()
```

Correr:

```bash
.venv/Scripts/python.exe tests/fixtures/build_fixtures.py
```

Expected: se crea `tests/fixtures/sample_scanned.pdf`.

- [ ] **Step 2: Escribir tests fallando en `tests/test_ocr.py`**

Crear archivo nuevo:

```python
from pathlib import Path
import pytest

from scripts.lib.ocr import render_scanned_pdf


FIX = Path(__file__).parent / "fixtures"


def test_render_scanned_pdf_devuelve_lista_de_pngs(tmp_path):
    paths = render_scanned_pdf(FIX / "sample_scanned.pdf", tmp_path, resolution=100)
    assert len(paths) == 3
    for p in paths:
        assert p.exists()
        assert p.suffix == ".png"
        assert p.stat().st_size > 0


def test_render_scanned_pdf_nombres_ordenados(tmp_path):
    paths = render_scanned_pdf(FIX / "sample_scanned.pdf", tmp_path, resolution=100)
    nombres = [p.name for p in paths]
    assert nombres == ["pag_01.png", "pag_02.png", "pag_03.png"]


def test_render_scanned_pdf_crea_dir_si_no_existe(tmp_path):
    out = tmp_path / "nuevo"
    assert not out.exists()
    paths = render_scanned_pdf(FIX / "sample_scanned.pdf", out, resolution=100)
    assert out.exists()
    assert len(paths) == 3


def test_render_scanned_pdf_pdf_inexistente_falla(tmp_path):
    with pytest.raises(FileNotFoundError):
        render_scanned_pdf(tmp_path / "noexiste.pdf", tmp_path, resolution=100)
```

- [ ] **Step 3: Correr los tests para confirmar que fallan**

```bash
.venv/Scripts/python.exe -m pytest tests/test_ocr.py -v
```

Expected: FAIL con `ModuleNotFoundError`.

- [ ] **Step 4: Implementar `scripts/lib/ocr.py`**

```python
"""Render de PDFs escaneados a imagenes PNG por pagina, para consumo del subagent con vision."""
from __future__ import annotations

from pathlib import Path

import pdfplumber


def render_scanned_pdf(pdf_path: Path, out_dir: Path, resolution: int = 180) -> list[Path]:
    """Renderiza cada pagina de un PDF como PNG.

    Args:
        pdf_path: PDF a renderizar.
        out_dir: directorio de salida (se crea si no existe).
        resolution: DPI del render (180 default es balance calidad/peso).

    Returns:
        Lista de paths de las PNGs generadas, ordenadas por numero de pagina.
    """
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF no existe: {pdf_path}")
    out_dir.mkdir(parents=True, exist_ok=True)
    paths: list[Path] = []
    with pdfplumber.open(str(pdf_path)) as pdf:
        for i, page in enumerate(pdf.pages, start=1):
            img = page.to_image(resolution=resolution)
            out = out_dir / f"pag_{i:02d}.png"
            img.save(str(out))
            paths.append(out)
    return paths
```

- [ ] **Step 5: Correr los tests para confirmar que pasan**

```bash
.venv/Scripts/python.exe -m pytest tests/test_ocr.py -v
```

Expected: PASS (4 tests).

- [ ] **Step 6: Commit**

```bash
git add scripts/lib/ocr.py tests/test_ocr.py tests/fixtures/build_fixtures.py tests/fixtures/sample_scanned.pdf
git commit -m "feat: libreria ocr para render de PDFs escaneados a PNG por pagina"
```

---

### Task 4: Parsers — PDF sin texto retorna marker en vez de abortar

**Files:**
- Modify: `scripts/lib/parsers.py`
- Modify: `tests/test_parsers.py`

**Interfaces:**
- Consumes: nada nuevo.
- Produces:
  - Constante `SCANNED_PDF_MARKER: str = "__SCANNED_PDF__"`.
  - `parse_document` retorna el marker cuando el PDF no tiene texto extraíble (en vez de `EmptyDocumentError`).

- [ ] **Step 1: Escribir tests fallando en `tests/test_parsers.py`**

Ubicar el test existente `test_parse_pdf_vacio_falla` y **reemplazarlo** por:

```python
def test_parse_pdf_vacio_retorna_marker():
    """PDFs sin texto extraible ya no lanzan EmptyDocumentError, retornan marker."""
    from scripts.lib.parsers import SCANNED_PDF_MARKER
    out = parse_document(FIX / "empty.pdf")
    assert out == SCANNED_PDF_MARKER


def test_parse_scanned_pdf_tambien_retorna_marker():
    from scripts.lib.parsers import SCANNED_PDF_MARKER
    out = parse_document(FIX / "sample_scanned.pdf")
    assert out == SCANNED_PDF_MARKER


def test_parse_pdf_con_texto_sigue_devolviendo_string():
    """El PDF con texto real debe seguir dando texto normalizado."""
    out = parse_document(FIX / "sample.pdf")
    assert "Licitacion de prueba" in out or "Login SSO" in out
```

- [ ] **Step 2: Correr los tests para confirmar que fallan**

```bash
.venv/Scripts/python.exe -m pytest tests/test_parsers.py -v
```

Expected: FAIL — `SCANNED_PDF_MARKER` no existe, `parse_document` sigue lanzando `EmptyDocumentError`.

- [ ] **Step 3: Actualizar `scripts/lib/parsers.py`**

Agregar la constante al principio del archivo (después de los imports):

```python
SCANNED_PDF_MARKER = "__SCANNED_PDF__"
```

Modificar `_parse_pdf` para retornar el marker. Ubicar el bloque:

```python
    if not texts:
        raise EmptyDocumentError(
            f"PDF sin texto: {path.name}. Convertir a texto antes de reintentar (OCR fuera de scope)."
        )
```

Y reemplazar por:

```python
    if not texts:
        return SCANNED_PDF_MARKER
```

- [ ] **Step 4: Correr los tests para confirmar que pasan**

```bash
.venv/Scripts/python.exe -m pytest tests/test_parsers.py -v
```

Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add scripts/lib/parsers.py tests/test_parsers.py
git commit -m "feat: parsers retorna SCANNED_PDF_MARKER para PDFs sin texto extraible"
```

---

### Task 5: Ingesta library — clasificación de rol + detección de redundantes

**Files:**
- Create: `scripts/lib/ingesta.py`
- Create: `tests/test_ingesta.py`

**Interfaces:**
- Consumes: `difflib` (stdlib).
- Produces:
  - `clasificar_rol(nombre: str) -> str` — devuelve `"sustancial"`, `"plantilla"`, o `"administrativo"`.
  - `PATRON_PLANTILLA` y `PATRON_ADMINISTRATIVO` (regex compiladas).
  - `detectar_redundantes(paths_con_scanned_flag: list[tuple[Path, bool]], threshold: float = 0.7) -> list[Path]` — devuelve la lista de paths escaneados que son redundantes con un legible.

- [ ] **Step 1: Escribir tests fallando en `tests/test_ingesta.py`**

Crear archivo:

```python
from pathlib import Path

from scripts.lib.ingesta import (
    clasificar_rol,
    detectar_redundantes,
)


def test_clasificar_rol_anexo_es_plantilla():
    assert clasificar_rol("ANEXO_Nº_1_Identificacion_del_oferente.docx") == "plantilla"
    assert clasificar_rol("ANEXOS_4_pacto_integridad.doc") == "plantilla"
    assert clasificar_rol("Anexo_2_declaracion_conflicto.doc") == "plantilla"


def test_clasificar_rol_decreto_es_administrativo():
    assert clasificar_rol("Decretos_A-511_APRUEBA_BAG_Y_EETT_4589-12-LE26.pdf") == "administrativo"
    assert clasificar_rol("Resolucion_233.pdf") == "administrativo"


def test_clasificar_rol_cdp_ficha_solicitud_son_administrativos():
    assert clasificar_rol("CDP 143.pdf") == "administrativo"
    assert clasificar_rol("FICHA.pdf") == "administrativo"
    assert clasificar_rol("SOLICITUD 49.pdf") == "administrativo"


def test_clasificar_rol_bases_y_eett_son_sustanciales():
    assert clasificar_rol("BASES_ADMINISTRATIVAS_GENERALES_ID_4589-12-LE26.pdf") == "sustancial"
    assert clasificar_rol("EETT-4589-12-LE26.pdf") == "sustancial"
    assert clasificar_rol("TDR Desarrollo de Software.docx") == "sustancial"
    assert clasificar_rol("respuestas-DecretosA-514.pdf") == "sustancial"


def test_clasificar_rol_case_insensitive():
    assert clasificar_rol("anexo_1.docx") == "plantilla"
    assert clasificar_rol("DECRETO_A-511.pdf") == "administrativo"


def test_detectar_redundantes_par_legible_escaneado_con_id_similar(tmp_path):
    """Torres del Paine: EETT-4589-12-LE26.pdf (legible) + ESPECIFICACIONES_TECNICAS_4589-12-LE26_0001.pdf (escaneado).
    Stems distintos pero con id comun 4589-12-LE26. Con threshold 0.4 deberian matchear."""
    a = tmp_path / "EETT-4589-12-LE26.pdf"
    b = tmp_path / "ESPECIFICACIONES_TECNICAS_4589-12-LE26_0001.pdf"
    a.write_text("x"); b.write_text("y")
    result = detectar_redundantes([(a, False), (b, True)], threshold=0.4)
    assert b in result
    assert a not in result


def test_detectar_redundantes_no_dispara_entre_dos_legibles(tmp_path):
    a = tmp_path / "EETT.pdf"
    b = tmp_path / "ESPECIFICACIONES.pdf"
    a.write_text("x"); b.write_text("y")
    result = detectar_redundantes([(a, False), (b, False)], threshold=0.4)
    assert result == []


def test_detectar_redundantes_no_dispara_entre_dos_escaneados(tmp_path):
    a = tmp_path / "EETT.pdf"
    b = tmp_path / "ESPECIFICACIONES.pdf"
    a.write_text("x"); b.write_text("y")
    result = detectar_redundantes([(a, True), (b, True)], threshold=0.4)
    assert result == []


def test_detectar_redundantes_stems_distintos_no_matchean(tmp_path):
    a = tmp_path / "EETT.pdf"
    b = tmp_path / "OTRO-DOC-COMPLETAMENTE-DISTINTO.pdf"
    a.write_text("x"); b.write_text("y")
    result = detectar_redundantes([(a, False), (b, True)], threshold=0.7)
    assert result == []
```

- [ ] **Step 2: Correr los tests para confirmar que fallan**

```bash
.venv/Scripts/python.exe -m pytest tests/test_ingesta.py -v
```

Expected: FAIL con `ModuleNotFoundError`.

- [ ] **Step 3: Implementar `scripts/lib/ingesta.py`**

```python
"""Ingesta: clasificacion de rol de documentos + deteccion de redundancia."""
from __future__ import annotations

import re
from difflib import SequenceMatcher
from pathlib import Path


PATRON_PLANTILLA = re.compile(
    r"(?i)(?:^|[_\s\-])anexo[_\s\-]|declaracion|conflicto|integridad|"
    r"identificacion.*oferente|oferta.*economica|pacto"
)
PATRON_ADMINISTRATIVO = re.compile(
    r"(?i)^decreto|^resolucion|^cdp[_\s]|^solicitud[_\s]?\d|^ficha[\s.]|^acta"
)


def clasificar_rol(nombre: str) -> str:
    """Clasifica un nombre de archivo por su rol en la licitacion.

    Returns:
        "plantilla" — formulario a llenar por el oferente (anexos)
        "administrativo" — decreto, resolucion, cdp, ficha, solicitud
        "sustancial" — resto (bases, EETT, TDR, respuestas)
    """
    if PATRON_PLANTILLA.search(nombre):
        return "plantilla"
    if PATRON_ADMINISTRATIVO.search(nombre):
        return "administrativo"
    return "sustancial"


def _stem_normalizado(p: Path) -> str:
    """Stem en lowercase con separadores homogeneizados."""
    return p.stem.lower().replace("_", "-").replace(" ", "-")


def detectar_redundantes(
    paths_con_scanned_flag: list[tuple[Path, bool]],
    threshold: float = 0.7,
) -> list[Path]:
    """Detecta PDFs escaneados que son redundantes con un archivo legible del mismo scope.

    Args:
        paths_con_scanned_flag: lista de (path, is_scanned).
        threshold: similitud minima entre stems para considerar redundancia.

    Returns:
        Lista de paths escaneados marcados como redundantes.
    """
    legibles = [p for p, is_scanned in paths_con_scanned_flag if not is_scanned]
    escaneados = [p for p, is_scanned in paths_con_scanned_flag if is_scanned]
    redundantes: list[Path] = []
    for esc in escaneados:
        s_esc = _stem_normalizado(esc)
        for leg in legibles:
            s_leg = _stem_normalizado(leg)
            ratio = SequenceMatcher(None, s_esc, s_leg).ratio()
            if ratio >= threshold:
                redundantes.append(esc)
                break
    return redundantes
```

- [ ] **Step 4: Correr los tests para confirmar que pasan**

```bash
.venv/Scripts/python.exe -m pytest tests/test_ingesta.py -v
```

Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add scripts/lib/ingesta.py tests/test_ingesta.py
git commit -m "feat: libreria de ingesta con clasificacion de rol y deteccion de redundantes"
```

---

### Task 6: parse_docs.py — integración de ingesta + OCR + frontmatter YAML

**Files:**
- Modify: `scripts/parse_docs.py`
- Modify: `tests/test_parse_docs_script.py`

**Interfaces:**
- Consumes: `parse_document`, `SCANNED_PDF_MARKER`, `SUPPORTED_EXTS` de Task 4; `clasificar_rol`, `detectar_redundantes` de Task 5; `render_scanned_pdf` de Task 3.
- Produces:
  - CLI: `python -m scripts.parse_docs <inbox> --cliente X --slug Y --hoy YYYY-MM-DD [--out-root PATH] [--incluir-todo] [--sin-priorizacion]`.
  - `docs-normalizados/*.md` con frontmatter YAML (`rol`, `tipo`, `origen`).
  - Para PDFs escaneados: renderiza páginas a `docs-normalizados/<stem>_pages/pag_XX.png` + un `.md` puente.
  - Imprime resumen: incluidos, excluidos-por-rol, omitidos-por-redundancia.

- [ ] **Step 1: Escribir tests fallando en `tests/test_parse_docs_script.py`**

Agregar al final del archivo:

```python
def test_parse_docs_escenario_torres_del_paine_filtra_y_prioriza(tmp_path):
    """Escenario: EETT.pdf legible + ESPECIFICACIONES.pdf escaneado + ANEXO_1.docx + Decreto.pdf.
    Resultado esperado: solo EETT en docs-normalizados, resto excluido con motivo."""
    inbox = tmp_path / "inbox" / "torres-paine" / "gestion"
    inbox.mkdir(parents=True)
    shutil.copy(FIX / "sample.pdf", inbox / "EETT-4589.pdf")  # legible
    shutil.copy(FIX / "sample_scanned.pdf", inbox / "ESPECIFICACIONES_TECNICAS_4589_0001.pdf")  # escaneado, redundante
    shutil.copy(FIX / "sample.docx", inbox / "ANEXO_1_identificacion.docx")  # plantilla
    shutil.copy(FIX / "sample.md", inbox / "Decreto_A-511.md")  # administrativo

    result = _run(
        [
            sys.executable, "-m", "scripts.parse_docs",
            str(inbox),
            "--cliente", "torres-paine",
            "--slug", "gestion",
            "--hoy", "2026-07-24",
            "--out-root", str(tmp_path / "estimaciones"),
        ],
        cwd=str(ROOT),
    )
    assert result.returncode == 0, result.stderr
    dest = tmp_path / "estimaciones" / "torres-paine" / "2026-07-24-gestion"
    assert (dest / "docs-normalizados" / "EETT-4589.md").exists()
    # Escaneado no normalizado (omitido por redundancia)
    assert not (dest / "docs-normalizados" / "ESPECIFICACIONES_TECNICAS_4589_0001.md").exists()
    # Plantilla y administrativo no normalizados
    assert not (dest / "docs-normalizados" / "ANEXO_1_identificacion.md").exists()
    assert not (dest / "docs-normalizados" / "Decreto_A-511.md").exists()
    # Pero los 4 originales sí están en docs-originales
    assert (dest / "docs-originales" / "EETT-4589.pdf").exists()
    assert (dest / "docs-originales" / "ANEXO_1_identificacion.docx").exists()
    # Frontmatter YAML del EETT:
    contenido = (dest / "docs-normalizados" / "EETT-4589.md").read_text(encoding="utf-8")
    assert contenido.startswith("---\n")
    assert "rol: sustancial" in contenido
    assert "tipo: pdf-texto" in contenido


def test_parse_docs_incluir_todo_procesa_plantillas(tmp_path):
    inbox = tmp_path / "inbox" / "test" / "case"
    inbox.mkdir(parents=True)
    shutil.copy(FIX / "sample.docx", inbox / "ANEXO_1_identificacion.docx")

    result = _run(
        [
            sys.executable, "-m", "scripts.parse_docs",
            str(inbox),
            "--cliente", "test", "--slug", "case", "--hoy", "2026-07-24",
            "--out-root", str(tmp_path / "estimaciones"),
            "--incluir-todo",
        ],
        cwd=str(ROOT),
    )
    assert result.returncode == 0, result.stderr
    dest = tmp_path / "estimaciones" / "test" / "2026-07-24-case"
    assert (dest / "docs-normalizados" / "ANEXO_1_identificacion.md").exists()
    contenido = (dest / "docs-normalizados" / "ANEXO_1_identificacion.md").read_text(encoding="utf-8")
    assert "rol: plantilla" in contenido


def test_parse_docs_pdf_escaneado_renderiza_paginas_y_escribe_puente(tmp_path):
    inbox = tmp_path / "inbox" / "test" / "case"
    inbox.mkdir(parents=True)
    shutil.copy(FIX / "sample_scanned.pdf", inbox / "escaneado.pdf")

    result = _run(
        [
            sys.executable, "-m", "scripts.parse_docs",
            str(inbox),
            "--cliente", "test", "--slug", "case", "--hoy", "2026-07-24",
            "--out-root", str(tmp_path / "estimaciones"),
        ],
        cwd=str(ROOT),
    )
    assert result.returncode == 0, result.stderr
    dest = tmp_path / "estimaciones" / "test" / "2026-07-24-case"
    puente = dest / "docs-normalizados" / "escaneado.md"
    assert puente.exists()
    contenido = puente.read_text(encoding="utf-8")
    assert "tipo: pdf-escaneado" in contenido
    assert "paginas: 3" in contenido
    pages_dir = dest / "docs-normalizados" / "escaneado_pages"
    assert pages_dir.exists()
    assert (pages_dir / "pag_01.png").exists()
    assert (pages_dir / "pag_02.png").exists()
    assert (pages_dir / "pag_03.png").exists()
```

- [ ] **Step 2: Correr los tests para confirmar que fallan**

```bash
.venv/Scripts/python.exe -m pytest tests/test_parse_docs_script.py -v
```

Expected: FAIL — no existe aún el filtrado ni el frontmatter.

- [ ] **Step 3: Reescribir `scripts/parse_docs.py`**

```python
"""Ingesta desde inbox: parsea documentos, clasifica rol, renderiza escaneados, filtra."""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

from scripts.lib.ingesta import clasificar_rol, detectar_redundantes
from scripts.lib.ocr import render_scanned_pdf
from scripts.lib.parsers import parse_document, SCANNED_PDF_MARKER, SUPPORTED_EXTS


def _frontmatter(rol: str, tipo: str, origen: str, extra: dict | None = None) -> str:
    lines = ["---", f"rol: {rol}", f"tipo: {tipo}", f"origen: {origen}"]
    if extra:
        for k, v in extra.items():
            lines.append(f"{k}: {v}")
    lines.append("---")
    lines.append("")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Ingesta y normalizacion de docs de licitacion")
    ap.add_argument("inbox", type=Path)
    ap.add_argument("--cliente", required=True)
    ap.add_argument("--slug", required=True)
    ap.add_argument("--hoy", required=True)
    ap.add_argument("--out-root", type=Path, default=Path("estimaciones"))
    ap.add_argument("--incluir-todo", action="store_true", help="Procesa plantillas y administrativos tambien")
    ap.add_argument("--sin-priorizacion", action="store_true", help="Procesa PDFs escaneados aunque haya un legible similar")
    args = ap.parse_args(argv)

    if not args.inbox.exists() or not args.inbox.is_dir():
        print(f"ERROR: inbox no existe o no es directorio: {args.inbox}", file=sys.stderr)
        return 1

    docs = sorted(p for p in args.inbox.rglob("*") if p.is_file() and p.suffix.lower() in SUPPORTED_EXTS)
    if not docs:
        print(f"ERROR: no hay documentos soportados en {args.inbox}", file=sys.stderr)
        return 1

    dest = args.out_root / args.cliente / f"{args.hoy}-{args.slug}"
    (dest / "docs-originales").mkdir(parents=True, exist_ok=True)
    (dest / "docs-normalizados").mkdir(parents=True, exist_ok=True)

    # 1. Clasificar cada doc por rol
    clasificado = [(doc, clasificar_rol(doc.name)) for doc in docs]

    excluidos_por_rol: list[tuple[Path, str]] = []
    a_procesar: list[Path] = []
    for doc, rol in clasificado:
        if rol in ("plantilla", "administrativo") and not args.incluir_todo:
            excluidos_por_rol.append((doc, rol))
        else:
            a_procesar.append(doc)

    # 2. Copiar TODOS los originales (incluso excluidos por rol)
    for doc in docs:
        try:
            rel = doc.relative_to(args.inbox)
            flat_name = "_".join(rel.parts)
            shutil.copy2(doc, dest / "docs-originales" / flat_name)
        except Exception as e:
            print(f"ERROR copiando {doc.name}: {e}", file=sys.stderr)
            return 1

    # 3. Pre-parseo para detectar escaneados (necesario para priorizacion)
    parseos: dict[Path, str] = {}
    for doc in a_procesar:
        try:
            parseos[doc] = parse_document(doc)
        except Exception as e:
            print(f"ERROR parseando {doc.name}: {e}", file=sys.stderr)
            return 1

    # 4. Deteccion de redundancia legible-vs-escaneado
    paths_con_flag = [(doc, parseos[doc] == SCANNED_PDF_MARKER) for doc in a_procesar]
    if args.sin_priorizacion:
        omitidos_por_redundancia: list[Path] = []
    else:
        omitidos_por_redundancia = detectar_redundantes(paths_con_flag, threshold=0.4)

    # 5. Escribir docs-normalizados
    procesados = 0
    for doc in a_procesar:
        if doc in omitidos_por_redundancia:
            continue
        rol = clasificar_rol(doc.name)
        rel = doc.relative_to(args.inbox)
        flat_stem = "_".join(rel.with_suffix("").parts)
        out = dest / "docs-normalizados" / f"{flat_stem}.md"
        contenido_parseado = parseos[doc]
        if contenido_parseado == SCANNED_PDF_MARKER:
            pages_dir = dest / "docs-normalizados" / f"{flat_stem}_pages"
            paginas = render_scanned_pdf(doc, pages_dir, resolution=180)
            fm = _frontmatter(
                rol=rol, tipo="pdf-escaneado", origen=doc.name,
                extra={"paginas": len(paginas)},
            )
            cuerpo = (
                f"⚠ Este documento es un PDF escaneado (sin texto extraible).\n"
                f"Las paginas estan renderizadas como imagenes en `{flat_stem}_pages/`.\n\n"
                f"El subagent estimador-klg debe leer cada imagen con `Read` para procesar el contenido.\n"
            )
            out.write_text(fm + cuerpo, encoding="utf-8")
        else:
            ext = doc.suffix.lower().lstrip(".")
            tipo = "pdf-texto" if ext == "pdf" else ext
            fm = _frontmatter(rol=rol, tipo=tipo, origen=doc.name)
            out.write_text(fm + contenido_parseado, encoding="utf-8")
        procesados += 1
        print(f"OK: {rel.as_posix()} -> {out.name} ({rol})")

    # 6. Reporte
    if omitidos_por_redundancia:
        print(f"\nOMITIDOS por redundancia con legible ({len(omitidos_por_redundancia)}):")
        for p in omitidos_por_redundancia:
            print(f"  - {p.name} (escaneado, existe legible con stem similar)")

    if excluidos_por_rol:
        print(f"\nEXCLUIDOS por rol ({len(excluidos_por_rol)}):")
        for p, rol in excluidos_por_rol:
            print(f"  - {p.name} ({rol})")

    print(f"\nOK: {procesados} docs procesados en {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Step 4: Correr los tests para confirmar que pasan**

```bash
.venv/Scripts/python.exe -m pytest tests/test_parse_docs_script.py -v
```

Expected: PASS.

- [ ] **Step 5: Correr suite completa**

```bash
.venv/Scripts/python.exe -m pytest --cov=scripts/lib --cov-fail-under=80
```

Expected: PASS, coverage ≥ 80%.

- [ ] **Step 6: Commit**

```bash
git add scripts/parse_docs.py tests/test_parse_docs_script.py
git commit -m "feat: parse_docs con filtrado por rol, priorizacion legible/escaneado y frontmatter YAML"
```

---

### Task 7: prepare_context.py — leer frontmatter YAML + carga condicional de catálogo

**Files:**
- Modify: `scripts/prepare_context.py`
- Modify: `tests/test_prepare_context.py`

**Interfaces:**
- Consumes: `docs-normalizados/*.md` con frontmatter YAML.
- Produces:
  - `contexto.md` con sección "Rol de documentos" (tabla).
  - Carga condicional de `catalogo/normativa-chilena.md` si moneda detectada es CLP o UF.

- [ ] **Step 1: Escribir tests fallando en `tests/test_prepare_context.py`**

Agregar al final:

```python
def test_prepare_context_incluye_tabla_de_roles_desde_frontmatter(tmp_path):
    est = _prep_estimacion(tmp_path)
    (est / "docs-normalizados" / "req.md").write_text(
        "---\nrol: sustancial\ntipo: pdf-texto\norigen: req.pdf\n---\n\n# Req\n\n- Login\n",
        encoding="utf-8",
    )
    (est / "docs-normalizados" / "escaneado.md").write_text(
        "---\nrol: sustancial\ntipo: pdf-escaneado\norigen: escaneado.pdf\npaginas: 5\n---\n\n⚠ Escaneado\n",
        encoding="utf-8",
    )
    cat = _prep_catalogo(tmp_path)
    cfg = cat / "config.yaml"
    cfg.write_text(
        (ROOT / "catalogo" / "config.yaml").read_text(encoding="utf-8"),
        encoding="utf-8",
    )

    result = subprocess.run(
        [
            sys.executable, "-m", "scripts.prepare_context",
            str(est),
            "--hoy", "2026-07-24",
            "--config", str(cfg),
            "--catalogo-dir", str(cat),
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    contexto = (est / "contexto.md").read_text(encoding="utf-8")
    assert "Rol de documentos" in contexto or "rol:" in contexto
    assert "req.md" in contexto
    assert "escaneado.md" in contexto
    assert "pdf-texto" in contexto
    assert "pdf-escaneado" in contexto


def test_prepare_context_carga_normativa_chilena_si_hay_uf_o_clp(tmp_path):
    est = _prep_estimacion(tmp_path)
    (est / "docs-normalizados" / "req.md").write_text(
        "---\nrol: sustancial\ntipo: pdf-texto\norigen: req.pdf\n---\n\n"
        "Presupuesto: 1650 UF (Unidades de Fomento).\n",
        encoding="utf-8",
    )
    cat = _prep_catalogo(tmp_path)
    (cat / "normativa-chilena.md").write_text("# Normativa chilena\n\nLey 19.886 — Compras Publicas.\n", encoding="utf-8")
    cfg = cat / "config.yaml"
    cfg.write_text(
        (ROOT / "catalogo" / "config.yaml").read_text(encoding="utf-8"),
        encoding="utf-8",
    )

    result = subprocess.run(
        [
            sys.executable, "-m", "scripts.prepare_context",
            str(est),
            "--hoy", "2026-07-24",
            "--config", str(cfg),
            "--catalogo-dir", str(cat),
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    contexto = (est / "contexto.md").read_text(encoding="utf-8")
    assert "Normativa chilena" in contexto or "Ley 19.886" in contexto
```

- [ ] **Step 2: Correr los tests para confirmar que fallan**

```bash
.venv/Scripts/python.exe -m pytest tests/test_prepare_context.py -v
```

Expected: FAIL.

- [ ] **Step 3: Modificar `scripts/prepare_context.py`**

Reemplazar la construcción del `docs_listado` por lectura de frontmatter + tabla de roles. Ubicar en la función `main`:

```python
    docs_listado = "\n".join(f"- `docs-normalizados/{p.name}`" for p in sorted(docs_norm.glob("*.md")))
```

Y reemplazarlo por:

```python
    docs_metadata = []
    for md_file in sorted(docs_norm.glob("*.md")):
        rol = "desconocido"
        tipo = "desconocido"
        paginas = ""
        try:
            content = md_file.read_text(encoding="utf-8")
            if content.startswith("---\n"):
                fm_end = content.find("\n---\n", 4)
                if fm_end > 0:
                    fm = content[4:fm_end]
                    for line in fm.split("\n"):
                        if line.startswith("rol:"):
                            rol = line.split(":", 1)[1].strip()
                        elif line.startswith("tipo:"):
                            tipo = line.split(":", 1)[1].strip()
                        elif line.startswith("paginas:"):
                            paginas = line.split(":", 1)[1].strip()
        except Exception:
            pass
        docs_metadata.append((md_file.name, rol, tipo, paginas))

    tabla_filas = "\n".join(
        f"| {name} | {rol} | {tipo} | {pag} |"
        for name, rol, tipo, pag in docs_metadata
    )
    tabla_roles = (
        "\n\n## Rol de documentos\n\n"
        "| Archivo | Rol | Tipo | Paginas |\n"
        "|---------|-----|------|---------|\n"
        + tabla_filas
    )
    docs_listado = "\n".join(
        f"- `docs-normalizados/{name}` (rol: {rol}, tipo: {tipo}"
        + (f", paginas: {pag}" if pag else "")
        + ")"
        for name, rol, tipo, pag in docs_metadata
    ) + tabla_roles

    # Deteccion heuristica de licitacion chilena para cargar normativa
    es_chilena = False
    for md_file in docs_norm.glob("*.md"):
        try:
            texto = md_file.read_text(encoding="utf-8").lower()
            if "unidades de fomento" in texto or " uf " in texto or "pesos chilenos" in texto or " clp" in texto:
                es_chilena = True
                break
        except Exception:
            continue

    if es_chilena:
        normativa_path = args.catalogo_dir / "normativa-chilena.md"
        if normativa_path.exists():
            docs_listado += "\n\n## Normativa chilena aplicable\n\n" + normativa_path.read_text(encoding="utf-8")
```

- [ ] **Step 4: Correr los tests para confirmar que pasan**

```bash
.venv/Scripts/python.exe -m pytest tests/test_prepare_context.py -v
```

Expected: PASS.

- [ ] **Step 5: Correr suite completa**

```bash
.venv/Scripts/python.exe -m pytest --cov=scripts/lib --cov-fail-under=80
```

Expected: PASS.

- [ ] **Step 6: Commit**

```bash
git add scripts/prepare_context.py tests/test_prepare_context.py
git commit -m "feat: prepare_context lee frontmatter YAML y carga normativa chilena condicional"
```

---

### Task 8: render_outputs + template interno — vigencia + transferencia + sanity + CLP monto

**Files:**
- Modify: `templates/output-interno.md.j2`
- Modify: `scripts/render_outputs.py`
- Modify: `tests/test_render_outputs.py`

**Interfaces:**
- Consumes: `AgentOutput.vigencia`, `AgentOutput.transferencia_codigo_fuente`, `ViabilidadReserva.sanity_warning`, `AgentOutput.moneda_original == "CLP"`.
- Produces: interno.md con secciones "Vigencia", "Transferencia código fuente / IP", warning de sanity destacado, fila `Monto en CLP (a TC oficial)`.

- [ ] **Step 1: Escribir tests fallando en `tests/test_render_outputs.py`**

Agregar al final:

```python
def test_render_muestra_seccion_vigencia_cuando_esta_seteada(tmp_path):
    est = tmp_path / "estimaciones" / "test" / "2026-07-24-v"
    est.mkdir(parents=True)
    output = _sample_agent_output()
    output["schema_version"] = 4
    output["vigencia"] = {"meses_desarrollo": 10, "meses_garantia": 5, "fecha_limite": "2026-12-31"}
    (est / "agent-output.json").write_text(json.dumps(output), encoding="utf-8")

    cat = tmp_path / "catalogo"
    cat.mkdir()
    (cat / "config.yaml").write_text(
        (ROOT / "catalogo" / "config.yaml").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    (cat / "fx-cache.json").write_text(json.dumps(_sample_fx_cache()), encoding="utf-8")

    result = subprocess.run(
        [
            sys.executable, "-m", "scripts.render_outputs",
            str(est),
            "--hoy", "2026-07-24",
            "--config", str(cat / "config.yaml"),
            "--catalogo-dir", str(cat),
            "--templates-dir", str(ROOT / "templates"),
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    interno = (est / "estimacion-interna.md").read_text(encoding="utf-8")
    assert "Vigencia" in interno
    assert "10" in interno
    assert "5" in interno
    assert "2026-12-31" in interno


def test_render_muestra_transferencia_codigo_fuente_cuando_true(tmp_path):
    est = tmp_path / "estimaciones" / "test" / "2026-07-24-t"
    est.mkdir(parents=True)
    output = _sample_agent_output()
    output["schema_version"] = 4
    output["transferencia_codigo_fuente"] = True
    (est / "agent-output.json").write_text(json.dumps(output), encoding="utf-8")

    cat = tmp_path / "catalogo"
    cat.mkdir()
    (cat / "config.yaml").write_text(
        (ROOT / "catalogo" / "config.yaml").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    (cat / "fx-cache.json").write_text(json.dumps(_sample_fx_cache()), encoding="utf-8")

    result = subprocess.run(
        [
            sys.executable, "-m", "scripts.render_outputs",
            str(est),
            "--hoy", "2026-07-24",
            "--config", str(cat / "config.yaml"),
            "--catalogo-dir", str(cat),
            "--templates-dir", str(ROOT / "templates"),
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    interno = (est / "estimacion-interna.md").read_text(encoding="utf-8")
    assert "Transferencia" in interno
    assert "codigo fuente" in interno.lower() or "código fuente" in interno.lower()


def test_render_muestra_sanity_warning_cuando_presupuesto_insuficiente(tmp_path):
    est = tmp_path / "estimaciones" / "test" / "2026-07-24-s"
    est.mkdir(parents=True)
    output = _sample_agent_output()
    output["schema_version"] = 4
    output["moneda_original"] = "ARS"
    output["precio_total_pliego"] = 1_000_000
    (est / "agent-output.json").write_text(json.dumps(output), encoding="utf-8")

    cat = tmp_path / "catalogo"
    cat.mkdir()
    (cat / "config.yaml").write_text(
        (ROOT / "catalogo" / "config.yaml").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    (cat / "fx-cache.json").write_text(json.dumps(_sample_fx_cache()), encoding="utf-8")

    result = subprocess.run(
        [
            sys.executable, "-m", "scripts.render_outputs",
            str(est),
            "--hoy", "2026-07-24",
            "--config", str(cat / "config.yaml"),
            "--catalogo-dir", str(cat),
            "--templates-dir", str(ROOT / "templates"),
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    interno = (est / "estimacion-interna.md").read_text(encoding="utf-8")
    assert "SANITY" in interno.upper() or "Rate implicito" in interno or "por debajo" in interno.lower()


def test_render_moneda_clp_muestra_fila_monto(tmp_path):
    est = tmp_path / "estimaciones" / "test" / "2026-07-24-c"
    est.mkdir(parents=True)
    output = _sample_agent_output()
    output["schema_version"] = 4
    output["moneda_original"] = "CLP"
    (est / "agent-output.json").write_text(json.dumps(output), encoding="utf-8")

    cat = tmp_path / "catalogo"
    cat.mkdir()
    (cat / "config.yaml").write_text(
        (ROOT / "catalogo" / "config.yaml").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    (cat / "fx-cache.json").write_text(json.dumps(_sample_fx_cache()), encoding="utf-8")

    result = subprocess.run(
        [
            sys.executable, "-m", "scripts.render_outputs",
            str(est),
            "--hoy", "2026-07-24",
            "--config", str(cat / "config.yaml"),
            "--catalogo-dir", str(cat),
            "--templates-dir", str(ROOT / "templates"),
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    interno = (est / "estimacion-interna.md").read_text(encoding="utf-8")
    assert "CLP" in interno
```

- [ ] **Step 2: Correr los tests para confirmar que fallan**

```bash
.venv/Scripts/python.exe -m pytest tests/test_render_outputs.py -v
```

Expected: FAIL — template no tiene aún las secciones nuevas.

- [ ] **Step 3: Modificar `render_outputs.py` para computar monto CLP**

Ubicar el bloque `elif output.moneda_original == "ARS":` en `main` y agregar antes:

```python
        elif output.moneda_original == "CLP":
            if fx.usd_clp is None:
                raise RuntimeError("FX USD/CLP no disponible")
            m_bajo = totales.usd_klg_bajo * fx.usd_clp
            m_alto = totales.usd_klg_alto * fx.usd_clp
```

- [ ] **Step 4: Modificar `templates/output-interno.md.j2`**

**a) Bloque de sanity warning al principio** — ubicar el inicio del template (después del H1 y las líneas de fecha/modelo) y agregar antes de "## Resumen ejecutivo":

```jinja
{% if totales.viabilidad_reserva and totales.viabilidad_reserva.sanity_warning -%}
> ⚠ **SANITY CHECK PRESUPUESTO FALLADO**
>
> {{ totales.viabilidad_reserva.sanity_warning }}

{% endif -%}
```

**b) Fila CLP en la tabla de totales** — ubicar el bloque `{% if montos_ars -%}` y agregar antes:

```jinja
{% if output.moneda_original == "CLP" and monto_moneda_original_bajo is not none -%}
| Monto en CLP (a TC oficial {{ "%.0f"|format(fx.usd_clp) }}) | {{ "%.2f"|format(monto_moneda_original_bajo) }} | {{ "%.2f"|format(monto_moneda_original_alto) }} | — |
{% endif -%}
```

**c) Sección Vigencia** — ubicar el final del bloque de "Comparacion con la bolsa del pliego" (`{% endif %}` que cierra ese bloque) y agregar después:

```jinja
{% if output.vigencia -%}
## Vigencia

{% if output.vigencia.meses_desarrollo -%}
- Meses de desarrollo: **{{ "%.0f"|format(output.vigencia.meses_desarrollo) }}**
{% endif -%}
{% if output.vigencia.meses_garantia is not none -%}
- Meses de garantia tecnica: **{{ "%.0f"|format(output.vigencia.meses_garantia) }}**
{% endif -%}
{% if output.vigencia.fecha_limite -%}
- Fecha limite del contrato: **{{ output.vigencia.fecha_limite }}**
{% endif -%}
{% endif %}
```

**d) Sección Transferencia** — al final del template, después de riesgos internos:

```jinja
{% if output.transferencia_codigo_fuente -%}
## Transferencia de codigo fuente / IP

> El contrato exige transferencia de código fuente y propiedad intelectual al cliente al finalizar.
>
> **Impacto en estimacion:** mayor esfuerzo de documentacion tecnica, handover formal y capacitacion (~+10-15% en modulos de documentacion y capacitacion).
{% endif -%}
```

- [ ] **Step 5: Correr los tests para confirmar que pasan**

```bash
.venv/Scripts/python.exe -m pytest tests/test_render_outputs.py -v
```

Expected: PASS.

- [ ] **Step 6: Correr suite completa + coverage**

```bash
.venv/Scripts/python.exe -m pytest --cov=scripts/lib --cov-fail-under=80
```

Expected: PASS, coverage ≥ 80%.

- [ ] **Step 7: Commit**

```bash
git add scripts/render_outputs.py templates/output-interno.md.j2 tests/test_render_outputs.py
git commit -m "feat: template interno con vigencia, transferencia, sanity warning y monto CLP"
```

---

### Task 9: Catálogo — normativa chilena + Convenio Marco 2239-19-LR23

**Files:**
- Create: `catalogo/normativa-chilena.md`
- Modify: `catalogo/ajustes-por-cliente.md`

**Interfaces:**
- Consumes: nada nuevo.
- Produces: contenido para el subagent cuando la licitación es chilena.

- [ ] **Step 1: Crear `catalogo/normativa-chilena.md`**

```markdown
# Normativa Chilena de Referencia

Glosario de leyes y decretos citados frecuentemente en licitaciones publicas chilenas. Se carga automaticamente en el contexto cuando el pipeline detecta moneda UF o CLP.

## Leyes principales

- **Ley 19.886** — Bases sobre Contratos Administrativos de Suministros y Prestacion de Servicios (Ley de Compras Publicas).
- **Ley 19.799** — Sobre documentos electronicos, firma electronica y servicios de certificacion.
- **Ley 20.285** — Sobre acceso a la informacion publica (Ley de Transparencia).
- **Ley 21.180** — Sobre transformacion digital del Estado.
- **Ley 19.628** — Sobre proteccion de la vida privada (datos personales).
- **Ley 21.719** — Sobre proteccion de datos personales (nueva ley 2024).
- **Ley 20.393** — Sobre responsabilidad penal de las personas juridicas.
- **Ley 21.040** — Sistema de Educacion Publica (creo SLEPs).

## Decretos y estatutos

- **DFL N°1/1996** — Estatuto Docente.
- **Decreto N°306/2007** — Reglamento Jornada Escolar Completa (JECD).

## Contexto de facturacion

- **IVA:** 19% en Chile (no 21% como Argentina).
- **IIBB:** no existe en Chile. Equivalente parcial es la Patente Comercial municipal.
- **UTM (Unidad Tributaria Mensual):** referencia para tramos de contratacion. Cambia mensualmente. En 2026 aprox CLP 68.000.
- **UF (Unidad de Fomento):** referencia para montos. Cambia diariamente. En 2026 aprox CLP 39.000.

## Plataforma Mercado Publico

- Portal oficial: mercadopublico.cl
- Formato de ID licitacion: `<institucion>-<consecutivo>-<tipo>` (ej: 2239-19-LR23, 4589-12-LE26).
- Sufijos de tipo:
  - `LR` — Licitacion por trato directo / Convenio Marco (Licitacion Reducida)
  - `LE` — Licitacion Publica > 100 UTM y ≤ 1000 UTM
  - `LP` — Licitacion Publica > 1000 UTM
  - `L1` — Licitacion Publica ≤ 100 UTM
```

- [ ] **Step 2: Modificar `catalogo/ajustes-por-cliente.md`**

Agregar al final:

```markdown

## Convenio Marco 2239-19-LR23 (Chilecompra)

- Convenio Marco de Desarrollo, Mantencion de Software e IaaS gestionado por la Direccion Chilecompra.
- **Requiere descuento por tramo UTM:** consultar tabla vigente de descuentos aplicables. Cada oferta parte de un precio base y se le aplica un porcentaje de descuento predefinido por tramo.
- **Tramos tipicos (referencia):**
  - Tramo 1: hasta 500 UTM
  - Tramo 2: 500-1000 UTM
  - Tramo 3: 1000-2000 UTM
  - Tramo 4: mas de 2000 UTM
- **Actores conocidos que operan bajo este marco:** Subsecretaria de Energia, Servicio Nacional de Aduanas.
- **Impacto en estimacion KLG:** el precio final al cliente ya viene con descuento — hay que restarlo del monto propuesto antes de calcular reservas.

## Municipalidades chilenas (LE = Licitacion Publica sin Convenio Marco)

- Presupuestos frecuentemente muy bajos, muchas veces sub-costo. Sanity check crucial.
- Aplican Ley 19.886 y su reglamento.
- IVA 19% incluido en el presupuesto anunciado.
- Municipalidades pequeñas (rurales, aisladas) suelen tener requerimientos ambiciosos con presupuestos modestos — flag automatico de rate implicito debajo de costo.

## SLEPs (Servicios Locales de Educacion Publica, Chile)

- Creados por Ley 21.040 (2017). Reemplazan progresivamente a los municipios en la gestion educativa.
- Alcances tipicos: sistemas de gestion educativa, cargas horarias, dotacion docente, programa PIE, control de gestion.
- Integraciones frecuentes: SIGE (MINEDUC), FUDEI, Microsoft 365, Clave Unica, FirmaGob.
- Requerimientos habituales: transferencia de codigo fuente + IP al SLEP al finalizar.
```

- [ ] **Step 3: Commit**

```bash
git add catalogo/normativa-chilena.md catalogo/ajustes-por-cliente.md
git commit -m "feat: catalogo con normativa chilena y ajustes de Convenio Marco 2239-19-LR23"
```

---

### Task 10: Subagent prompt — v4 fields + OCR reading

**Files:**
- Modify: `.claude/agents/estimador-klg.md`

**Interfaces:**
- Consumes: schema v4 de Task 1.
- Produces: system prompt actualizado del subagent.

- [ ] **Step 1: Modificar `.claude/agents/estimador-klg.md`**

**a)** Ubicar el bloque JSON de ejemplo (el que empieza con `"schema_version": 3`) y reemplazarlo por:

```json
{
  "schema_version": 4,
  "cliente": "<slug>",
  "moneda_original": "USD | ARS | UF | CLP",
  "modelo_comercial": "proyecto | bolsa-de-horas | staff-augmentation",
  "bolsa_total_horas": null,
  "precio_total_pliego": null,
  "vigencia": {
    "meses_desarrollo": null,
    "meses_garantia": null,
    "fecha_limite": null
  },
  "convenio_marco": null,
  "transferencia_codigo_fuente": false,
  "resumen_ejecutivo": "<2-4 oraciones>",
  "modulos": [
    {
      "nombre": "<nombre del modulo>",
      "compromiso_horas": null,
      "tareas": [
        {
          "desc": "<descripcion breve>",
          "perfil": "<backend-sr | backend-ssr | frontend-sr | frontend-ssr | fullstack-sr | fullstack-ssr | qa | devops | ux | pm | ...>",
          "horas_bajo": <numero>,
          "horas_alto": <numero>,
          "ai_agilizable_pct": <0-100>,
          "ai_notas": "<por que y en que se acelera con IA>"
        }
      ]
    }
  ],
  "supuestos": ["<supuesto visible al partner>"],
  "riesgos": ["<riesgo visible al partner>"],
  "supuestos_internos": ["<supuesto solo KLG>"],
  "riesgos_internos": ["<riesgo solo KLG>"],
  "viabilidad": {
    "veredicto": "viable | ajustado | no-viable",
    "razones": "<por que>",
    "sugerencias": "<opcional>"
  }
}
```

**b)** Actualizar las restricciones del schema. Reemplazar el bloque "Restricciones del schema:" completo por:

```markdown
Restricciones del schema:
- `horas_bajo <= horas_alto` (siempre).
- `ai_agilizable_pct` entre 0 y 100.
- `moneda_original` solo puede ser `USD`, `ARS`, `UF` o `CLP`.
- `veredicto` solo puede ser `viable`, `ajustado` o `no-viable`.
- `modelo_comercial` solo puede ser `proyecto`, `bolsa-de-horas` o `staff-augmentation`.
- `compromiso_horas` (a nivel modulo) es opcional; si lo omitis el pipeline usa `horas_bajo` (conservador).
- `bolsa_total_horas` es opcional; solo aplica cuando el pliego fija horas totales.
- `precio_total_pliego` es opcional; setealo si el pliego fija el monto total al cliente.
- `vigencia` es opcional; setea los campos que el pliego especifique (meses_desarrollo, meses_garantia, fecha_limite ISO).
- `convenio_marco` es opcional; setealo con el codigo si el pliego lo menciona (ej: "2239-19-LR23").
- `transferencia_codigo_fuente` default `false`; setealo a `true` si el RFP exige transferencia de codigo fuente + IP al cliente al finalizar.
```

**c)** Reemplazar la sección `# Metodo de trabajo` completa por:

```markdown
# Metodo de trabajo

1. Leer `contexto.md` primero para entender parametros y catalogo.
2. Consultar la tabla "Rol de documentos" en `contexto.md`. Priorizar lectura en este orden: `sustancial (bases, EETT, TDR) > sustancial (respuestas/aclaraciones) > administrativo` (los administrativos, si aparecen, son solo referencia contextual).
3. Leer todos los `docs-normalizados/*.md`. Cada uno tiene frontmatter YAML que indica:
   - `rol`: sustancial, plantilla o administrativo.
   - `tipo`: pdf-texto, pdf-escaneado, docx, xlsx, md, txt.
   - `origen`: nombre original del archivo.
4. **Para docs con `tipo: pdf-escaneado`**: leer con `Read` cada imagen en `docs-normalizados/<stem>_pages/pag_XX.png` UNA POR UNA. Extraer el texto visualmente y procesarlo como si fuera parte del RFP. Usá tus capacidades de vision.
5. Detectar `moneda_original` (ARS/UF/CLP/USD segun contenido del RFP).
6. Detectar `modelo_comercial`. Si es `bolsa-de-horas`, setear `bolsa_total_horas`. Si el pliego fija un monto total al cliente, setear `precio_total_pliego`.
7. Detectar `vigencia`: buscar plazos en el pliego (meses de desarrollo, meses de garantia, fecha limite). Setea los campos que apliquen.
8. Detectar `convenio_marco`: si el pliego menciona explicitamente un ID de Convenio Marco (formato tipico `NNNN-NN-LRNN`), setealo.
9. Detectar `transferencia_codigo_fuente`: si el RFP exige transferencia de codigo fuente + IP al cliente al finalizar, setear `true`.
10. Descomponer en modulos coherentes. Reusar nombres del catalogo cuando aplique.
11. Por cada modulo, descomponer en tareas de 8-80 h con perfil, `horas_bajo`, `horas_alto`, `ai_agilizable_pct` y `ai_notas`.
12. Setear `compromiso_horas` por modulo si aplica (bolsa fija o rangos muy amplios).
13. Dividir supuestos y riesgos en publicos e internos.
14. Emitir veredicto de viabilidad cualitativo.
15. Escribir `agent-output.json` con `schema_version: 4`.
```

**d)** Agregar al final del archivo (después de "Chequeo antes de escribir"):

```markdown

# Impacto de la transferencia de codigo fuente

Si detectas que el RFP exige transferencia de codigo fuente + IP al cliente al finalizar:

- Setear `transferencia_codigo_fuente: true`.
- Aumentar en 10-15% las horas de tareas relacionadas con:
  - Documentacion tecnica (API, arquitectura, base de datos).
  - Handover formal y sesiones de traspaso.
  - Capacitacion del equipo tecnico del cliente.
- Explicitar en `supuestos` (visibles al partner) la condicion de transferencia y su impacto.
```

- [ ] **Step 2: Commit**

```bash
git add .claude/agents/estimador-klg.md
git commit -m "feat: subagent con schema v4, OCR-reading y deteccion de vigencia/convenio/transferencia"
```

---

### Task 11: OpenSpec change proposal

**Files:**
- Create: `openspec/changes/ronda-4-multi-moneda-ocr-filtrado/proposal.md`

**Interfaces:**
- Consumes: nada.
- Produces: documentación de la Ronda 4 versionada en openspec.

- [ ] **Step 1: Crear `openspec/changes/ronda-4-multi-moneda-ocr-filtrado/proposal.md`**

```markdown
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
```

- [ ] **Step 2: Commit**

```bash
git add openspec/changes/ronda-4-multi-moneda-ocr-filtrado/proposal.md
git commit -m "docs: openspec change proposal para ronda 4"
```

---

### Task 12: Verificación end-to-end con licitación real

**Files:**
- N/A (solo verifica el pipeline; genera `estimaciones/<real>/`)

**Interfaces:**
- Consumes: todo el pipeline actualizado (Tasks 1-11).
- Produces: una estimación real procesada exitosamente, con nuevos campos poblados.

- [ ] **Step 1: Elegir una licitación para probar**

Recomendación: **Torres del Paine** (`inbox/municipalidad-torres-del-paine/plataforma-gestion-municipal/`) porque:
- Es CLP (ejercita el nuevo camino de conversión).
- Presupuesto muy chico ($30M CLP) — debería dispararse el sanity warning.

- [ ] **Step 2: Refrescar el cache FX del día**

```bash
.venv/Scripts/python.exe -m scripts.fetch_fx --hoy 2026-07-24
```

Expected: JSON con FX del día en `catalogo/fx-cache.json`. Si mindicador.cl está intermitente, popular el cache manualmente.

- [ ] **Step 3: Ejecutar el pipeline sobre Torres del Paine**

```bash
.venv/Scripts/python.exe -m scripts.parse_docs "inbox/municipalidad-torres-del-paine/plataforma-gestion-municipal" --cliente municipalidad-torres-del-paine --slug plataforma-gestion-municipal --hoy 2026-07-24
```

Expected: los archivos legibles se procesan; la salida indica cuál se omitió por redundancia (si aplica).

- [ ] **Step 4: Preparar contexto**

```bash
.venv/Scripts/python.exe -m scripts.prepare_context "estimaciones/municipalidad-torres-del-paine/2026-07-24-plataforma-gestion-municipal" --hoy 2026-07-24
```

Expected: `contexto.md` con la tabla "Rol de documentos" y la sección "Normativa chilena aplicable" (por detección heurística de UF/CLP).

- [ ] **Step 5: Invocar subagent estimador-klg**

Desde el chat de Claude Code:

> Estima esta licitación. Carpeta: `estimaciones/municipalidad-torres-del-paine/2026-07-24-plataforma-gestion-municipal`.

Verificar que el subagent:
- Detecta `moneda_original: "CLP"`.
- Setea `precio_total_pliego: 30000000` (CLP 30M del pliego).
- Setea `vigencia: { meses_desarrollo: 24 }`.
- Escribe `schema_version: 4`.
- Si el RFP menciona transferencia código fuente, setea `transferencia_codigo_fuente: true`.

- [ ] **Step 6: Renderizar entregables**

```bash
.venv/Scripts/python.exe -m scripts.render_outputs "estimaciones/municipalidad-torres-del-paine/2026-07-24-plataforma-gestion-municipal" --hoy 2026-07-24
```

Expected: se generan `estimacion-externa.md` y `estimacion-interna.md`. El interno debe mostrar:
- Fila `Monto en CLP (a TC oficial ...)`.
- Sección "Vigencia" con los meses de desarrollo.
- Bloque de sanity warning si el rate implícito queda debajo del costo (probable con presupuesto tan chico).
- Sección "Transferencia código fuente / IP" si el subagent lo detectó.

- [ ] **Step 7: Correr suite completa como sanity final**

```bash
.venv/Scripts/python.exe -m pytest --cov=scripts/lib --cov-fail-under=80
```

Expected: PASS, coverage ≥ 80%. Sin regresiones.

- [ ] **Step 8: Commit de los outputs generados**

```bash
git add estimaciones/municipalidad-torres-del-paine/
git commit -m "feat: verificacion end-to-end de ronda 4 con licitacion torres-del-paine"
```

---

## Self-Review

**Spec coverage:**

| Spec sec. | Requisito | Task(s) |
|-----------|-----------|---------|
| 2 (In-scope) | Agregar CLP al enum | 1 |
| 2 | OCR por render + visión | 3, 4, 6, 10 |
| 2 | Filtrado automático por regex | 5, 6 |
| 2 | Priorización legible/escaneado | 5, 6 |
| 2 | Sanity check de rate implícito | 2 |
| 2 | Vigencia estructurada | 1, 8 |
| 2 | Campo convenio_marco | 1, 10 |
| 2 | Flag transferencia_codigo_fuente | 1, 8, 10 |
| 2 | Frontmatter YAML por rol | 6, 7 |
| 2 | catalogo/normativa-chilena.md | 9, 7 |
| 2 | Update ajustes-por-cliente.md | 9 |
| 2 | Coverage ≥ 80% en scripts/lib/ | 2, 6, 8 |
| 3 (Arquitectura) | Sanity dentro de calcular_viabilidad_reserva | 2 |
| 3 | Prepare context lee frontmatter | 7 |
| 3 | Carga condicional normativa chilena | 7 |
| 5 (Errores) | Aborto explícito por capa | 3, 4, 6 |
| 6 (Testing) | Nuevos tests + coverage | 1-8 |
| 7 (Migration) | Backwards compat con v3 | 1 (test explícito), 12 |
| 9 (Listo) | End-to-end verification | 12 |

**Placeholder scan:** revisado — no hay TBD/TODO. Los `<...>` en el JSON del subagent (Task 10) son placeholders del schema mismo (parte del prompt), no del plan.

**Type consistency:** las firmas de `calcular_viabilidad_reserva` (nueva firma con `horas_bajo`), `render_scanned_pdf`, `clasificar_rol`, `detectar_redundantes`, `SCANNED_PDF_MARKER` son coherentes entre tasks. Los helpers `_frontmatter` y las modificaciones a `parse_docs.py` matchean los tests.

---

## Execution Handoff

Plan completo guardado en `docs/superpowers/plans/2026-07-24-ronda-4-multi-moneda-ocr-filtrado.md`.

Dos opciones de ejecución:

**1. Subagent-Driven (recomendada)** — Despacho un subagent fresco por tarea, reviso entre tareas.

**2. Inline Execution** — Ejecuto las tareas en esta misma sesión con checkpoints por batch.

¿Con cuál arrancamos?
