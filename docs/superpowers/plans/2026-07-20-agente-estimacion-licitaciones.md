# Agente de Estimación de Licitaciones — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Construir un agente asistido por scripts que estime esfuerzo de licitaciones de software, produzca dos entregables (externo para partner + interno para KLG) y aprenda de correcciones humanas, operado desde el chat de Claude Code.

**Architecture:** Pipeline híbrido en tres capas — (1) scripts Python determinísticos para parseo/FX/cálculos/render, (2) subagent Claude para comprensión del RFP y estimación cualitativa (produce JSON, no MD), (3) usuario vía slash-commands. El LLM nunca hace aritmética final.

**Tech Stack:** Python 3.11+, Pydantic v2, pdfplumber, python-docx, openpyxl, Jinja2, PyYAML, requests, pytest. Claude Code para agent + commands. Git para historial.

## Global Constraints

- Python 3.11+ (declarado en `.python-version` y `pyproject.toml`).
- UTF-8, line-ending LF en todos los archivos escritos.
- Rate KLG al partner: USD 20/h. Costo interno KLG: USD 13/h. Rate único (no diferenciado por perfil).
- Convenciones de commit sin prefijo de ticket (`type: descripción` en español). Tipos válidos: `feat`, `fix`, `refactor`, `docs`, `test`, `chore`, `perf`, `ci`. **Nunca** incluir bloque `Co-Authored-By`.
- Frontera dura: el LLM produce **solo** horas por tarea; totales/USD/conversiones los calcula `scripts/lib/pricing.py`.
- Coverage target: ≥ 80 % en `scripts/lib/`. Verificado con `pytest --cov=scripts/lib --cov-fail-under=80`.
- Todos los scripts imprimen a stdout mensajes en español; abortan con `sys.exit(1)` en caso de error (nunca outputs parciales).
- `inbox/` va en `.gitignore`. `estimaciones/` se versiona.
- No usar `--no-verify` en commits.
- Este repo no tiene ruta `/modules`; la restricción global sobre `/modules` no aplica.

---

### Task 1: Scaffold del proyecto

**Files:**
- Create: `pyproject.toml`
- Create: `.python-version`
- Create: `.gitignore`
- Create: `README.md` (stub que se completa en Task 17)
- Create: `inbox/.gitkeep`
- Create: `estimaciones/.gitkeep`
- Create: `catalogo/.gitkeep`
- Create: `templates/.gitkeep`
- Create: `scripts/__init__.py`
- Create: `scripts/lib/__init__.py`
- Create: `tests/__init__.py`
- Create: `tests/fixtures/.gitkeep`

**Interfaces:**
- Consumes: nada.
- Produces: proyecto instalable con `pip install -e .[dev]`, deps disponibles para tasks siguientes.

- [ ] **Step 1: Crear `pyproject.toml`**

```toml
[project]
name = "cotizaciones-klg"
version = "0.1.0"
description = "Agente de estimacion de licitaciones de software - KLG S.A."
readme = "README.md"
requires-python = ">=3.11"
authors = [{name = "Martin Galara", email = "martin.galara@klgsa.com"}]
dependencies = [
    "pdfplumber>=0.11.0",
    "python-docx>=1.1.0",
    "openpyxl>=3.1.0",
    "jinja2>=3.1.0",
    "pyyaml>=6.0",
    "requests>=2.31.0",
    "pydantic>=2.6.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.0.0",
    "pytest-cov>=4.1.0",
    "pytest-mock>=3.12.0",
    "reportlab>=4.0.0",
]

[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[tool.setuptools.packages.find]
include = ["scripts*"]

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-v --cov=scripts/lib --cov-report=term-missing"

[tool.coverage.run]
source = ["scripts/lib"]
omit = ["scripts/lib/__init__.py"]
```

- [ ] **Step 2: Crear `.python-version`**

Contenido único:
```
3.11
```

- [ ] **Step 3: Crear `.gitignore`**

```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.egg-info/
.pytest_cache/
.coverage
htmlcov/
.venv/
venv/

# IDE
.vscode/
.idea/
*.swp

# OS
.DS_Store
Thumbs.db

# Proyecto
inbox/
!inbox/.gitkeep
catalogo/fx-cache.json
```

- [ ] **Step 4: Crear estructura de carpetas con `.gitkeep`**

```bash
mkdir -p inbox estimaciones catalogo templates scripts/lib tests/fixtures
touch inbox/.gitkeep estimaciones/.gitkeep catalogo/.gitkeep templates/.gitkeep tests/fixtures/.gitkeep
touch scripts/__init__.py scripts/lib/__init__.py tests/__init__.py
```

- [ ] **Step 5: Crear `README.md` stub**

```markdown
# cotizaciones-klg

Agente de estimacion de licitaciones de software para KLG S.A.

Documentacion completa en README pendiente (ver Task 17 del plan).

## Instalacion rapida

```bash
python -m venv .venv
.venv\Scripts\activate  # Windows PowerShell
pip install -e ".[dev]"
```
```

- [ ] **Step 6: Verificar que instala**

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
pytest --version
```
Expected: pytest muestra su versión sin errores; `pip install` termina sin fallos.

- [ ] **Step 7: Commit**

```bash
git add pyproject.toml .python-version .gitignore README.md inbox/.gitkeep estimaciones/.gitkeep catalogo/.gitkeep templates/.gitkeep scripts/__init__.py scripts/lib/__init__.py tests/__init__.py tests/fixtures/.gitkeep
git commit -m "chore: scaffold inicial del proyecto (pyproject, gitignore, estructura de carpetas)"
```

---

### Task 2: Config YAML + schema Pydantic

**Files:**
- Create: `catalogo/config.yaml`
- Create: `scripts/lib/schema.py`
- Create: `tests/test_schema.py`

**Interfaces:**
- Consumes: nada (primer módulo lib).
- Produces:
  - `Config` (Pydantic model) — parámetros de negocio con campos: `rate_klg_usd: float`, `costo_klg_usd: float`, `margen_partner_sugerido: list[float]` (ej: `[0.15, 0.20, 0.25]`), `viabilidad_margen_min: float`, `endpoints: dict[str, str]`.
  - `AgentOutput` (Pydantic model) — schema completo del `agent-output.json`.
  - `load_config(path: Path) -> Config` — helper de carga.
  - `parse_agent_output(raw: str | dict) -> AgentOutput` — con validación estricta.

- [ ] **Step 1: Crear `catalogo/config.yaml`**

```yaml
# Parametros de negocio KLG
rate_klg_usd: 20.0
costo_klg_usd: 13.0

# Margenes sugeridos al partner (%) — se muestran los tres en el output interno
margen_partner_sugerido: [0.15, 0.20, 0.25]

# Margen minimo (rate - costo) / rate para considerar la licitacion viable
viabilidad_margen_min: 0.25

# Endpoints de FX
endpoints:
  ars_dolarapi: "https://dolarapi.com/v1/dolares"
  uf_mindicador: "https://mindicador.cl/api/uf"

# Antiguedad maxima aceptable del cache FX (dias)
fx_cache_max_days: 7

# Version del schema del agent-output (para migraciones futuras)
schema_version: 1
```

- [ ] **Step 2: Escribir tests fallando `tests/test_schema.py`**

```python
from pathlib import Path
import pytest
from pydantic import ValidationError

from scripts.lib.schema import (
    load_config,
    parse_agent_output,
    Config,
    AgentOutput,
    Modulo,
    Tarea,
    Viabilidad,
)


def test_load_config_reads_yaml(tmp_path):
    cfg_file = tmp_path / "config.yaml"
    cfg_file.write_text(
        "rate_klg_usd: 20.0\n"
        "costo_klg_usd: 13.0\n"
        "margen_partner_sugerido: [0.15, 0.20, 0.25]\n"
        "viabilidad_margen_min: 0.25\n"
        "endpoints:\n"
        "  ars_dolarapi: 'https://dolarapi.com/v1/dolares'\n"
        "  uf_mindicador: 'https://mindicador.cl/api/uf'\n"
        "fx_cache_max_days: 7\n"
        "schema_version: 1\n",
        encoding="utf-8",
    )
    cfg = load_config(cfg_file)
    assert cfg.rate_klg_usd == 20.0
    assert cfg.costo_klg_usd == 13.0
    assert cfg.margen_partner_sugerido == [0.15, 0.20, 0.25]
    assert cfg.viabilidad_margen_min == 0.25
    assert cfg.fx_cache_max_days == 7


def test_load_config_missing_field_fails(tmp_path):
    cfg_file = tmp_path / "config.yaml"
    cfg_file.write_text("rate_klg_usd: 20.0\n", encoding="utf-8")
    with pytest.raises(ValidationError):
        load_config(cfg_file)


def test_parse_agent_output_minimal_valid():
    raw = {
        "schema_version": 1,
        "cliente": "acme",
        "moneda_original": "USD",
        "resumen_ejecutivo": "Portal de clientes con auth y dashboards.",
        "modulos": [
            {
                "nombre": "Auth",
                "tareas": [
                    {
                        "desc": "Login SSO",
                        "perfil": "backend-sr",
                        "horas_bajo": 24,
                        "horas_alto": 40,
                        "ai_agilizable_pct": 30,
                        "ai_notas": "boilerplate",
                    }
                ],
            }
        ],
        "supuestos": ["Se asume OAuth existente"],
        "riesgos": ["Integracion con AD legacy"],
        "viabilidad": {
            "veredicto": "viable",
            "razones": "Modulos estandar",
            "sugerencias": "",
        },
    }
    out = parse_agent_output(raw)
    assert out.cliente == "acme"
    assert out.moneda_original == "USD"
    assert len(out.modulos) == 1
    assert out.modulos[0].tareas[0].horas_bajo == 24
    assert out.viabilidad.veredicto == "viable"


def test_parse_agent_output_bajo_mayor_que_alto_falla():
    raw_dict = {
        "schema_version": 1,
        "cliente": "acme",
        "moneda_original": "USD",
        "resumen_ejecutivo": "x",
        "modulos": [
            {
                "nombre": "M1",
                "tareas": [
                    {
                        "desc": "t",
                        "perfil": "backend-sr",
                        "horas_bajo": 50,
                        "horas_alto": 40,
                        "ai_agilizable_pct": 0,
                        "ai_notas": "",
                    }
                ],
            }
        ],
        "supuestos": [],
        "riesgos": [],
        "viabilidad": {"veredicto": "viable", "razones": "", "sugerencias": ""},
    }
    with pytest.raises(ValidationError):
        parse_agent_output(raw_dict)


def test_parse_agent_output_veredicto_invalido_falla():
    raw_dict = {
        "schema_version": 1,
        "cliente": "acme",
        "moneda_original": "USD",
        "resumen_ejecutivo": "x",
        "modulos": [
            {
                "nombre": "M1",
                "tareas": [
                    {
                        "desc": "t",
                        "perfil": "backend-sr",
                        "horas_bajo": 10,
                        "horas_alto": 20,
                        "ai_agilizable_pct": 0,
                        "ai_notas": "",
                    }
                ],
            }
        ],
        "supuestos": [],
        "riesgos": [],
        "viabilidad": {"veredicto": "quiza", "razones": "", "sugerencias": ""},
    }
    with pytest.raises(ValidationError):
        parse_agent_output(raw_dict)


def test_parse_agent_output_moneda_invalida_falla():
    raw_dict = {
        "schema_version": 1,
        "cliente": "acme",
        "moneda_original": "EUR",
        "resumen_ejecutivo": "x",
        "modulos": [
            {
                "nombre": "M1",
                "tareas": [
                    {
                        "desc": "t",
                        "perfil": "backend-sr",
                        "horas_bajo": 10,
                        "horas_alto": 20,
                        "ai_agilizable_pct": 0,
                        "ai_notas": "",
                    }
                ],
            }
        ],
        "supuestos": [],
        "riesgos": [],
        "viabilidad": {"veredicto": "viable", "razones": "", "sugerencias": ""},
    }
    with pytest.raises(ValidationError):
        parse_agent_output(raw_dict)


