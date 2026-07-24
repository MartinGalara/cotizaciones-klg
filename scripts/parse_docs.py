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
            if not paginas:
                print(f"ERROR: PDF sin texto ni paginas: {doc.name}", file=sys.stderr)
                return 1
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
