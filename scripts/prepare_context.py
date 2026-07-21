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
