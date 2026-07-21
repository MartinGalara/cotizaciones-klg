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
            # Flatten subdir path -> "subdir_name.ext" para evitar colisiones
            # entre archivos con mismo nombre en distintas subcarpetas del inbox.
            rel = doc.relative_to(args.inbox)
            flat_name = "_".join(rel.parts)
            flat_stem = "_".join(rel.with_suffix("").parts)
            shutil.copy2(doc, dest / "docs-originales" / flat_name)
            normalized = parse_document(doc)
            out = dest / "docs-normalizados" / f"{flat_stem}.md"
            out.write_text(normalized, encoding="utf-8")
            print(f"OK: {rel.as_posix()} -> {out.name}")
        except Exception as e:
            print(f"ERROR procesando {doc.name}: {e}", file=sys.stderr)
            return 1

    print(f"OK: {len(docs)} docs procesados en {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
