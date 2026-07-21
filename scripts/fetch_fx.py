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