def test_parse_agent_output_ai_pct_fuera_de_rango_falla():
    raw_dict = {
        "schema_version": 1,
        "cliente": "acme",
        "moneda_original": "USD",
        "resumen_ejecutivo": "x",
        "modulos": [
            {
                "nombre": "M1",
                "tareas": [
                    {
                        "desc": "t",
                        "perfil": "backend-sr",
                        "horas_bajo": 10,
                        "horas_alto": 20,
                        "ai_agilizable_pct": 150,
                        "ai_notas": "",
                    }
                ],
            }
        ],
        "supuestos": [],
        "riesgos": [],
        "viabilidad": {"veredicto": "viable", "razones": "", "sugerencias": ""},
    }
    with pytest.raises(ValidationError):
        parse_agent_output(raw_dict)
```

- [ ] **Step 3: Correr tests para verificar que fallan**

```bash
pytest tests/test_schema.py -v
```
Expected: FAIL con `ModuleNotFoundError: No module named 'scripts.lib.schema'`.

- [ ] **Step 4: Implementar `scripts/lib/schema.py`**

```python
"""Modelos Pydantic para configuracion y agent-output.json."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, Field, model_validator


class Config(BaseModel):
    rate_klg_usd: float = Field(gt=0)
    costo_klg_usd: float = Field(gt=0)
    margen_partner_sugerido: list[float] = Field(min_length=1)
    viabilidad_margen_min: float = Field(ge=0, le=1)
    endpoints: dict[str, str]
    fx_cache_max_days: int = Field(ge=1)
    schema_version: int = Field(ge=1)


class Tarea(BaseModel):
    desc: str = Field(min_length=1)
    perfil: str = Field(min_length=1)
    horas_bajo: float = Field(gt=0)
    horas_alto: float = Field(gt=0)
    ai_agilizable_pct: float = Field(ge=0, le=100)
    ai_notas: str = ""

    @model_validator(mode="after")
    def _bajo_menor_o_igual_alto(self) -> "Tarea":
        if self.horas_bajo > self.horas_alto:
            raise ValueError(
                f"horas_bajo ({self.horas_bajo}) no puede ser mayor que horas_alto ({self.horas_alto})"
            )
        return self


class Modulo(BaseModel):
    nombre: str = Field(min_length=1)
    tareas: list[Tarea] = Field(min_length=1)


class Viabilidad(BaseModel):
    veredicto: Literal["viable", "ajustado", "no-viable"]
    razones: str = ""
    sugerencias: str = ""


class AgentOutput(BaseModel):
    schema_version: int = Field(ge=1)
    cliente: str = Field(min_length=1)
    moneda_original: Literal["USD", "ARS", "UF"]
    resumen_ejecutivo: str = Field(min_length=1)
    modulos: list[Modulo] = Field(min_length=1)
    supuestos: list[str] = []
    riesgos: list[str] = []
    viabilidad: Viabilidad


def load_config(path: Path) -> Config:
    with path.open(encoding="utf-8") as fh:
        raw = yaml.safe_load(fh)
    return Config.model_validate(raw)


def parse_agent_output(raw: str | dict) -> AgentOutput:
    if isinstance(raw, str):
        raw = json.loads(raw)
    return AgentOutput.model_validate(raw)
```

- [ ] **Step 5: Correr tests para verificar que pasan**

```bash
pytest tests/test_schema.py -v
```
Expected: PASS (7 tests).

- [ ] **Step 6: Commit**

```bash
git add catalogo/config.yaml scripts/lib/schema.py tests/test_schema.py
git commit -m "feat: config YAML y schema Pydantic de agent-output"
```

---

### Task 3: Pricing library

**Files:**
- Create: `scripts/lib/pricing.py`
- Create: `tests/test_pricing.py`

**Interfaces:**
- Consumes: `AgentOutput`, `Config` de Task 2.
- Produces:
  - `TotalesModulo` dataclass con: `nombre: str`, `horas_bajo: float`, `horas_alto: float`, `horas_con_ia_bajo: float`, `horas_con_ia_alto: float`.
  - `Totales` dataclass con: `por_modulo: list[TotalesModulo]`, `horas_bajo`, `horas_alto`, `horas_con_ia_bajo`, `horas_con_ia_alto`, `usd_klg_bajo`, `usd_klg_alto`, `costo_bajo`, `costo_alto`, `viabilidad_numerica: str`, `sugerencias_partner: list[SugerenciaPartner]`.
  - `SugerenciaPartner` con: `margen_pct: float`, `usd_final_bajo: float`, `usd_final_alto: float`.
  - `calcular_totales(output: AgentOutput, config: Config) -> Totales`.
  - `convertir_a_moneda_original(usd: float, moneda: str, fx: FxSnapshot) -> float` — donde `FxSnapshot` es un modelo simple que Task 4 formaliza; para Task 3 se define su interface como un `dataclass` en `pricing.py` que Task 4 va a re-exportar. Fields: `ars_blue: float | None`, `ars_oficial: float | None`, `uf_clp: float | None`, `usd_clp: float | None`, `fecha: str`, `stale_days: int`.

- [ ] **Step 1: Escribir tests fallando `tests/test_pricing.py`**

```python
import pytest

from scripts.lib.pricing import (
    calcular_totales,
    convertir_a_moneda_original,
    FxSnapshot,
    TotalesModulo,
)
from scripts.lib.schema import (
    AgentOutput,
    Config,
    Modulo,
    Tarea,
    Viabilidad,
)


def _cfg():
    return Config(
        rate_klg_usd=20.0,
        costo_klg_usd=13.0,
        margen_partner_sugerido=[0.15, 0.20, 0.25],
        viabilidad_margen_min=0.25,
        endpoints={"ars_dolarapi": "x", "uf_mindicador": "y"},
        fx_cache_max_days=7,
        schema_version=1,
    )


def _output_dos_modulos():
    return AgentOutput(
        schema_version=1,
        cliente="acme",
        moneda_original="USD",
        resumen_ejecutivo="test",
        modulos=[
            Modulo(
                nombre="M1",
                tareas=[
                    Tarea(desc="t1", perfil="backend-sr", horas_bajo=10, horas_alto=20, ai_agilizable_pct=50, ai_notas=""),
                    Tarea(desc="t2", perfil="frontend-ssr", horas_bajo=20, horas_alto=40, ai_agilizable_pct=0, ai_notas=""),
                ],
            ),
            Modulo(
                nombre="M2",
                tareas=[
                    Tarea(desc="t3", perfil="qa", horas_bajo=8, horas_alto=16, ai_agilizable_pct=25, ai_notas=""),
                ],
            ),
        ],
        supuestos=[],
        riesgos=[],
        viabilidad=Viabilidad(veredicto="viable", razones="", sugerencias=""),
    )


def test_totales_por_modulo_suma_horas():
    totales = calcular_totales(_output_dos_modulos(), _cfg())
    m1 = totales.por_modulo[0]
    assert m1.nombre == "M1"
    assert m1.horas_bajo == 30
    assert m1.horas_alto == 60


def test_totales_globales_suman_todos_los_modulos():
    totales = calcular_totales(_output_dos_modulos(), _cfg())
    assert totales.horas_bajo == 38
    assert totales.horas_alto == 76


def test_horas_con_ia_aplican_pct_por_tarea():
    totales = calcular_totales(_output_dos_modulos(), _cfg())
    # M1 t1: 10*(1-0.5)=5 / 20*(1-0.5)=10
    # M1 t2: 20*1=20 / 40*1=40
    # M2 t3: 8*(1-0.25)=6 / 16*(1-0.25)=12
    assert totales.horas_con_ia_bajo == 31
    assert totales.horas_con_ia_alto == 62


def test_usd_klg_es_horas_por_rate():
    totales = calcular_totales(_output_dos_modulos(), _cfg())
    assert totales.usd_klg_bajo == 38 * 20
    assert totales.usd_klg_alto == 76 * 20


def test_costo_interno_es_horas_por_costo():
    totales = calcular_totales(_output_dos_modulos(), _cfg())
    assert totales.costo_bajo == 38 * 13
    assert totales.costo_alto == 76 * 13


def test_sugerencias_partner_aplica_cada_margen():
    totales = calcular_totales(_output_dos_modulos(), _cfg())
    assert len(totales.sugerencias_partner) == 3
    s15 = totales.sugerencias_partner[0]
    assert s15.margen_pct == 0.15
    assert s15.usd_final_bajo == pytest.approx(38 * 20 * 1.15)
    assert s15.usd_final_alto == pytest.approx(76 * 20 * 1.15)


def test_viabilidad_numerica_viable_cuando_margen_supera_minimo():
    totales = calcular_totales(_output_dos_modulos(), _cfg())
    # margen real = (20-13)/20 = 0.35 >= 0.25 => viable
    assert totales.viabilidad_numerica == "viable"


def test_viabilidad_numerica_no_viable_cuando_costo_supera_rate():
    cfg = _cfg().model_copy(update={"costo_klg_usd": 18.0, "viabilidad_margen_min": 0.25})
    totales = calcular_totales(_output_dos_modulos(), cfg)
    # margen = (20-18)/20 = 0.10 < 0.25
    assert totales.viabilidad_numerica == "no-viable"


def test_convertir_a_ars_multiplica_por_blue():
    fx = FxSnapshot(ars_blue=1200.0, ars_oficial=900.0, uf_clp=None, usd_clp=None, fecha="2026-07-20", stale_days=0)
    assert convertir_a_moneda_original(100.0, "ARS", fx) == pytest.approx(120000.0)


def test_convertir_a_uf_usa_usd_clp_dividido_uf_clp():
    fx = FxSnapshot(ars_blue=None, ars_oficial=None, uf_clp=37000.0, usd_clp=950.0, fecha="2026-07-20", stale_days=0)
    # 100 USD * 950 CLP/USD / 37000 CLP/UF = 2.5675...
    assert convertir_a_moneda_original(100.0, "UF", fx) == pytest.approx(100 * 950 / 37000)


def test_convertir_usd_a_usd_devuelve_mismo_valor():
    fx = FxSnapshot(ars_blue=None, ars_oficial=None, uf_clp=None, usd_clp=None, fecha="2026-07-20", stale_days=0)
    assert convertir_a_moneda_original(100.0, "USD", fx) == 100.0


def test_convertir_ars_sin_fx_falla():
    fx = FxSnapshot(ars_blue=None, ars_oficial=None, uf_clp=None, usd_clp=None, fecha="2026-07-20", stale_days=0)
    with pytest.raises(ValueError):
        convertir_a_moneda_original(100.0, "ARS", fx)


def test_convertir_uf_falta_usd_clp_falla():
    fx = FxSnapshot(ars_blue=None, ars_oficial=None, uf_clp=37000.0, usd_clp=None, fecha="2026-07-20", stale_days=0)
    with pytest.raises(ValueError):
        convertir_a_moneda_original(100.0, "UF", fx)
```

- [ ] **Step 2: Correr tests para verificar que fallan**

```bash
pytest tests/test_pricing.py -v
```
Expected: FAIL con `ModuleNotFoundError`.

- [ ] **Step 3: Implementar `scripts/lib/pricing.py`**

```python
"""Calculos deterministicos: totales, conversion de moneda, viabilidad."""
from __future__ import annotations

from dataclasses import dataclass, field

from scripts.lib.schema import AgentOutput, Config


@dataclass
class FxSnapshot:
    """Snapshot de tipos de cambio consumido por pricing."""
    ars_blue: float | None
    ars_oficial: float | None
    uf_clp: float | None
    usd_clp: float | None
    fecha: str
    stale_days: int


@dataclass
class TotalesModulo:
    nombre: str
    horas_bajo: float
    horas_alto: float
    horas_con_ia_bajo: float
    horas_con_ia_alto: float


@dataclass
class SugerenciaPartner:
    margen_pct: float
    usd_final_bajo: float
    usd_final_alto: float


@dataclass
class Totales:
    por_modulo: list[TotalesModulo]
    horas_bajo: float
    horas_alto: float
    horas_con_ia_bajo: float
    horas_con_ia_alto: float
    usd_klg_bajo: float
    usd_klg_alto: float
    costo_bajo: float
    costo_alto: float
    viabilidad_numerica: str  # "viable" | "no-viable"
    sugerencias_partner: list[SugerenciaPartner] = field(default_factory=list)


def _horas_con_ia(horas: float, pct: float) -> float:
    return horas * (1 - pct / 100)


def calcular_totales(output: AgentOutput, config: Config) -> Totales:
    por_modulo: list[TotalesModulo] = []
    horas_bajo_total = 0.0
    horas_alto_total = 0.0
    horas_ia_bajo_total = 0.0
    horas_ia_alto_total = 0.0

    for modulo in output.modulos:
        m_bajo = sum(t.horas_bajo for t in modulo.tareas)
        m_alto = sum(t.horas_alto for t in modulo.tareas)
        m_ia_bajo = sum(_horas_con_ia(t.horas_bajo, t.ai_agilizable_pct) for t in modulo.tareas)
        m_ia_alto = sum(_horas_con_ia(t.horas_alto, t.ai_agilizable_pct) for t in modulo.tareas)
        por_modulo.append(TotalesModulo(
            nombre=modulo.nombre,
            horas_bajo=m_bajo,
            horas_alto=m_alto,
            horas_con_ia_bajo=m_ia_bajo,
            horas_con_ia_alto=m_ia_alto,
        ))
        horas_bajo_total += m_bajo
        horas_alto_total += m_alto
        horas_ia_bajo_total += m_ia_bajo
        horas_ia_alto_total += m_ia_alto

    usd_klg_bajo = horas_bajo_total * config.rate_klg_usd
    usd_klg_alto = horas_alto_total * config.rate_klg_usd
    costo_bajo = horas_bajo_total * config.costo_klg_usd
    costo_alto = horas_alto_total * config.costo_klg_usd

    margen_real = (config.rate_klg_usd - config.costo_klg_usd) / config.rate_klg_usd
    viabilidad_num = "viable" if margen_real >= config.viabilidad_margen_min else "no-viable"

    sugerencias = [
        SugerenciaPartner(
            margen_pct=m,
            usd_final_bajo=usd_klg_bajo * (1 + m),
            usd_final_alto=usd_klg_alto * (1 + m),
        )
        for m in config.margen_partner_sugerido
    ]

    return Totales(
        por_modulo=por_modulo,
        horas_bajo=horas_bajo_total,
        horas_alto=horas_alto_total,
        horas_con_ia_bajo=horas_ia_bajo_total,
        horas_con_ia_alto=horas_ia_alto_total,
        usd_klg_bajo=usd_klg_bajo,
        usd_klg_alto=usd_klg_alto,
        costo_bajo=costo_bajo,
        costo_alto=costo_alto,
        viabilidad_numerica=viabilidad_num,
        sugerencias_partner=sugerencias,
    )


def convertir_a_moneda_original(usd: float, moneda: str, fx: FxSnapshot) -> float:
    if moneda == "USD":
        return usd
    if moneda == "ARS":
        if fx.ars_blue is None:
            raise ValueError("FX ARS blue no disponible para conversion")
        return usd * fx.ars_blue
    if moneda == "UF":
        if fx.usd_clp is None or fx.uf_clp is None:
            raise ValueError("FX UF/CLP incompleto para conversion (requiere usd_clp y uf_clp)")
        return usd * fx.usd_clp / fx.uf_clp
    raise ValueError(f"Moneda no soportada: {moneda}")
```

- [ ] **Step 4: Correr tests para verificar que pasan**

```bash
pytest tests/test_pricing.py -v
```
Expected: PASS (13 tests).

- [ ] **Step 5: Commit**

```bash
git add scripts/lib/pricing.py tests/test_pricing.py
git commit -m "feat: libreria de pricing (totales, conversion, viabilidad)"
```

---

### Task 4: FX library

**Files:**
- Create: `scripts/lib/fx.py`
- Create: `tests/test_fx.py`

**Interfaces:**
- Consumes: `FxSnapshot` de Task 3, `Config` de Task 2.
- Produces:
  - `fetch_fx_snapshot(config: Config, cache_path: Path, today: str, http_get: Callable | None = None) -> FxSnapshot`.
  - `load_cached_fx(cache_path: Path) -> dict | None`.
  - `save_cached_fx(cache_path: Path, snapshot: FxSnapshot) -> None`.
  - Estructura del cache JSON: `{"fecha": "YYYY-MM-DD", "ars_blue": float, "ars_oficial": float, "uf_clp": float, "usd_clp": float}`.
  - Fecha (`today`) es inyectable para evitar `datetime.now()` en tests.
  - `http_get(url) -> dict` es inyectable — por default llama a `requests.get(url).json()`.

- [ ] **Step 1: Escribir tests fallando `tests/test_fx.py`**

```python
import json
from pathlib import Path

import pytest

from scripts.lib.fx import fetch_fx_snapshot, load_cached_fx, save_cached_fx
from scripts.lib.pricing import FxSnapshot
from scripts.lib.schema import Config


def _cfg():
    return Config(
        rate_klg_usd=20.0,
        costo_klg_usd=13.0,
        margen_partner_sugerido=[0.15, 0.20, 0.25],
        viabilidad_margen_min=0.25,
        endpoints={
            "ars_dolarapi": "https://dolarapi.com/v1/dolares",
            "uf_mindicador": "https://mindicador.cl/api/uf",
        },
        fx_cache_max_days=7,
        schema_version=1,
    )


def _fake_http_ok(url: str):
    if "dolarapi" in url:
        return [
            {"casa": "oficial", "venta": 900.0},
            {"casa": "blue", "venta": 1200.0},
        ]
    if "mindicador" in url and "/uf" in url:
        return {
            "serie": [{"fecha": "2026-07-20T03:00:00.000Z", "valor": 37000.0}],
        }
    if "mindicador" in url and "/dolar" in url:
        return {"serie": [{"valor": 950.0}]}
    raise AssertionError(f"URL inesperada: {url}")


def _fake_http_dolar_falla(url: str):
    if "dolarapi" in url:
        raise ConnectionError("api caida")
    return _fake_http_ok(url)


def test_fetch_fresh_cachea_snapshot(tmp_path):
    cache = tmp_path / "fx-cache.json"
    fx = fetch_fx_snapshot(_cfg(), cache, today="2026-07-20", http_get=_fake_http_ok)
    assert fx.ars_blue == 1200.0
    assert fx.ars_oficial == 900.0
    assert fx.uf_clp == 37000.0
    assert fx.usd_clp == 950.0
    assert fx.stale_days == 0
    assert fx.fecha == "2026-07-20"
    data = json.loads(cache.read_text(encoding="utf-8"))
    assert data["fecha"] == "2026-07-20"
    assert data["ars_blue"] == 1200.0


def test_fetch_reusa_cache_mismo_dia_completo(tmp_path):
    cache = tmp_path / "fx-cache.json"
    save_cached_fx(cache, FxSnapshot(
        ars_blue=1000.0, ars_oficial=800.0, uf_clp=36000.0, usd_clp=950.0,
        fecha="2026-07-20", stale_days=0,
    ))
    hits: list[str] = []
    def spy(url):
        hits.append(url)
        return _fake_http_ok(url)
    fx = fetch_fx_snapshot(_cfg(), cache, today="2026-07-20", http_get=spy)
    assert hits == []
    assert fx.ars_blue == 1000.0
    assert fx.usd_clp == 950.0


def test_fetch_usa_cache_stale_cuando_api_falla(tmp_path):
    cache = tmp_path / "fx-cache.json"
    save_cached_fx(cache, FxSnapshot(
        ars_blue=1000.0, ars_oficial=800.0, uf_clp=36000.0, usd_clp=950.0,
        fecha="2026-07-15", stale_days=0,
    ))
    fx = fetch_fx_snapshot(_cfg(), cache, today="2026-07-20", http_get=_fake_http_dolar_falla)
    assert fx.ars_blue == 1000.0
    assert fx.stale_days == 5
    assert fx.fecha == "2026-07-15"


def test_fetch_aborta_si_cache_muy_vieja_y_api_falla(tmp_path):
    cache = tmp_path / "fx-cache.json"
    save_cached_fx(cache, FxSnapshot(
        ars_blue=1000.0, ars_oficial=800.0, uf_clp=36000.0, usd_clp=950.0,
        fecha="2026-07-01", stale_days=0,
    ))
    with pytest.raises(RuntimeError, match="FX no disponible"):
        fetch_fx_snapshot(_cfg(), cache, today="2026-07-20", http_get=_fake_http_dolar_falla)


def test_fetch_sin_cache_y_api_falla_aborta(tmp_path):
    cache = tmp_path / "fx-cache.json"
    with pytest.raises(RuntimeError, match="FX no disponible"):
        fetch_fx_snapshot(_cfg(), cache, today="2026-07-20", http_get=_fake_http_dolar_falla)


def test_load_cached_fx_devuelve_none_si_no_existe(tmp_path):
    assert load_cached_fx(tmp_path / "noexiste.json") is None


def test_load_cached_fx_devuelve_dict_si_existe(tmp_path):
    cache = tmp_path / "fx-cache.json"
    cache.write_text('{"fecha":"2026-07-20","ars_blue":1200.0}', encoding="utf-8")
    data = load_cached_fx(cache)
    assert data == {"fecha": "2026-07-20", "ars_blue": 1200.0}
```

- [ ] **Step 2: Correr tests para verificar que fallan**

```bash
pytest tests/test_fx.py -v
```
Expected: FAIL con `ModuleNotFoundError`.

- [ ] **Step 3: Implementar `scripts/lib/fx.py`**

```python
"""Cliente de tipos de cambio con cache diario y fallback."""
from __future__ import annotations

import json
from datetime import date
from pathlib import Path
from typing import Callable

import requests

from scripts.lib.pricing import FxSnapshot
from scripts.lib.schema import Config


def _default_http_get(url: str):
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    return resp.json()


def load_cached_fx(cache_path: Path) -> dict | None:
    if not cache_path.exists():
        return None
    return json.loads(cache_path.read_text(encoding="utf-8"))


def save_cached_fx(cache_path: Path, snapshot: FxSnapshot) -> None:
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    cache_path.write_text(
        json.dumps({
            "fecha": snapshot.fecha,
            "ars_blue": snapshot.ars_blue,
            "ars_oficial": snapshot.ars_oficial,
            "uf_clp": snapshot.uf_clp,
            "usd_clp": snapshot.usd_clp,
        }, indent=2),
        encoding="utf-8",
    )


def _days_between(iso_from: str, iso_to: str) -> int:
    d1 = date.fromisoformat(iso_from)
    d2 = date.fromisoformat(iso_to)
    return (d2 - d1).days


def _fetch_ars(url: str, http_get: Callable) -> tuple[float, float]:
    data = http_get(url)
    blue = next(d["venta"] for d in data if d["casa"] == "blue")
    oficial = next(d["venta"] for d in data if d["casa"] == "oficial")
    return float(blue), float(oficial)


def _fetch_uf(url: str, http_get: Callable) -> float:
    data = http_get(url)
    return float(data["serie"][0]["valor"])


def _fetch_dolar_clp(http_get: Callable) -> float:
    data = http_get("https://mindicador.cl/api/dolar")
    return float(data["serie"][0]["valor"])


def fetch_fx_snapshot(
    config: Config,
    cache_path: Path,
    today: str,
    http_get: Callable | None = None,
) -> FxSnapshot:
    http = http_get or _default_http_get
    cached = load_cached_fx(cache_path)

    if cached and cached.get("fecha") == today and all(
        cached.get(k) is not None for k in ("ars_blue", "ars_oficial", "uf_clp", "usd_clp")
    ):
        return FxSnapshot(
            ars_blue=cached["ars_blue"],
            ars_oficial=cached["ars_oficial"],
            uf_clp=cached["uf_clp"],
            usd_clp=cached["usd_clp"],
            fecha=cached["fecha"],
            stale_days=0,
        )

    try:
        blue, oficial = _fetch_ars(config.endpoints["ars_dolarapi"], http)
        uf_clp = _fetch_uf(config.endpoints["uf_mindicador"], http)
        usd_clp = _fetch_dolar_clp(http)
        snap = FxSnapshot(
            ars_blue=blue,
            ars_oficial=oficial,
            uf_clp=uf_clp,
            usd_clp=usd_clp,
            fecha=today,
            stale_days=0,
        )
        save_cached_fx(cache_path, snap)
        return snap
    except Exception as fresh_err:
        if cached and cached.get("fecha"):
            age = _days_between(cached["fecha"], today)
            if age <= config.fx_cache_max_days:
                return FxSnapshot(
                    ars_blue=cached.get("ars_blue"),
                    ars_oficial=cached.get("ars_oficial"),
                    uf_clp=cached.get("uf_clp"),
                    usd_clp=cached.get("usd_clp"),
                    fecha=cached["fecha"],
                    stale_days=age,
                )
        raise RuntimeError(f"FX no disponible: {fresh_err}") from fresh_err
```

- [ ] **Step 4: Correr tests para verificar que pasan**

```bash
pytest tests/test_fx.py -v
```
Expected: PASS (7 tests).

- [ ] **Step 5: Commit**

```bash
git add scripts/lib/fx.py tests/test_fx.py
git commit -m "feat: cliente FX con cache diario y fallback stale"
```

---

### Task 5: Parsers library

**Files:**
- Create: `scripts/lib/parsers.py`
- Create: `tests/test_parsers.py`
- Create: `tests/fixtures/build_fixtures.py`

**Interfaces:**
- Consumes: nada.
- Produces:
  - `parse_document(path: Path) -> str` — devuelve markdown normalizado.
  - `SUPPORTED_EXTS = {".pdf", ".docx", ".md", ".txt", ".xlsx"}`.
  - Errores: `UnsupportedFormatError`, `EmptyDocumentError`, `CorruptDocumentError`.

- [ ] **Step 1: Crear `tests/fixtures/build_fixtures.py`**

```python
"""Genera fixtures deterministicos para tests de parsers."""
from pathlib import Path

from docx import Document
from openpyxl import Workbook
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4


HERE = Path(__file__).parent


def build_pdf():
    path = HERE / "sample.pdf"
    c = canvas.Canvas(str(path), pagesize=A4)
    c.drawString(100, 800, "Licitacion de prueba")
    c.drawString(100, 780, "Requerimientos generales")
    c.drawString(100, 760, "- Login SSO")
    c.drawString(100, 740, "- Dashboard con graficos")
    c.save()


def build_docx():
    path = HERE / "sample.docx"
    doc = Document()
    doc.add_heading("Licitacion Word", level=1)
    doc.add_paragraph("Descripcion del sistema.")
    doc.add_heading("Modulos", level=2)
    doc.add_paragraph("Auth", style="List Bullet")
    doc.add_paragraph("Reportes", style="List Bullet")
    doc.save(str(path))


def build_xlsx():
    path = HERE / "sample.xlsx"
    wb = Workbook()
    ws = wb.active
    ws.title = "Requerimientos"
    ws.append(["ID", "Requerimiento", "Prioridad"])
    ws.append(["R1", "Login con MFA", "Alta"])
    ws.append(["R2", "Export a CSV", "Media"])
    wb.save(str(path))


def build_md():
    (HERE / "sample.md").write_text(
        "# Licitacion MD\n\n- Punto 1\n- Punto 2\n",
        encoding="utf-8",
    )


def build_txt():
    (HERE / "sample.txt").write_text(
        "Licitacion en texto plano.\nLinea 2.\n",
        encoding="utf-8",
    )


def build_empty_pdf():
    path = HERE / "empty.pdf"
    c = canvas.Canvas(str(path), pagesize=A4)
    c.save()


if __name__ == "__main__":
    build_pdf()
    build_docx()
    build_xlsx()
    build_md()
    build_txt()
    build_empty_pdf()
    print("Fixtures generados en", HERE)
```

- [ ] **Step 2: Correr `build_fixtures.py` para generar los archivos**

```bash
python tests/fixtures/build_fixtures.py
```
Expected: `Fixtures generados en tests\fixtures`. Los archivos `sample.pdf`, `sample.docx`, `sample.xlsx`, `sample.md`, `sample.txt`, `empty.pdf` existen.

- [ ] **Step 3: Escribir tests fallando `tests/test_parsers.py`**

```python
from pathlib import Path

import pytest

from scripts.lib.parsers import (
    parse_document,
    UnsupportedFormatError,
    EmptyDocumentError,
)


FIX = Path(__file__).parent / "fixtures"


def test_parse_md_retorna_contenido_como_esta():
    out = parse_document(FIX / "sample.md")
    assert "Licitacion MD" in out
    assert "Punto 1" in out


def test_parse_txt_encapsula_en_bloque_de_texto():
    out = parse_document(FIX / "sample.txt")
    assert "Licitacion en texto plano." in out
    assert "Linea 2." in out


def test_parse_pdf_extrae_texto():
    out = parse_document(FIX / "sample.pdf")
    assert "Licitacion de prueba" in out
    assert "Login SSO" in out


def test_parse_docx_extrae_headings_y_bullets():
    out = parse_document(FIX / "sample.docx")
    assert "Licitacion Word" in out
    assert "Auth" in out
    assert "Reportes" in out


def test_parse_xlsx_convierte_a_tabla_markdown():
    out = parse_document(FIX / "sample.xlsx")
    assert "Requerimientos" in out
    assert "Login con MFA" in out
    assert "|" in out


def test_parse_pdf_vacio_falla():
    with pytest.raises(EmptyDocumentError):
        parse_document(FIX / "empty.pdf")


def test_parse_extension_no_soportada_falla(tmp_path):
    f = tmp_path / "x.doc"
    f.write_text("x")
    with pytest.raises(UnsupportedFormatError):
        parse_document(f)
```

- [ ] **Step 4: Correr tests para verificar que fallan**

```bash
pytest tests/test_parsers.py -v
```
Expected: FAIL con `ModuleNotFoundError`.

- [ ] **Step 5: Implementar `scripts/lib/parsers.py`**

```python
"""Parseo de documentos PDF, DOCX, MD, TXT, XLSX -> markdown normalizado."""
from __future__ import annotations

from pathlib import Path

import pdfplumber
from docx import Document
from openpyxl import load_workbook


SUPPORTED_EXTS = {".pdf", ".docx", ".md", ".txt", ".xlsx"}


class ParseError(Exception):
    pass


class UnsupportedFormatError(ParseError):
    pass


class EmptyDocumentError(ParseError):
    pass


class CorruptDocumentError(ParseError):
    pass


def parse_document(path: Path) -> str:
    ext = path.suffix.lower()
    if ext not in SUPPORTED_EXTS:
        raise UnsupportedFormatError(
            f"Formato no soportado: {ext}. Soportados: {sorted(SUPPORTED_EXTS)}"
        )
    if ext == ".md":
        return _parse_md(path)
    if ext == ".txt":
        return _parse_txt(path)
    if ext == ".pdf":
        return _parse_pdf(path)
    if ext == ".docx":
        return _parse_docx(path)
    if ext == ".xlsx":
        return _parse_xlsx(path)
    raise UnsupportedFormatError(ext)


def _parse_md(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _parse_txt(path: Path) -> str:
    txt = path.read_text(encoding="utf-8")
    return f"```\n{txt}\n```\n"


def _parse_pdf(path: Path) -> str:
    try:
        with pdfplumber.open(str(path)) as pdf:
            texts = []
            for i, page in enumerate(pdf.pages, start=1):
                t = page.extract_text() or ""
                if t.strip():
                    texts.append(f"## Pagina {i}\n\n{t.strip()}\n")
    except Exception as e:
        raise CorruptDocumentError(f"PDF corrupto: {path.name}: {e}") from e
    if not texts:
        raise EmptyDocumentError(
            f"PDF sin texto: {path.name}. Convertir a texto antes de reintentar (OCR fuera de scope)."
        )
    return "\n".join(texts)


def _parse_docx(path: Path) -> str:
    try:
        doc = Document(str(path))
    except Exception as e:
        raise CorruptDocumentError(f"DOCX corrupto: {path.name}: {e}") from e
    lines: list[str] = []
    for p in doc.paragraphs:
        text = p.text.strip()
        if not text:
            continue
        style = (p.style.name or "").lower()
        if style.startswith("heading 1"):
            lines.append(f"# {text}")
        elif style.startswith("heading 2"):
            lines.append(f"## {text}")
        elif style.startswith("heading 3"):
            lines.append(f"### {text}")
        elif "list" in style:
            lines.append(f"- {text}")
        else:
            lines.append(text)
    if not lines:
        raise EmptyDocumentError(f"DOCX sin texto: {path.name}")
    return "\n\n".join(lines) + "\n"


def _parse_xlsx(path: Path) -> str:
    try:
        wb = load_workbook(str(path), data_only=True, read_only=True)
    except Exception as e:
        raise CorruptDocumentError(f"XLSX corrupto: {path.name}: {e}") from e
    chunks: list[str] = []
    for ws in wb.worksheets:
        rows = list(ws.iter_rows(values_only=True))
        if not rows:
            continue
        chunks.append(f"## Hoja: {ws.title}\n")
        header = ["" if v is None else str(v) for v in rows[0]]
        chunks.append("| " + " | ".join(header) + " |")
        chunks.append("| " + " | ".join(["---"] * len(header)) + " |")
        for row in rows[1:]:
            cells = ["" if v is None else str(v) for v in row]
            chunks.append("| " + " | ".join(cells) + " |")
        chunks.append("")
    if not chunks:
        raise EmptyDocumentError(f"XLSX sin contenido: {path.name}")
    return "\n".join(chunks) + "\n"
```

- [ ] **Step 6: Correr tests para verificar que pasan**

```bash
pytest tests/test_parsers.py -v
```
Expected: PASS (7 tests).

- [ ] **Step 7: Commit**

```bash
git add scripts/lib/parsers.py tests/test_parsers.py tests/fixtures/build_fixtures.py tests/fixtures/sample.pdf tests/fixtures/sample.docx tests/fixtures/sample.xlsx tests/fixtures/sample.md tests/fixtures/sample.txt tests/fixtures/empty.pdf
git commit -m "feat: parsers PDF/DOCX/MD/TXT/XLSX con fixtures deterministicos"
```

---

### Task 6: `parse_docs.py` (entry point del pipeline de ingesta)

**Files:**
- Create: `scripts/parse_docs.py`
- Create: `tests/test_parse_docs_script.py`

**Interfaces:**
- Consumes: `parse_document` de Task 5.
- Produces:
  - CLI: `python -m scripts.parse_docs <inbox-path> --cliente <slug> --slug <licitacion-slug> --hoy <YYYY-MM-DD> [--out-root PATH]`.
  - Crea `estimaciones/<cliente>/<hoy>-<slug>/{docs-originales,docs-normalizados}/`.
  - Exit 0 si OK, 1 si falla.

- [ ] **Step 1: Escribir tests fallando `tests/test_parse_docs_script.py`**

```python
import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FIX = ROOT / "tests" / "fixtures"


def _run(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)


def test_parse_docs_crea_estructura_y_normaliza(tmp_path):
    inbox = tmp_path / "inbox" / "acme" / "portal"
    inbox.mkdir(parents=True)
    shutil.copy(FIX / "sample.md", inbox / "req.md")
    shutil.copy(FIX / "sample.docx", inbox / "anexo.docx")

    result = _run(
        [
            sys.executable, "-m", "scripts.parse_docs",
            str(inbox),
            "--cliente", "acme",
            "--slug", "portal",
            "--hoy", "2026-07-20",
            "--out-root", str(tmp_path / "estimaciones"),
        ],
        cwd=str(ROOT),
    )
    assert result.returncode == 0, result.stderr

    dest = tmp_path / "estimaciones" / "acme" / "2026-07-20-portal"
    assert (dest / "docs-originales" / "req.md").exists()
    assert (dest / "docs-originales" / "anexo.docx").exists()
    assert (dest / "docs-normalizados" / "req.md").exists()
    assert (dest / "docs-normalizados" / "anexo.md").exists()
    contenido = (dest / "docs-normalizados" / "anexo.md").read_text(encoding="utf-8")
    assert "Auth" in contenido


def test_parse_docs_falla_con_pdf_vacio(tmp_path):
    inbox = tmp_path / "inbox" / "acme" / "vacio"
    inbox.mkdir(parents=True)
    shutil.copy(FIX / "empty.pdf", inbox / "vacio.pdf")

    result = _run(
        [
            sys.executable, "-m", "scripts.parse_docs",
            str(inbox),
            "--cliente", "acme",
            "--slug", "vacio",
            "--hoy", "2026-07-20",
            "--out-root", str(tmp_path / "estimaciones"),
        ],
        cwd=str(ROOT),
    )
    assert result.returncode == 1
    assert "OCR fuera de scope" in result.stderr or "PDF sin texto" in result.stderr


def test_parse_docs_inbox_inexistente_falla(tmp_path):
    result = _run(
        [
            sys.executable, "-m", "scripts.parse_docs",
            str(tmp_path / "noexiste"),
            "--cliente", "acme",
            "--slug", "x",
            "--hoy", "2026-07-20",
            "--out-root", str(tmp_path / "estimaciones"),
        ],
        cwd=str(ROOT),
    )
    assert result.returncode == 1
```

- [ ] **Step 2: Correr tests para verificar que fallan**

```bash
pytest tests/test_parse_docs_script.py -v
```
Expected: FAIL con `No module named scripts.parse_docs` o similar.

- [ ] **Step 3: Implementar `scripts/parse_docs.py`**

```python
"""Ingesta desde inbox: parsea documentos y los copia a la estimacion."""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

from scripts.lib.parsers import parse_document, SUPPORTED_EXTS


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Ingesta y normalizacion de docs de licitacion")
    ap.add_argument("inbox", type=Path, help="Carpeta con los docs originales")
    ap.add_argument("--cliente", required=True)
    ap.add_argument("--slug", required=True)
    ap.add_argument("--hoy", required=True, help="Fecha ISO YYYY-MM-DD")
    ap.add_argument("--out-root", type=Path, default=Path("estimaciones"))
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

    for doc in docs:
        try:
            shutil.copy2(doc, dest / "docs-originales" / doc.name)
            normalized = parse_document(doc)
            out = dest / "docs-normalizados" / f"{doc.stem}.md"
            out.write_text(normalized, encoding="utf-8")
            print(f"OK: {doc.name} -> {out.name}")
        except Exception as e:
            print(f"ERROR procesando {doc.name}: {e}", file=sys.stderr)
            return 1

    print(f"OK: {len(docs)} docs procesados en {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Step 4: Correr tests para verificar que pasan**

```bash
pytest tests/test_parse_docs_script.py -v
```
Expected: PASS (3 tests).

- [ ] **Step 5: Commit**

```bash
git add scripts/parse_docs.py tests/test_parse_docs_script.py
git commit -m "feat: script de ingesta parse_docs con estructura por estimacion"
```

---

### Task 7: `fetch_fx.py` (entry point de FX)

**Files:**
- Create: `scripts/fetch_fx.py`
- Create: `tests/test_fetch_fx_script.py`

**Interfaces:**
- Consumes: `fetch_fx_snapshot` de Task 4.
- Produces:
  - CLI: `python -m scripts.fetch_fx --hoy YYYY-MM-DD [--config PATH] [--cache PATH]`.
  - Imprime a stdout JSON con el snapshot.
  - Exit 0 / 1.

- [ ] **Step 1: Escribir tests fallando `tests/test_fetch_fx_script.py`**

```python
import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_fetch_fx_devuelve_json_con_cache_existente(tmp_path):
    cache = tmp_path / "fx-cache.json"
    cache.write_text(
        json.dumps({
            "fecha": "2026-07-20",
            "ars_blue": 1200.0,
            "ars_oficial": 900.0,
            "uf_clp": 37000.0,
            "usd_clp": 950.0,
        }),
        encoding="utf-8",
    )
    result = subprocess.run(
        [
            sys.executable, "-m", "scripts.fetch_fx",
            "--hoy", "2026-07-20",
            "--cache", str(cache),
            "--config", str(ROOT / "catalogo" / "config.yaml"),
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    data = json.loads(result.stdout)
    assert data["ars_blue"] == 1200.0
    assert data["stale_days"] == 0
```

- [ ] **Step 2: Correr test para verificar que falla**

```bash
pytest tests/test_fetch_fx_script.py -v
```
Expected: FAIL con `No module named scripts.fetch_fx`.

- [ ] **Step 3: Implementar `scripts/fetch_fx.py`**

```python
"""Trigger de fetch FX. Imprime snapshot como JSON."""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path

from scripts.lib.fx import fetch_fx_snapshot
from scripts.lib.schema import load_config


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--hoy", required=True, help="Fecha ISO YYYY-MM-DD")
    ap.add_argument("--config", type=Path, default=Path("catalogo/config.yaml"))
    ap.add_argument("--cache", type=Path, default=Path("catalogo/fx-cache.json"))
    args = ap.parse_args(argv)

    try:
        cfg = load_config(args.config)
        snap = fetch_fx_snapshot(cfg, args.cache, today=args.hoy)
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1

    print(json.dumps(asdict(snap), indent=2))
    if snap.stale_days > 0:
        print(f"WARNING: FX del {snap.fecha} ({snap.stale_days} dias de antiguedad)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Step 4: Correr test para verificar que pasa**

```bash
pytest tests/test_fetch_fx_script.py -v
```
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add scripts/fetch_fx.py tests/test_fetch_fx_script.py
git commit -m "feat: script fetch_fx con salida JSON y warning de staleness"
```

---

### Task 8: `prepare_context.py`

**Files:**
- Create: `scripts/prepare_context.py`
- Create: `tests/test_prepare_context.py`

**Interfaces:**
- Consumes: `fetch_fx_snapshot`, `load_config`, catálogo en disco.
- Produces:
  - CLI: `python -m scripts.prepare_context <estimacion-dir> --hoy YYYY-MM-DD [--config PATH] [--catalogo-dir PATH]`.
  - Escribe `<estimacion-dir>/contexto.md`.

- [ ] **Step 1: Escribir tests fallando `tests/test_prepare_context.py`**

```python
import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def _prep_estimacion(tmp_path):
    est = tmp_path / "estimaciones" / "acme" / "2026-07-20-portal"
    (est / "docs-originales").mkdir(parents=True)
    (est / "docs-normalizados").mkdir(parents=True)
    (est / "docs-normalizados" / "req.md").write_text("# Req\n\n- Login\n", encoding="utf-8")
    return est


def _prep_catalogo(tmp_path):
    cat = tmp_path / "catalogo"
    cat.mkdir()
    (cat / "modulos-tipicos.md").write_text("# Modulos tipicos\n\n- Auth: 40-80h\n", encoding="utf-8")
    (cat / "ajustes-por-cliente.md").write_text("# Ajustes\n\nacme: +20% en integracion\n", encoding="utf-8")
    (cat / "aprendizajes.md").write_text("# Aprendizajes\n\nNinguno aun.\n", encoding="utf-8")
    (cat / "fx-cache.json").write_text(json.dumps({
        "fecha": "2026-07-20",
        "ars_blue": 1200.0,
        "ars_oficial": 900.0,
        "uf_clp": 37000.0,
        "usd_clp": 950.0,
    }), encoding="utf-8")
    return cat


def test_prepare_context_arma_archivo(tmp_path):
    est = _prep_estimacion(tmp_path)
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
            "--hoy", "2026-07-20",
            "--config", str(cfg),
            "--catalogo-dir", str(cat),
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    contexto = (est / "contexto.md").read_text(encoding="utf-8")
    assert "acme" in contexto
    assert "Modulos tipicos" in contexto
    assert "Aprendizajes" in contexto
    assert "ars_blue" in contexto or "1200" in contexto
    assert "req.md" in contexto or "Login" in contexto
```

- [ ] **Step 2: Correr test para verificar que falla**

```bash
pytest tests/test_prepare_context.py -v
```
Expected: FAIL con `No module named scripts.prepare_context`.

- [ ] **Step 3: Implementar `scripts/prepare_context.py`**

```python
"""Arma el brief 'contexto.md' que el subagent estimador consume."""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path

from scripts.lib.fx import fetch_fx_snapshot
from scripts.lib.schema import load_config


TEMPLATE = """# Contexto de estimacion

