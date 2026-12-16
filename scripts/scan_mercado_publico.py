"""CLI: escanea licitaciones nuevas en api.mercadopublico.cl y produce un ranking.

Uso:
    python scripts/scan_mercado_publico.py --dias 5
    python scripts/scan_mercado_publico.py --desde 2026-12-10 --hasta 2026-12-14
    python scripts/scan_mercado_publico.py --dias 1 --include-cold

Output:
    - stdout: resumen diario + ranking HOT/WARM.
    - estimaciones/scanner/<timestamp>.md: ranking completo en markdown.
    - catalogo/scanner-cache.local.json: codigos vistos (dedupe).
"""
from __future__ import annotations

import argparse
import datetime as dt
import sys
from pathlib import Path

sys.path.insert(0, ".")

from scripts.lib.scanner import (
    COLD,
    HOT,
    PRESENCIAL,
    WARM,
    DEFAULT_CACHE_PATH,
    ESTADO_NUEVA,
    ESTADOS_VALIDOS,
    LicitacionCache,
    listar_por_estado,
    load_cache,
    load_cache_entries,
    load_config,
    load_ultimo_scan,
    marcar_estado,
    save_cache_entries,
    scan_range,
    url_ficha,
)

BARRIDO_INICIAL_DIAS = 30
from scripts.lib.secrets import get_mercado_publico_ticket, mask_ticket


OUTPUT_DIR = Path("estimaciones/scanner")


def _parse_args():
    p = argparse.ArgumentParser(description="Scanner de Mercado Publico Chile.")
    p.add_argument("--desde", type=str, help="Fecha desde (YYYY-MM-DD).")
    p.add_argument("--hasta", type=str, help="Fecha hasta (YYYY-MM-DD).")
    p.add_argument("--dias", type=int, help="Ultimos N dias (sobreescribe --desde/--hasta).")
    p.add_argument("--include-cold", action="store_true", help="Incluir COLD (licencias) en el output.")
    p.add_argument("--no-cache", action="store_true", help="Ignorar cache de dedupe.")
    p.add_argument("--incluir-cerradas", action="store_true", help="Incluir licitaciones con fecha de cierre pasada.")
    p.add_argument(
        "--desde-ultimo-scan", action="store_true",
        help=f"Rango automatico desde el ultimo scan (solape de 1 dia). Primera vez: ultimos {BARRIDO_INICIAL_DIAS} dias.",
    )
    p.add_argument(
        "--marcar", nargs=2, metavar=("CODIGO", "ESTADO"),
        help=f"Marca estado de una licitacion. Estados: {sorted(ESTADOS_VALIDOS)}",
    )
    p.add_argument(
        "--listar", metavar="ESTADO",
        help=f"Lista codigos con el estado dado y sale. Estados: {sorted(ESTADOS_VALIDOS)}",
    )
    return p.parse_args()


def _rango_fechas(args) -> tuple[dt.date, dt.date]:
    hoy = dt.date.today()
    if getattr(args, "desde_ultimo_scan", False):
        ultimo = load_ultimo_scan()
        if ultimo is None:
            desde = hoy - dt.timedelta(days=BARRIDO_INICIAL_DIAS - 1)
            print(f"(primera vez: barrido inicial de {BARRIDO_INICIAL_DIAS} dias)")
        else:
            desde = ultimo   # solape de 1 dia: re-escanea el dia del ultimo scan
            print(f"(desde ultimo scan: {ultimo}, con solape de 1 dia)")
        return desde, hoy
    if args.dias:
        return hoy - dt.timedelta(days=args.dias - 1), hoy
    desde = dt.date.fromisoformat(args.desde) if args.desde else hoy - dt.timedelta(days=1)
    hasta = dt.date.fromisoformat(args.hasta) if args.hasta else hoy
    if desde > hasta:
        raise SystemExit(f"--desde {desde} es posterior a --hasta {hasta}")
    return desde, hasta


def _fmt_monto(monto: float | None, moneda: str) -> str:
    if monto is None:
        return "sin monto"
    return f"{monto:,.0f} {moneda}"


def _render_candidata_md(c) -> str:
    d = c.detalle
    pres = " [PRESENCIAL - KLG no viable]" if c.es_presencial else ""
    return (
        f"### [{d.codigo}] {d.nombre}\n\n"
        f"- Comprador: {d.comprador}\n"
        f"- Tipo: {d.tipo} | Moneda: {d.moneda} | Monto: {_fmt_monto(d.monto_estimado, d.moneda)}\n"
        f"- UNSPSC: {', '.join(d.categorias_unspsc)}\n"
        f"- Ficha: {url_ficha(d.codigo)}\n"
        f"- Flags:{pres}\n"
        f"\n**Descripcion:** {d.descripcion[:300]}{'...' if len(d.descripcion) > 300 else ''}\n"
    )


def _render_markdown(resultado, desde, hasta, include_cold: bool) -> str:
    hot = [c for c in resultado.candidatas if c.clasificacion == HOT]
    warm = [c for c in resultado.candidatas if c.clasificacion == WARM]
    cold = [c for c in resultado.candidatas if c.clasificacion == COLD]
    presencial = [c for c in resultado.candidatas if c.clasificacion == PRESENCIAL]

    out = []
    out.append(f"# Escaneo Mercado Publico {desde} -> {hasta}\n\n")
    out.append(f"Generado: {dt.datetime.now().isoformat(timespec='seconds')}\n\n")
    out.append("## Resumen diario\n\n")
    out.append("| Fecha | Publicadas | Pasa KW | Vigentes | Nuevas |\n")
    out.append("|---|---:|---:|---:|---:|\n")
    for s in resultado.stats_por_dia:
        vig = s.get("vigentes", s["kw_pass"])
        out.append(f"| {s['fecha']} | {s['publicadas']} | {s['kw_pass']} | {vig} | {s['nuevas']} |\n")
    out.append(f"\nTotales: HOT={len(hot)}  WARM={len(warm)}  COLD={len(cold)}  PRESENCIAL={len(presencial)}\n")

    out.append(f"\n## HOT ({len(hot)})\n\n")
    for c in hot:
        out.append(_render_candidata_md(c))
        out.append("\n")

    out.append(f"\n## WARM ({len(warm)})\n\n")
    for c in warm:
        out.append(_render_candidata_md(c))
        out.append("\n")

    out.append(f"\n## PRESENCIAL ({len(presencial)}) - fuera de scope KLG (remoto), listadas por si se puede negociar\n\n")
    for c in presencial:
        out.append(_render_candidata_md(c))
        out.append("\n")

    if include_cold:
        out.append(f"\n## COLD ({len(cold)}) - licencias prefabricadas\n\n")
        for c in cold:
            out.append(_render_candidata_md(c))
            out.append("\n")

    return "".join(out)


def _cmd_marcar(codigo: str, estado: str) -> int:
    if estado not in ESTADOS_VALIDOS:
        print(f"ERROR: estado invalido '{estado}'. Validos: {sorted(ESTADOS_VALIDOS)}")
        return 2
    nueva = marcar_estado(codigo, estado)
    print(f"OK: {codigo} -> estado={nueva.estado} (clasif previa: {nueva.ultima_clasificacion})")
    return 0


def _cmd_listar(estado: str) -> int:
    if estado not in ESTADOS_VALIDOS:
        print(f"ERROR: estado invalido '{estado}'. Validos: {sorted(ESTADOS_VALIDOS)}")
        return 2
    codigos = listar_por_estado(estado)
    print(f"Codigos en estado '{estado}' ({len(codigos)}):")
    for cod in codigos:
        print(f"  {cod}")
    return 0


def main():
    args = _parse_args()

    if args.marcar:
        return _cmd_marcar(args.marcar[0], args.marcar[1])
    if args.listar:
        return _cmd_listar(args.listar)

    desde, hasta = _rango_fechas(args)

    ticket = get_mercado_publico_ticket()
    config = load_config()
    cache = set() if args.no_cache else load_cache()

    print(f"Ticket: {mask_ticket(ticket)}")
    print(f"Rango:  {desde} -> {hasta}")
    print(f"Cache:  {len(cache)} codigos vistos previamente")
    print(f"Config: {len(config.palabras_clave)} KW, HOT={config.prefijos_hot}, WARM={config.prefijos_warm}")
    print()

    resultado = scan_range(
        desde, hasta, ticket, config,
        cache_previa=cache,
        solo_vigentes=not args.incluir_cerradas,
    )

    hot = [c for c in resultado.candidatas if c.clasificacion == HOT]
    warm = [c for c in resultado.candidatas if c.clasificacion == WARM]
    cold = [c for c in resultado.candidatas if c.clasificacion == COLD]
    presencial = [c for c in resultado.candidatas if c.clasificacion == PRESENCIAL]

    for s in resultado.stats_por_dia:
        vig = s.get("vigentes", s["kw_pass"])
        print(f"  {s['fecha']}: {s['publicadas']} publicadas, {s['kw_pass']} KW, {vig} vigentes, {s['nuevas']} nuevas")
    print()
    print(f"HOT:        {len(hot)}")
    print(f"WARM:       {len(warm)}")
    print(f"COLD:       {len(cold)}")
    print(f"PRESENCIAL: {len(presencial)}  (fuera de scope KLG remoto)")

    if hot:
        print("\n--- HOT ---")
        for c in hot:
            pres = " [PRESENCIAL]" if c.es_presencial else ""
            print(f"  [{c.detalle.codigo}] {c.detalle.nombre[:70]}{pres}")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    stamp = dt.datetime.now().strftime("%Y-%m-%d_%H%M")
    md_path = OUTPUT_DIR / f"{stamp}.md"
    md_path.write_text(
        _render_markdown(resultado, desde, hasta, args.include_cold),
        encoding="utf-8",
    )

    # Persistencia con metadata: preserva estados existentes, marca nuevas con primero_visto=hoy
    actuales = load_cache_entries()
    hoy = dt.date.today()
    clasif_por_codigo = {c.detalle.codigo: c.clasificacion for c in resultado.candidatas}
    merged: dict[str, LicitacionCache] = {}
    for cod in resultado.cache_actualizada:
        if cod in actuales:
            # Actualiza solo la ultima_clasificacion si volvio a aparecer como candidata
            prev = actuales[cod]
            merged[cod] = LicitacionCache(
                estado=prev.estado,
                primero_visto=prev.primero_visto,
                ultima_clasificacion=clasif_por_codigo.get(cod, prev.ultima_clasificacion),
            )
        else:
            merged[cod] = LicitacionCache(
                estado=ESTADO_NUEVA,
                primero_visto=hoy,
                ultima_clasificacion=clasif_por_codigo.get(cod),
            )
    save_cache_entries(merged, ultimo_scan=hasta)

    # Breakdown por estado
    from collections import Counter
    counts = Counter(e.estado for e in merged.values())
    breakdown = "  ".join(f"{k}={v}" for k, v in sorted(counts.items()))

    print(f"\nMarkdown: {md_path}")
    print(f"Cache:    {DEFAULT_CACHE_PATH} ({len(merged)} codigos, ultimo_scan={hasta})")
    print(f"Estados:  {breakdown}")
    return 0


if __name__ == "__main__":
    sys.exit(main() or 0)