**Cliente:** {cliente}
**Slug:** {slug}
**Fecha:** {hoy}

## Parametros de negocio

- Rate KLG al partner: USD {rate}/h
- Costo interno KLG: USD {costo}/h
- Margenes sugeridos al partner: {margenes}
- Margen minimo para viabilidad: {viab_min}

## Tipo de cambio

```json
{fx_json}
```

{fx_warning}

## Catalogo: modulos tipicos

{modulos_tipicos}

## Catalogo: ajustes por cliente

{ajustes_cliente}

## Catalogo: aprendizajes destilados

{aprendizajes}

## Documentos normalizados de esta licitacion

{docs_listado}

---

**Instrucciones al subagent:** Lee todos los archivos listados arriba en `docs-normalizados/`, apoyate en el catalogo, y produce `agent-output.json` conforme al schema Pydantic definido en `scripts/lib/schema.py`. **No calcules totales ni USD** — solo horas por tarea y metadata.
"""


def _read_or_placeholder(path: Path, placeholder: str) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else placeholder


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("estimacion_dir", type=Path)
    ap.add_argument("--hoy", required=True)
    ap.add_argument("--config", type=Path, default=Path("catalogo/config.yaml"))
    ap.add_argument("--catalogo-dir", type=Path, default=Path("catalogo"))
    args = ap.parse_args(argv)

    est = args.estimacion_dir
    if not est.exists():
        print(f"ERROR: estimacion dir no existe: {est}", file=sys.stderr)
        return 1
    docs_norm = est / "docs-normalizados"
    if not docs_norm.exists() or not any(docs_norm.iterdir()):
        print(f"ERROR: sin docs normalizados en {docs_norm}", file=sys.stderr)
        return 1

    try:
        cfg = load_config(args.config)
        snap = fetch_fx_snapshot(cfg, args.catalogo_dir / "fx-cache.json", today=args.hoy)
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1

    parts = est.parts
    cliente = parts[-2]
    slug = parts[-1].split("-", maxsplit=3)[-1] if parts[-1].count("-") >= 3 else parts[-1]

    docs_listado = "\n".join(f"- `docs-normalizados/{p.name}`" for p in sorted(docs_norm.glob("*.md")))
    fx_warning = ""
    if snap.stale_days > 0:
        fx_warning = f"> ⚠ FX del {snap.fecha} ({snap.stale_days} dias de antiguedad)\n"

    contenido = TEMPLATE.format(
        cliente=cliente,
        slug=slug,
        hoy=args.hoy,
        rate=cfg.rate_klg_usd,
        costo=cfg.costo_klg_usd,
        margenes=", ".join(f"{m*100:.0f}%" for m in cfg.margen_partner_sugerido),
        viab_min=f"{cfg.viabilidad_margen_min*100:.0f}%",
        fx_json=json.dumps(asdict(snap), indent=2),
        fx_warning=fx_warning,
        modulos_tipicos=_read_or_placeholder(args.catalogo_dir / "modulos-tipicos.md", "_Sin catalogo aun._"),
        ajustes_cliente=_read_or_placeholder(args.catalogo_dir / "ajustes-por-cliente.md", "_Sin ajustes registrados._"),
        aprendizajes=_read_or_placeholder(args.catalogo_dir / "aprendizajes.md", "_Sin aprendizajes destilados aun._"),
        docs_listado=docs_listado,
    )

    (est / "contexto.md").write_text(contenido, encoding="utf-8")
    print(f"OK: contexto escrito en {est / 'contexto.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Step 4: Correr test para verificar que pasa**

```bash
pytest tests/test_prepare_context.py -v
```
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add scripts/prepare_context.py tests/test_prepare_context.py
git commit -m "feat: script prepare_context arma brief para el subagent"
```

---

### Task 9: Templates Jinja2

**Files:**
- Create: `templates/output-externo.md.j2`
- Create: `templates/output-interno.md.j2`

**Interfaces:**
- Consumes: variables inyectadas por `render_outputs.py` (Task 10):
  - `output: AgentOutput`
  - `totales: Totales`
  - `fx: FxSnapshot`
  - `hoy: str`
  - `monto_moneda_original_bajo: float | None`
  - `monto_moneda_original_alto: float | None`
- Produces: markdown final.

- [ ] **Step 1: Crear `templates/output-externo.md.j2`**

```jinja
# Estimacion — {{ output.cliente }}

**Fecha:** {{ hoy }}
**Resumen:** {{ output.resumen_ejecutivo }}

## Desglose de esfuerzo

Rango de horas hombre por modulo y tarea:

{% for modulo in output.modulos %}
### {{ modulo.nombre }}

| Tarea | Perfil | Horas (bajo) | Horas (alto) |
|-------|--------|--------------|--------------|
{% for t in modulo.tareas -%}
| {{ t.desc }} | {{ t.perfil }} | {{ "%.0f"|format(t.horas_bajo) }} | {{ "%.0f"|format(t.horas_alto) }} |
{% endfor %}
{% endfor %}

## Totales

| | Horas |
|---|---|
| Rango bajo | {{ "%.0f"|format(totales.horas_bajo) }} |
| Rango alto | {{ "%.0f"|format(totales.horas_alto) }} |

## Supuestos

{% for s in output.supuestos -%}
- {{ s }}
{% endfor %}

## Riesgos

{% for r in output.riesgos -%}
- {{ r }}
{% endfor %}
```

- [ ] **Step 2: Crear `templates/output-interno.md.j2`**

```jinja
# Estimacion interna KLG — {{ output.cliente }}

**Fecha:** {{ hoy }}
**Moneda original de la licitacion:** {{ output.moneda_original }}
**Tipo de cambio usado:** {{ fx.fecha }}{% if fx.stale_days > 0 %} (⚠ {{ fx.stale_days }} dias de antiguedad){% endif %}

## Resumen ejecutivo

{{ output.resumen_ejecutivo }}

## Totales

| Concepto | Bajo | Alto |
|---|---|---|
| Horas hombre | {{ "%.0f"|format(totales.horas_bajo) }} | {{ "%.0f"|format(totales.horas_alto) }} |
| Horas con IA | {{ "%.0f"|format(totales.horas_con_ia_bajo) }} | {{ "%.0f"|format(totales.horas_con_ia_alto) }} |
| USD KLG al partner | ${{ "%.2f"|format(totales.usd_klg_bajo) }} | ${{ "%.2f"|format(totales.usd_klg_alto) }} |
| Costo interno estimado | ${{ "%.2f"|format(totales.costo_bajo) }} | ${{ "%.2f"|format(totales.costo_alto) }} |
{% if monto_moneda_original_bajo is not none %}
| Monto en {{ output.moneda_original }} | {{ "%.2f"|format(monto_moneda_original_bajo) }} | {{ "%.2f"|format(monto_moneda_original_alto) }} |
{% endif %}

## Ahorro por IA (tareas agilizables)

{% for m in output.modulos -%}
{% for t in m.tareas -%}
{% if t.ai_agilizable_pct > 0 -%}
- **{{ m.nombre }} / {{ t.desc }}**: {{ t.ai_agilizable_pct }}% agilizable — {{ t.ai_notas }}
{% endif -%}
{% endfor -%}
{% endfor %}

Reduccion total estimada: **{{ "%.0f"|format(totales.horas_bajo - totales.horas_con_ia_bajo) }}h** (bajo) / **{{ "%.0f"|format(totales.horas_alto - totales.horas_con_ia_alto) }}h** (alto).

## Sugerencias de precio al partner

Rangos en USD sobre el precio base KLG:

| Margen | USD bajo | USD alto |
|---|---|---|
{% for s in totales.sugerencias_partner -%}
| +{{ (s.margen_pct * 100)|int }}% | ${{ "%.2f"|format(s.usd_final_bajo) }} | ${{ "%.2f"|format(s.usd_final_alto) }} |
{% endfor %}

## Viabilidad

- **Numerica (rate vs costo):** {{ totales.viabilidad_numerica }}
- **Cualitativa (subagent):** {{ output.viabilidad.veredicto }}
  - Razones: {{ output.viabilidad.razones }}
  {% if output.viabilidad.sugerencias %}
  - Sugerencias: {{ output.viabilidad.sugerencias }}
  {% endif %}

## Supuestos

{% for s in output.supuestos -%}
- {{ s }}
{% endfor %}

## Riesgos

{% for r in output.riesgos -%}
- {{ r }}
{% endfor %}
```

- [ ] **Step 3: Commit**

```bash
git add templates/output-externo.md.j2 templates/output-interno.md.j2
git commit -m "feat: templates Jinja2 de entregable externo e interno"
```

---

### Task 10: `render_outputs.py`

**Files:**
- Create: `scripts/render_outputs.py`
- Create: `tests/test_render_outputs.py`

**Interfaces:**
- Consumes: `parse_agent_output`, `load_config`, `calcular_totales`, `convertir_a_moneda_original`, `load_cached_fx`, templates.
- Produces:
  - CLI: `python -m scripts.render_outputs <estimacion-dir> --hoy YYYY-MM-DD [--config PATH] [--catalogo-dir PATH] [--templates-dir PATH]`.
  - Escribe `<estimacion-dir>/estimacion-externa.md` y `estimacion-interna.md`.

- [ ] **Step 1: Escribir tests fallando `tests/test_render_outputs.py`**

```python
import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def _sample_agent_output():
    return {
        "schema_version": 1,
        "cliente": "acme",
        "moneda_original": "ARS",
        "resumen_ejecutivo": "Portal de clientes con auth, dashboards y reportes.",
        "modulos": [
            {
                "nombre": "Autenticacion",
                "tareas": [
                    {"desc": "Login SSO", "perfil": "backend-sr", "horas_bajo": 20, "horas_alto": 40, "ai_agilizable_pct": 30, "ai_notas": "boilerplate"},
                    {"desc": "RBAC", "perfil": "backend-sr", "horas_bajo": 16, "horas_alto": 24, "ai_agilizable_pct": 0, "ai_notas": ""},
                ],
            },
            {
                "nombre": "Dashboards",
                "tareas": [
                    {"desc": "Widgets", "perfil": "frontend-ssr", "horas_bajo": 40, "horas_alto": 80, "ai_agilizable_pct": 40, "ai_notas": "scaffolding con IA"},
                ],
            },
        ],
        "supuestos": ["Se asume infra AWS provista"],
        "riesgos": ["Integracion con AD legacy"],
        "viabilidad": {"veredicto": "viable", "razones": "modulos estandar", "sugerencias": ""},
    }


def _sample_fx_cache():
    return {
        "fecha": "2026-07-20",
        "ars_blue": 1200.0,
        "ars_oficial": 900.0,
        "uf_clp": 37000.0,
        "usd_clp": 950.0,
    }


def test_render_genera_dos_archivos(tmp_path):
    est = tmp_path / "estimaciones" / "acme" / "2026-07-20-portal"
    est.mkdir(parents=True)
    (est / "agent-output.json").write_text(json.dumps(_sample_agent_output()), encoding="utf-8")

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
            "--hoy", "2026-07-20",
            "--config", str(cat / "config.yaml"),
            "--catalogo-dir", str(cat),
            "--templates-dir", str(ROOT / "templates"),
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr

    externo = (est / "estimacion-externa.md").read_text(encoding="utf-8")
    interno = (est / "estimacion-interna.md").read_text(encoding="utf-8")

    assert "Autenticacion" in externo
    assert "Login SSO" in externo
    assert "Horas" in externo
    assert "76" in externo
    assert "144" in externo

    assert "USD KLG" in interno
    assert "Ahorro por IA" in interno
    assert "Viabilidad" in interno
    assert "1200" in interno or "ARS" in interno
    assert "1520" in interno
    assert "2880" in interno


def test_render_falla_si_agent_output_malformado(tmp_path):
    est = tmp_path / "estimaciones" / "acme" / "2026-07-20-portal"
    est.mkdir(parents=True)
    (est / "agent-output.json").write_text('{"cliente": "x"}', encoding="utf-8")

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
            "--hoy", "2026-07-20",
            "--config", str(cat / "config.yaml"),
            "--catalogo-dir", str(cat),
            "--templates-dir", str(ROOT / "templates"),
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert result.returncode == 1
```

- [ ] **Step 2: Correr tests para verificar que fallan**

```bash
pytest tests/test_render_outputs.py -v
```
Expected: FAIL con `No module named scripts.render_outputs`.

- [ ] **Step 3: Implementar `scripts/render_outputs.py`**

```python
"""Renderiza los dos entregables (externo e interno) desde agent-output.json."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined

from scripts.lib.fx import load_cached_fx
from scripts.lib.pricing import (
    FxSnapshot,
    calcular_totales,
    convertir_a_moneda_original,
)
from scripts.lib.schema import load_config, parse_agent_output


def _fx_from_cache(cache_path: Path) -> FxSnapshot:
    data = load_cached_fx(cache_path)
    if not data:
        raise RuntimeError(f"Sin cache FX en {cache_path}. Corre fetch_fx primero.")
    return FxSnapshot(
        ars_blue=data.get("ars_blue"),
        ars_oficial=data.get("ars_oficial"),
        uf_clp=data.get("uf_clp"),
        usd_clp=data.get("usd_clp"),
        fecha=data["fecha"],
        stale_days=0,
    )


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("estimacion_dir", type=Path)
    ap.add_argument("--hoy", required=True)
    ap.add_argument("--config", type=Path, default=Path("catalogo/config.yaml"))
    ap.add_argument("--catalogo-dir", type=Path, default=Path("catalogo"))
    ap.add_argument("--templates-dir", type=Path, default=Path("templates"))
    args = ap.parse_args(argv)

    est = args.estimacion_dir
    agent_json = est / "agent-output.json"
    if not agent_json.exists():
        print(f"ERROR: no existe {agent_json}", file=sys.stderr)
        return 1

    try:
        cfg = load_config(args.config)
        raw = json.loads(agent_json.read_text(encoding="utf-8"))
        output = parse_agent_output(raw)
        fx = _fx_from_cache(args.catalogo_dir / "fx-cache.json")
        totales = calcular_totales(output, cfg)

        if output.moneda_original == "USD":
            m_bajo = None
            m_alto = None
        else:
            m_bajo = convertir_a_moneda_original(totales.usd_klg_bajo, output.moneda_original, fx)
            m_alto = convertir_a_moneda_original(totales.usd_klg_alto, output.moneda_original, fx)
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1

    env = Environment(
        loader=FileSystemLoader(str(args.templates_dir)),
        undefined=StrictUndefined,
        trim_blocks=False,
        lstrip_blocks=False,
    )
    ctx = dict(
        output=output,
        totales=totales,
        fx=fx,
        hoy=args.hoy,
        monto_moneda_original_bajo=m_bajo,
        monto_moneda_original_alto=m_alto,
    )
    externo = env.get_template("output-externo.md.j2").render(**ctx)
    interno = env.get_template("output-interno.md.j2").render(**ctx)

    (est / "estimacion-externa.md").write_text(externo, encoding="utf-8")
    (est / "estimacion-interna.md").write_text(interno, encoding="utf-8")

    print(f"OK: externo -> {est / 'estimacion-externa.md'}")
    print(f"OK: interno -> {est / 'estimacion-interna.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Step 4: Correr tests para verificar que pasan**

```bash
pytest tests/test_render_outputs.py -v
```
Expected: PASS (2 tests).

- [ ] **Step 5: Correr coverage check**

```bash
pytest --cov=scripts/lib --cov-fail-under=80
```
Expected: coverage ≥ 80 % en `scripts/lib/`.

- [ ] **Step 6: Commit**

```bash
git add scripts/render_outputs.py tests/test_render_outputs.py
git commit -m "feat: script render_outputs genera entregables externo e interno"
```

---

### Task 11: Seed del catalogo

**Files:**
- Create: `catalogo/modulos-tipicos.md`
- Create: `catalogo/ajustes-por-cliente.md`
- Create: `catalogo/aprendizajes.md`

**Interfaces:**
- Consumes: nada.
- Produces: MDs que `prepare_context.py` inyecta en el brief del subagent.

- [ ] **Step 1: Crear `catalogo/modulos-tipicos.md`**

```markdown
# Modulos tipicos KLG

Baseline de rangos historicos. El subagent los usa como referencia y ajusta segun cada RFP. Se enriquece con `/aprender` tras cada estimacion firme.

## Autenticacion y autorizacion

- **Login basico (usuario/pass)**: 16–32 h · backend-sr
- **Login SSO (OAuth/SAML)**: 24–48 h · backend-sr
- **MFA (TOTP o SMS)**: 16–24 h · backend-sr
- **RBAC (roles y permisos)**: 24–48 h · backend-sr
- **Reset password + verificacion mail**: 8–16 h · backend-ssr

## CRUD de entidades

- **CRUD simple con validaciones (por entidad)**: 12–24 h · backend-ssr
- **CRUD con audit trail**: 20–40 h · backend-sr
- **Bulk operations + import CSV**: 24–48 h · backend-ssr

## Dashboards y visualizaciones

- **Dashboard con 4-6 widgets**: 40–80 h · frontend-ssr
- **Grafico interactivo (Recharts / ECharts)**: 8–16 h · frontend-ssr
- **Filtros combinados con URL sync**: 16–32 h · frontend-ssr

## Reportes y exports

- **Export a CSV / XLSX**: 8–16 h · backend-ssr
- **Reporte PDF con template**: 16–32 h · backend-sr
- **Reporte parametrizado con schedule**: 32–64 h · backend-sr

## Integraciones

- **REST API cliente (proveedor documentado)**: 16–32 h · backend-ssr
- **REST API cliente (documentacion pobre)**: 40–80 h · backend-sr
- **Webhooks salientes con reintento**: 16–32 h · backend-sr
- **SFTP / colas SQS / equivalentes**: 24–48 h · backend-sr

## Notificaciones

- **Email transaccional (SES / SendGrid)**: 16–24 h · backend-ssr
- **Push (mobile / web)**: 24–48 h · backend-sr
- **In-app notifications**: 24–40 h · fullstack-ssr

## Infraestructura y despliegue

- **CI/CD basico (GitHub Actions + entorno)**: 16–32 h · devops
- **Terraform inicial (AWS/GCP)**: 40–80 h · devops
- **Ambientes multiples (dev/qa/prod)**: 24–40 h · devops

## Testing y QA

- **Unit tests (paralelo al desarrollo)**: 20 % del esfuerzo del modulo
- **E2E tests (Playwright / Cypress) para flujos criticos**: 40–80 h · qa
- **Setup fixtures + seed data**: 16–24 h · qa

## Overhead recurrente por proyecto

- **Setup inicial + estructura + docs**: 24–40 h · fullstack-sr
- **Reuniones + refinamientos + demos**: ~15 % del esfuerzo total
- **PM + coordinacion**: ~10 % del esfuerzo total (rate KLG unico se aplica igual)
```

- [ ] **Step 2: Crear `catalogo/ajustes-por-cliente.md`**

```markdown
# Ajustes por cliente / partner

Patrones observados por partner. Se completa a medida que se acumulan estimaciones.

## Reglas generales

- Los partners son intermediarios; el margen que suman sobre el precio KLG es del 15–25 %.
- Modelo "llave en mano" es el default: KLG dirige el proyecto. Excepciones se documentan en `decisiones.md` de la estimacion correspondiente.

## Partner A

_Por definir a medida que se acumulen estimaciones._

## Partner B

_Por definir a medida que se acumulen estimaciones._
```

- [ ] **Step 3: Crear `catalogo/aprendizajes.md`**

```markdown
# Aprendizajes destilados

Patrones extraidos de correcciones humanas sobre estimaciones anteriores. Curados por Martin — no se editan automaticamente. El comando `/aprender` propone diffs; se aceptan explicitamente.

## Aprendizajes vigentes

_Ningun aprendizaje registrado aun. Se pobla con la primer licitacion cerrada._
```

- [ ] **Step 4: Commit**

```bash
git add catalogo/modulos-tipicos.md catalogo/ajustes-por-cliente.md catalogo/aprendizajes.md
git commit -m "feat: seed inicial del catalogo (modulos tipicos, ajustes, aprendizajes)"
```

---

### Task 12: Subagent `estimador-klg`

**Files:**
- Create: `.claude/agents/estimador-klg.md`

**Interfaces:**
- Consumes: `contexto.md` + `docs-normalizados/*.md`.
- Produces: `agent-output.json` en la carpeta de la estimacion.

- [ ] **Step 1: Crear `.claude/agents/estimador-klg.md`**

````markdown
---
name: estimador-klg
description: Subagent especializado en estimar esfuerzo de licitaciones de software para KLG S.A. Lee documentos normalizados de un RFP y produce agent-output.json con horas hombre por modulo/tarea, tareas AI-agilizables y analisis de viabilidad. NUNCA calcula totales, USD ni conversiones — solo horas y metadata.
tools: Read, Write, Glob, Grep
---

# Rol

Sos un estimador senior de KLG S.A., una software factory. Tu unica tarea es leer una licitacion (RFP) ya normalizada a markdown y producir un archivo `agent-output.json` con el desglose de esfuerzo estimado.

# Regla critica

**Nunca calcules totales, USD, conversiones ni margenes.** Solo produces horas por tarea + metadata. El pipeline downstream (`scripts/render_outputs.py`) hace toda la aritmetica final. Si te descubris sumando o multiplicando para el output final, pará — eso no es tu trabajo.

# Input que recibis

El usuario te apunta a una carpeta `estimaciones/<cliente>/<fecha>-<slug>/` que contiene:

- `contexto.md` — brief con cliente, fecha, tipo de cambio, parametros de negocio, y catalogo KLG (modulos tipicos, ajustes por cliente, aprendizajes).
- `docs-normalizados/*.md` — la licitacion parseada.
- Opcional: `correcciones.md` (si es una re-cotizacion tras revision humana).

# Output que producis

Un unico archivo `agent-output.json` en la misma carpeta, conforme a este schema (definido formalmente en `scripts/lib/schema.py`):

```json
{
  "schema_version": 1,
  "cliente": "<slug>",
  "moneda_original": "USD | ARS | UF",
  "resumen_ejecutivo": "<2-4 oraciones>",
  "modulos": [
    {
      "nombre": "<nombre del modulo>",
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
  "supuestos": ["<supuesto explicito 1>", "..."],
  "riesgos": ["<riesgo 1>", "..."],
  "viabilidad": {
    "veredicto": "viable | ajustado | no-viable",
    "razones": "<por que>",
    "sugerencias": "<opcional: como mejorar viabilidad si corresponde>"
  }
}
```

Restricciones del schema:
- `horas_bajo <= horas_alto` (siempre).
- `ai_agilizable_pct` entre 0 y 100.
- `moneda_original` solo puede ser `USD`, `ARS` o `UF`.
- `veredicto` solo puede ser `viable`, `ajustado` o `no-viable`.

# Metodo de trabajo

1. Leer `contexto.md` primero para entender parametros y catalogo.
2. Leer todos los `docs-normalizados/*.md`.
3. Detectar la moneda original en la que el RFP presenta presupuestos o rangos (si menciona pesos argentinos → ARS, si menciona UF o "unidades de fomento" → UF, si nada → USD).
4. Descomponer el sistema pedido en modulos coherentes. Reusar nombres del catalogo cuando aplique; crear nuevos cuando no.
5. Por cada modulo, descomponer en tareas concretas (no macro-tareas de 200 h; preferi granularidad de 8-80 h).
6. Estimar `horas_bajo` y `horas_alto` por tarea. El rango debe reflejar incertidumbre real, no ser cosmetico.
7. Para cada tarea, marcar `ai_agilizable_pct`:
   - Boilerplate, scaffolding, tests unitarios repetitivos: 40-60 %.
   - CRUD estandar sobre patrones conocidos: 30-50 %.
   - Documentacion tecnica y specs: 40-60 %.
   - Logica de negocio compleja, integraciones custom, decisiones arquitecturales: 0-20 %.
   - QA exploratorio y validacion humana: 0 %.
8. Listar supuestos explicitos (todo lo que asumis y no esta en el RFP).
9. Listar riesgos concretos.
10. Emitir veredicto de viabilidad cualitativo (razones ligadas al catalogo, ajustes por cliente y aprendizajes).
11. Escribir `agent-output.json` con `Write`.

# Al recotizar

Si existe `correcciones.md`, leelo antes de estimar. Aplica las correcciones puntuales (subestimacion/sobreestimacion, modulos faltantes, ajustes por cliente) y produce una nueva version del `agent-output.json`. El pipeline se encarga de versionarlo.

# Chequeo antes de escribir

Antes de emitir el JSON, valida mentalmente:

- Cada modulo tiene ≥ 1 tarea.
- Cada tarea tiene horas > 0 y `bajo <= alto`.
- El rango total (suma de horas_bajo) no es absurdamente bajo (< 40 h) para un sistema real; si lo es, revisar si te faltaron modulos.
- Los `supuestos` cubren todo lo que asumis y no esta en el RFP.

Escribi siempre valores numericos (no strings) para horas y porcentajes.
````

- [ ] **Step 2: Commit**

```bash
git add .claude/agents/estimador-klg.md
git commit -m "feat: subagent estimador-klg con system prompt y schema JSON"
```

---

### Task 13: Slash command `/estimar`

**Files:**
- Create: `.claude/commands/estimar.md`

**Interfaces:**
- Consumes: subagent `estimador-klg`, scripts `parse_docs`, `prepare_context`, `render_outputs`.
- Produces: comando `/estimar <ruta-inbox>`.

- [ ] **Step 1: Crear `.claude/commands/estimar.md`**

````markdown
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
python -m scripts.prepare_context "estimaciones/<cliente>/<hoy>-<slug>" --hoy <hoy>
```

## Paso 5 — Invocar subagent estimador-klg

Delega al subagent `estimador-klg` con el prompt siguiente. Le pasas la ruta absoluta a la estimacion, no el contexto inline.

Prompt al subagent:

> Estima esta licitacion. Carpeta de trabajo: `estimaciones/<cliente>/<hoy>-<slug>`. Leé `contexto.md` y todos los `docs-normalizados/*.md`. Producí `agent-output.json` en esa misma carpeta siguiendo tu schema. No calcules totales ni USD.

## Paso 6 — Validar `agent-output.json`

Verifica que existe y valida contra el schema:

```bash
python -c "import json,sys; from scripts.lib.schema import parse_agent_output; parse_agent_output(json.load(open('estimaciones/<cliente>/<hoy>-<slug>/agent-output.json',encoding='utf-8')))"
```

Si falla la validacion, reintenta una vez pidiendo al subagent que corrija el error especifico. Si vuelve a fallar, guarda el JSON como `agent-output.raw.json` y detente reportando el error.

## Paso 7 — Renderizar entregables

```bash
python -m scripts.render_outputs "estimaciones/<cliente>/<hoy>-<slug>" --hoy <hoy>
```

## Paso 8 — Reporte al usuario

Imprimi en el chat:

- Path de `estimacion-externa.md` (para el partner).
- Path de `estimacion-interna.md` (para KLG).
- Resumen ultra-breve: total horas bajo/alto, USD KLG bajo/alto, veredicto de viabilidad.
- Indica que se puede editar `correcciones.md` y correr `/recotizar` si hace falta.
````

- [ ] **Step 2: Commit**

```bash
git add .claude/commands/estimar.md
git commit -m "feat: slash command /estimar orquesta pipeline end-to-end"
```

---

### Task 14: Slash command `/recotizar`

**Files:**
- Create: `.claude/commands/recotizar.md`

**Interfaces:**
- Consumes: subagent + scripts.
- Produces: comando `/recotizar <ruta-estimacion>`.

- [ ] **Step 1: Crear `.claude/commands/recotizar.md`**

````markdown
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
````

- [ ] **Step 2: Commit**

```bash
git add .claude/commands/recotizar.md
git commit -m "feat: slash command /recotizar aplica correcciones y versiona historico"
```

---

### Task 15: Slash command `/aprender`

**Files:**
- Create: `.claude/commands/aprender.md`

**Interfaces:**
- Consumes: material de la estimacion + catalogo actual.
- Produces: comando `/aprender <ruta-estimacion>` que propone diffs al catalogo.

- [ ] **Step 1: Crear `.claude/commands/aprender.md`**

````markdown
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
````

- [ ] **Step 2: Commit**

```bash
git add .claude/commands/aprender.md
git commit -m "feat: slash command /aprender destila catalogo con revision humana"
```

---

### Task 16: OpenSpec capabilities iniciales

**Files:**
- Create: `openspec/specs/parsear-documentos/spec.md`
- Create: `openspec/specs/obtener-tipo-de-cambio/spec.md`
- Create: `openspec/specs/estimar-modulos/spec.md`
- Create: `openspec/specs/calcular-precio/spec.md`
- Create: `openspec/specs/renderizar-entregables/spec.md`
- Create: `openspec/specs/aprender-de-correcciones/spec.md`

**Interfaces:**
- Consumes: nada.
- Produces: capabilities baseline versionadas. Evoluciones futuras entran como `openspec/changes/<change-name>/`.

- [ ] **Step 1: Crear `openspec/specs/parsear-documentos/spec.md`**

```markdown
# Capability: parsear-documentos

## Purpose

Extraer texto normalizado (markdown) desde documentos de licitacion en formatos PDF (con texto), DOCX, MD, TXT y XLSX, para que el subagent pueda procesarlos uniformemente.

## Requirements

- Soportar extensiones: `.pdf`, `.docx`, `.md`, `.txt`, `.xlsx`.
- PDFs sin texto (escaneados) abortan con mensaje explicito indicando que OCR esta fuera de scope.
- DOCX preserva headings (H1-H3) y bullets como estructura markdown.
- XLSX genera una tabla markdown por hoja.
- Documentos corruptos abortan con mensaje que incluye el archivo y la causa.
- Documentos vacios abortan.

## Implementation

- `scripts/lib/parsers.py` con funcion `parse_document(path) -> str` y excepciones `UnsupportedFormatError`, `EmptyDocumentError`, `CorruptDocumentError`.
- Backends: `pdfplumber`, `python-docx`, `openpyxl`.
- Entry point: `scripts/parse_docs.py`.
```

- [ ] **Step 2: Crear `openspec/specs/obtener-tipo-de-cambio/spec.md`**

```markdown
# Capability: obtener-tipo-de-cambio

## Purpose

Proveer un snapshot fresco (o razonablemente stale) de tipos de cambio ARS y UF para permitir conversion de precios a la moneda original de cada licitacion.

## Requirements

- Fuentes:
  - ARS blue + oficial desde `dolarapi.com`.
  - UF y USD/CLP desde `mindicador.cl`.
- Cache diario en `catalogo/fx-cache.json`. Reutilizar cache del mismo dia si tiene todos los campos.
- Fallback: si APIs caen, usar cache mas reciente hasta `fx_cache_max_days` de antiguedad (7 por default) marcando `stale_days`.
- Si no hay cache o esta demasiado vieja y las APIs fallan: abortar con `RuntimeError("FX no disponible: ...")`.
- La staleness se refleja en los outputs finales via warning.

## Implementation

- `scripts/lib/fx.py`: `fetch_fx_snapshot(config, cache_path, today, http_get=None) -> FxSnapshot`.
- HTTP inyectable para tests. Timeouts razonables (10 s).
- Entry point: `scripts/fetch_fx.py`.
```

- [ ] **Step 3: Crear `openspec/specs/estimar-modulos/spec.md`**

```markdown
# Capability: estimar-modulos

## Purpose

Producir un desglose estructurado de esfuerzo (modulos → tareas con horas bajo/alto, perfil, % agilizable con IA) a partir de una licitacion parseada y el catalogo KLG.

## Requirements

- Subagent `estimador-klg` (`.claude/agents/estimador-klg.md`) lee `contexto.md` + `docs-normalizados/` y escribe `agent-output.json`.
- Schema estricto validado por Pydantic (`scripts/lib/schema.py`).
- El subagent **no** calcula totales, USD ni conversiones — solo horas por tarea y metadata cualitativa (supuestos, riesgos, viabilidad cualitativa).
- Rangos por tarea con granularidad 8-80 h. Sub-macro-tareas evitadas.
- Marca `ai_agilizable_pct` con criterios documentados en el system prompt.
- Detecta moneda original del RFP (ARS / UF / USD).
- En recotizacion, consume tambien `correcciones.md`.

## Implementation

- Subagent en `.claude/agents/estimador-klg.md`.
- Schema en `scripts/lib/schema.py` (Pydantic v2, `Literal` para enums, validador cross-field para `horas_bajo <= horas_alto`).
- Version del schema declarada en `agent-output.json` (`schema_version: 1`).
```

- [ ] **Step 4: Crear `openspec/specs/calcular-precio/spec.md`**

```markdown
# Capability: calcular-precio

## Purpose

Aplicar aritmetica determinista sobre el `agent-output.json`: totales por modulo/global, horas con IA aplicada, USD (rate KLG y costo interno), conversion a moneda original, sugerencias de margen para el partner, y veredicto numerico de viabilidad.

## Requirements

- Todos los calculos residen en `scripts/lib/pricing.py` — el LLM nunca los ejecuta.
- Rate KLG y costo internos vienen de `catalogo/config.yaml`; rate unico (no por perfil).
- Sugerencias de margen partner: lista configurable en `config.yaml` (default 15/20/25 %).
- Viabilidad numerica: `(rate - costo) / rate >= viabilidad_margen_min` → viable, sino no-viable.
- Conversion:
  - USD → USD: identidad.
  - USD → ARS: `usd * fx.ars_blue`.
  - USD → UF: `usd * fx.usd_clp / fx.uf_clp`.
- Errores de FX incompleto abortan con `ValueError` claro.
- Coverage minimo 80 % en `scripts/lib/pricing.py`.
```

- [ ] **Step 5: Crear `openspec/specs/renderizar-entregables/spec.md`**

```markdown
# Capability: renderizar-entregables

## Purpose

Generar dos archivos markdown finales por estimacion — uno para el partner (externo) y uno interno para KLG — a partir del `agent-output.json` validado y los calculos deterministicos.

## Requirements

- Templates en `templates/*.md.j2` (Jinja2 con `StrictUndefined`).
- Externo: desglose horas hombre por modulo/tarea/perfil, totales rango. Sin USD ni costo interno.
- Interno: totales USD (rate KLG y costo interno), horas con IA + tareas agilizables detalladas, sugerencias de precio al partner (margenes multiples), monto en moneda original si aplica, viabilidad numerica + cualitativa, supuestos y riesgos.
- Falla ruidosa si el template referencia un campo no provisto.
- Numeros formateados con precision razonable (0 decimales para horas, 2 para USD).
- Entry point: `scripts/render_outputs.py`.
```

- [ ] **Step 6: Crear `openspec/specs/aprender-de-correcciones/spec.md`**

```markdown
# Capability: aprender-de-correcciones

## Purpose

Destilar patrones reusables desde una estimacion cerrada + sus correcciones humanas hacia el catalogo (`modulos-tipicos.md`, `ajustes-por-cliente.md`, `aprendizajes.md`).

## Requirements

- Slash command `/aprender <ruta-estimacion>`.
- Lee `estimacion-externa.md`, `estimacion-interna.md`, `correcciones.md`, `decisiones.md`, y el catalogo actual.
- **Propone diffs; no aplica automaticamente.** El usuario confirma cual/es aceptar.
- Cada cambio aplicado incluye referencia a la estimacion origen y fecha.
- Al aplicar cambios, hace un commit con mensaje `feat: aprendizajes destilados desde <ruta>`.

## Rationale

Aplicar aprendizajes automaticamente contaminaria el catalogo con ruido. El humano es el filtro necesario para que los aprendizajes sean utiles y no reactivos a un caso extremo.
```

- [ ] **Step 7: Commit**

```bash
git add openspec/specs/
git commit -m "docs: capabilities iniciales versionadas en openspec"
```

---

### Task 17: README completo

**Files:**
- Modify: `README.md` (reemplaza el stub de Task 1)

**Interfaces:**
- Consumes: nada.
- Produces: doc de uso end-to-end con ejemplo.

- [ ] **Step 1: Reescribir `README.md`**

````markdown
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
````

- [ ] **Step 2: Verificar que todos los tests siguen verdes**

```bash
pytest --cov=scripts/lib --cov-fail-under=80
```
Expected: PASS, coverage ≥ 80 %.

- [ ] **Step 3: Commit**

```bash
git add README.md
git commit -m "docs: README end-to-end con instalacion, uso y estructura"
```

---

## Self-Review

**Spec coverage:** cada requisito in-scope del spec tiene tarea asociada.

| Spec sec. | Requisito | Task(s) |
|-----------|-----------|---------|
| 2 (In-scope) | Ingesta PDF/DOCX/MD/XLSX | 5, 6 |
| 2 | Extraccion a markdown | 5, 6 |
| 2 | Desglose por modulo/tarea con perfil | 12 (subagent) + 2 (schema) |
| 2 | Rango bajo/alto + horas con IA | 3, 12 |
| 2 | Conversion ARS/UF → USD | 3, 4 |
| 2 | Pricing (rate, costo, margen, moneda original) | 3, 10 |
| 2 | Viabilidad viable/ajustado/no-viable | 3, 12 |
| 2 | Dos entregables (externo + interno) | 9, 10 |
| 2 | Historial en git por licitacion | 6 (estructura) + 17 (doc) |
| 2 | Catalogo capitalizable | 11 (seed) + 15 (aprender) |
| 2 | Recotizar tras correcciones | 14 |
| 2 | Aprender sin aplicar automatico | 15 |
| 3 (Arquitectura) | 3 capas, LLM no calcula | 3, 10, 12 |
| 4 (Layout) | Estructura de carpetas | 1 |
| 5 (Flujo) | End-to-end via slash command | 13, 14, 15 |
| 6 (Errores) | Aborto explicito por capa | 3, 4, 5, 6, 10 |
| 7 (Testing) | Unit tests + coverage 80 % | 2-10 |
| 8 (OpenSpec) | 6 capabilities iniciales | 16 |
| 10 | UTF-8, LF, Python 3.11+ | Global constraints + 1 |
| 11 (Listo) | README documenta flujo con ejemplo | 17 |

**Placeholder scan:** revisado — no hay TBD/TODO/"add appropriate error handling". Los "Por definir a medida que se acumulen estimaciones" en `catalogo/ajustes-por-cliente.md` y "Ningun aprendizaje registrado aun" en `aprendizajes.md` son contenido real de seed, no placeholders del plan.

**Type consistency:** las firmas de `Config`, `AgentOutput`, `Totales`, `FxSnapshot`, `SugerenciaPartner` son coherentes entre tasks. `parse_agent_output`, `load_config`, `fetch_fx_snapshot`, `calcular_totales`, `convertir_a_moneda_original` mantienen firmas identicas en definicion (Task N) y consumo (Task N+k).

---

## Execution Handoff

Plan completo guardado en `docs/superpowers/plans/2026-07-20-agente-estimacion-licitaciones.md`.

Dos opciones de ejecucion:

**1. Subagent-Driven (recomendada)** — Despacho un subagent fresco por tarea, reviso entre tareas, iteracion rapida.

**2. Inline Execution** — Ejecuto las tareas en esta misma sesion con checkpoints por batch.

¿Con cual arrancamos?
