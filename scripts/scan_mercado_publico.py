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


def _cache_previa_filtrada(args) -> set[str]:
    """Codigos a excluir del scan.

    - --no-cache: set vacio (no excluir nada).
    - --incluir-procesadas: set vacio (ver todo igual que --no-cache, pero preservando cache en disco).
    - default: excluir solo codigos con estado != nueva (ya procesados / descartados / en_estudio).
    """
    if args.no_cache or getattr(args, "incluir_procesadas", False):
        return set()
    entries = load_cache_entries()
    return {cod for cod, e in entries.items() if e.estado != ESTADO_NUEVA}

BARRIDO_INICIAL_DIAS = 30
from scripts.lib.secrets import get_mercado_publico_ticket, mask_ticket


OUTPUT_DIR = Path("estimaciones/scanner")
INBOX_DIR = Path("inbox")
INBOX_CLIENTE_PREFIX = "mp-"  # cada scan genera inbox/mp-<YYYY-MM-DD>/ para que /estimar lo trate como un cliente


def _parse_args():
    p = argparse.ArgumentParser(description="Scanner de Mercado Publico Chile.")
    p.add_argument("--desde", type=str, help="Fecha desde (YYYY-MM-DD).")
    p.add_argument("--hasta", type=str, help="Fecha hasta (YYYY-MM-DD).")
    p.add_argument("--dias", type=int, help="Ultimos N dias (sobreescribe --desde/--hasta).")
    p.add_argument("--include-cold", action="store_true", help="Incluir COLD (licencias) en el output.")
    p.add_argument("--no-cache", action="store_true", help="Ignorar cache de dedupe (muestra TODO).")
    p.add_argument("--incluir-procesadas", action="store_true", help="Incluir en el reporte licitaciones ya marcadas como procesadas (descartada/en_estudio/ofertada/etc). Preserva el cache.")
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


def _nombre_lote(stamp: str) -> str:
    """Nombre de carpeta base para un lote de scan: mp-<YYYY-MM-DD>_<HHMM>.

    Incluye el timestamp del scan (no solo la fecha) para que dos scans
    el mismo dia generen lotes distintos sin pisarse.
    """
    return f"{INBOX_CLIENTE_PREFIX}{stamp}"


def _carpeta_destino(stamp: str, num: int) -> Path:
    """inbox/mp-<YYYY-MM-DD>_<HHMM>/<N>/  (2 niveles: compatible con /estimar).

    El nombre es solo el numero; el codigo de licitacion queda en el reporte.
    Carpeta vacia tras el flujo manual = licitacion descartada por el usuario.
    """
    return INBOX_DIR / _nombre_lote(stamp) / str(num)


def _crear_carpetas_inbox(candidatas, stamp: str) -> list[Path]:
    """Pre-crea carpetas vacias (una por candidata, numeracion continua 1..N)."""
    paths: list[Path] = []
    for i, _ in enumerate(candidatas, start=1):
        dest = _carpeta_destino(stamp, i)
        dest.mkdir(parents=True, exist_ok=True)
        paths.append(dest)
    return paths


def _fecha_cierre_date(detalle) -> dt.date | None:
    fc = getattr(detalle, "fecha_cierre", None)
    if not fc:
        return None
    try:
        return dt.date.fromisoformat(str(fc)[:10])
    except ValueError:
        return None


def _fmt_cierre(detalle, hoy: dt.date) -> str:
    fc = _fecha_cierre_date(detalle)
    if fc is None:
        return "sin fecha"
    dias = (fc - hoy).days
    if dias < 0:
        return f"{fc.isoformat()} (vencida)"
    if dias == 0:
        return f"{fc.isoformat()} (cierra HOY)"
    if dias == 1:
        return f"{fc.isoformat()} (cierra manana)"
    return f"{fc.isoformat()} ({dias} dias)"


def _ordenar_por_urgencia(candidatas: list) -> list:
    """Ordena por fecha_cierre asc; los sin fecha quedan al final."""
    FUTURO_LEJANO = dt.date(9999, 12, 31)
    return sorted(candidatas, key=lambda c: _fecha_cierre_date(c.detalle) or FUTURO_LEJANO)


def _render_candidata_md(c, num: int | None = None, destino: Path | None = None, hoy: dt.date | None = None) -> str:
    d = c.detalle
    pres = " [PRESENCIAL - KLG no viable]" if c.es_presencial else ""
    titulo = f"### [{num}] [{d.codigo}] {d.nombre}" if num is not None else f"### [{d.codigo}] {d.nombre}"
    cierre = _fmt_cierre(d, hoy or dt.date.today())
    partes = [
        f"{titulo}\n\n",
        f"- Comprador: {d.comprador}\n",
        f"- **Cierre: {cierre}**\n",
        f"- Tipo: {d.tipo} | Moneda: {d.moneda} | Monto: {_fmt_monto(d.monto_estimado, d.moneda)}\n",
        f"- UNSPSC: {', '.join(d.categorias_unspsc)}\n",
        f"- Ficha: {url_ficha(d.codigo)}\n",
    ]
    if destino is not None:
        partes.append(f"- Pegar adjuntos en: `{destino}`\n")
    partes.append(f"- Flags:{pres}\n")
    partes.append(f"\n**Descripcion:** {d.descripcion[:300]}{'...' if len(d.descripcion) > 300 else ''}\n")
    return "".join(partes)


def _render_markdown(resultado, desde, hasta, include_cold: bool, hoy: dt.date,
                     numeradas: list, destinos: list[Path], lote_name: str) -> str:
    """numeradas y destinos son listas paralelas ordenadas por urgencia de cierre.
    numeradas[i] es la candidata #i+1 y destinos[i] su carpeta pre-creada."""
    hot_set = {c.detalle.codigo for c in resultado.candidatas if c.clasificacion == HOT}
    warm_set = {c.detalle.codigo for c in resultado.candidatas if c.clasificacion == WARM}
    cold = [c for c in resultado.candidatas if c.clasificacion == COLD]
    presencial = [c for c in resultado.candidatas if c.clasificacion == PRESENCIAL]

    # Preservar el orden de `numeradas` (por urgencia) dentro de cada categoria
    hot_ord = [c for c in numeradas if c.detalle.codigo in hot_set]
    warm_ord = [c for c in numeradas if c.detalle.codigo in warm_set]

    # Mapa codigo -> (num, destino) para lookup rapido por categoria
    info = {c.detalle.codigo: (i+1, destinos[i]) for i, c in enumerate(numeradas)}

    out = []
    out.append(f"# Escaneo Mercado Publico {desde} -> {hasta}\n\n")
    out.append(f"Generado: {dt.datetime.now().isoformat(timespec='seconds')}\n\n")
    out.append("## Resumen diario\n\n")
    out.append("| Fecha | Publicadas | Pasa KW | Vigentes | Nuevas |\n")
    out.append("|---|---:|---:|---:|---:|\n")
    for s in resultado.stats_por_dia:
        vig = s.get("vigentes", s["kw_pass"])
        out.append(f"| {s['fecha']} | {s['publicadas']} | {s['kw_pass']} | {vig} | {s['nuevas']} |\n")
    out.append(f"\nTotales: HOT={len(hot_set)}  WARM={len(warm_set)}  COLD={len(cold)}  PRESENCIAL={len(presencial)}\n")
    if numeradas:
        out.append(f"\n**Flujo manual:** `inbox/{lote_name}/<N>/` esta pre-creada para cada HOT y WARM. ")
        out.append("Bajar los adjuntos y pegarlos en la carpeta correspondiente; si la dejas vacia = licitacion descartada. ")
        out.append(f"Luego: `/estimar-lote inbox/{lote_name}/` o `/estimar inbox/{lote_name}/<N>`\n")
        out.append("\n> Numeracion ordenada por urgencia de cierre: #1 es la mas urgente.\n")

    if hot_ord:
        out.append(f"\n## HOT ({len(hot_ord)})\n\n")
        for c in hot_ord:
            num, dest = info[c.detalle.codigo]
            out.append(_render_candidata_md(c, num=num, destino=dest, hoy=hoy))
            out.append("\n")

    if warm_ord:
        out.append(f"\n## WARM ({len(warm_ord)})\n\n")
        for c in warm_ord:
            num, dest = info[c.detalle.codigo]
            out.append(_render_candidata_md(c, num=num, destino=dest, hoy=hoy))
            out.append("\n")

    if presencial:
        out.append(f"\n## PRESENCIAL ({len(presencial)}) - fuera de scope KLG (remoto), listadas por si se puede negociar\n\n")
        for c in presencial:
            out.append(_render_candidata_md(c, hoy=hoy))
            out.append("\n")

    if include_cold and cold:
        out.append(f"\n## COLD ({len(cold)}) - licencias prefabricadas\n\n")
        for c in cold:
            out.append(_render_candidata_md(c, hoy=hoy))
            out.append("\n")

    return "".join(out)


def _escape_html(s: str) -> str:
    return (s or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


_HTML_STYLES = """
body { font-family: -apple-system, Segoe UI, Helvetica, Arial, sans-serif; max-width: 980px; margin: 2rem auto; padding: 0 1rem; color: #222; }
h1 { border-bottom: 2px solid #333; padding-bottom: .4rem; }
h2 { margin-top: 2rem; border-bottom: 1px solid #ccc; padding-bottom: .3rem; }
table { border-collapse: collapse; margin: 1rem 0; }
th, td { border: 1px solid #ccc; padding: .3rem .6rem; text-align: right; }
th { background: #f0f0f0; }
.card { border: 1px solid #ddd; border-left: 6px solid #d9534f; padding: 1rem 1.2rem; margin: 1rem 0; border-radius: 6px; background: #fcfcfc; }
.card.warm { border-left-color: #f0ad4e; }
.card.cold { border-left-color: #777; }
.card.presencial { border-left-color: #9b59b6; }
.num { display: inline-block; background: #d9534f; color: white; font-weight: bold; padding: .15rem .55rem; border-radius: 4px; margin-right: .5rem; font-size: 1.1rem; }
.card.warm .num { background: #f0ad4e; }
.card.cold .num { background: #777; }
.card.presencial .num { background: #9b59b6; }
.ficha-btn { display: inline-block; background: #0366d6; color: white; padding: .4rem .8rem; border-radius: 4px; text-decoration: none; margin-right: .5rem; }
.ficha-btn:hover { background: #0256b8; }
.destino { background: #f6f8fa; padding: .5rem .8rem; border-radius: 4px; font-family: Consolas, Monaco, monospace; font-size: .95rem; margin: .5rem 0; display: flex; align-items: center; gap: .5rem; }
.copy-btn { background: #28a745; color: white; border: none; padding: .3rem .7rem; border-radius: 4px; cursor: pointer; font-size: .85rem; }
.copy-btn:hover { background: #22863a; }
.meta { color: #555; font-size: .95rem; margin: .4rem 0; }
.desc { background: #fafafa; padding: .6rem; border-left: 3px solid #ccc; margin-top: .6rem; color: #333; }
.flag-presencial { color: #9b59b6; font-weight: bold; }
.cierre.urgente { color: #c0392b; font-weight: bold; }
.cierre.proximo { color: #d35400; font-weight: bold; }
"""


_COPY_JS = """
function copyPath(el) {
  const txt = el.previousElementSibling.textContent;
  navigator.clipboard.writeText(txt).then(() => {
    const orig = el.textContent;
    el.textContent = 'Copiado';
    setTimeout(() => el.textContent = orig, 1200);
  });
}
"""


def _card_html(c, num: int | None = None, destino: Path | None = None, cls: str = "", hoy: dt.date | None = None) -> str:
    d = c.detalle
    pres = '<span class="flag-presencial"> [PRESENCIAL - KLG no viable]</span>' if c.es_presencial else ""
    num_html = f'<span class="num">#{num}</span>' if num is not None else ''
    destino_html = ""
    if destino is not None:
        destino_html = (
            f'<div class="destino"><span>{_escape_html(str(destino))}</span>'
            f'<button class="copy-btn" onclick="copyPath(this)">Copiar path</button></div>'
        )
    descripcion = _escape_html(d.descripcion[:500] + ('...' if len(d.descripcion) > 500 else ''))
    cierre_txt = _fmt_cierre(d, hoy or dt.date.today())
    cierre_cls = "cierre"
    fc = _fecha_cierre_date(d)
    if fc is not None and hoy is not None:
        dias = (fc - hoy).days
        if dias <= 3:
            cierre_cls = "cierre urgente"
        elif dias <= 7:
            cierre_cls = "cierre proximo"
    return (
        f'<div class="card {cls}">'
        f'<h3>{num_html}[{_escape_html(d.codigo)}] {_escape_html(d.nombre)}{pres}</h3>'
        f'<a class="ficha-btn" href="{_escape_html(url_ficha(d.codigo))}" target="_blank" rel="noopener">Abrir ficha en Mercado Publico</a>'
        f'{destino_html}'
        f'<div class="meta">Comprador: {_escape_html(d.comprador)}</div>'
        f'<div class="meta {cierre_cls}"><strong>Cierre:</strong> {_escape_html(cierre_txt)}</div>'
        f'<div class="meta">Tipo: {d.tipo} &middot; Moneda: {d.moneda} &middot; Monto: {_escape_html(_fmt_monto(d.monto_estimado, d.moneda))}</div>'
        f'<div class="meta">UNSPSC: {_escape_html(", ".join(d.categorias_unspsc))}</div>'
        f'<div class="desc">{descripcion}</div>'
        f'</div>'
    )


def _render_html(resultado, desde, hasta, include_cold: bool, hoy: dt.date,
                 numeradas: list, destinos: list[Path], lote_name: str) -> str:
    hot_set = {c.detalle.codigo for c in resultado.candidatas if c.clasificacion == HOT}
    warm_set = {c.detalle.codigo for c in resultado.candidatas if c.clasificacion == WARM}
    cold = [c for c in resultado.candidatas if c.clasificacion == COLD]
    presencial = [c for c in resultado.candidatas if c.clasificacion == PRESENCIAL]

    hot_ord = [c for c in numeradas if c.detalle.codigo in hot_set]
    warm_ord = [c for c in numeradas if c.detalle.codigo in warm_set]

    info = {c.detalle.codigo: (i+1, destinos[i]) for i, c in enumerate(numeradas)}

    parts = [
        '<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">',
        f'<title>Escaneo MP {desde} -> {hasta}</title>',
        f'<style>{_HTML_STYLES}</style></head><body>',
        f'<h1>Escaneo Mercado Publico {desde} &rarr; {hasta}</h1>',
        f'<p>Generado: {dt.datetime.now().isoformat(timespec="seconds")}</p>',
        '<h2>Resumen diario</h2>',
        '<table><thead><tr><th>Fecha</th><th>Publicadas</th><th>Pasa KW</th><th>Vigentes</th><th>Nuevas</th></tr></thead><tbody>',
    ]
    for s in resultado.stats_por_dia:
        vig = s.get("vigentes", s["kw_pass"])
        parts.append(f'<tr><td style="text-align:left">{s["fecha"]}</td><td>{s["publicadas"]}</td><td>{s["kw_pass"]}</td><td>{vig}</td><td>{s["nuevas"]}</td></tr>')
    parts.append('</tbody></table>')
    parts.append(f'<p><strong>Totales:</strong> HOT={len(hot_set)} &middot; WARM={len(warm_set)} &middot; COLD={len(cold)} &middot; PRESENCIAL={len(presencial)}</p>')
    if numeradas:
        parts.append(
            f'<p><strong>Flujo manual:</strong> por cada HOT/WARM hay una carpeta pre-creada '
            f'<code>inbox/{lote_name}/&lt;N&gt;/</code>. '
            f'Baja los adjuntos y pegalos en la carpeta correspondiente. '
            f'<strong>Si la dejas vacia = licitacion descartada.</strong> '
            f'Luego: <code>/estimar-lote inbox/{lote_name}/</code> '
            f'o <code>/estimar inbox/{lote_name}/&lt;N&gt;</code>. '
            f'<em>Numeracion ordenada por urgencia de cierre: #1 es la mas urgente.</em></p>'
        )

    if hot_ord:
        parts.append(f'<h2>HOT ({len(hot_ord)})</h2>')
        for c in hot_ord:
            num, dest = info[c.detalle.codigo]
            parts.append(_card_html(c, num=num, destino=dest, hoy=hoy))
    if warm_ord:
        parts.append(f'<h2>WARM ({len(warm_ord)})</h2>')
        for c in warm_ord:
            num, dest = info[c.detalle.codigo]
            parts.append(_card_html(c, num=num, destino=dest, cls="warm", hoy=hoy))
    if presencial:
        parts.append(f'<h2>PRESENCIAL ({len(presencial)}) &mdash; fuera de scope KLG (remoto)</h2>')
        for c in presencial:
            parts.append(_card_html(c, cls="presencial", hoy=hoy))
    if include_cold and cold:
        parts.append(f'<h2>COLD ({len(cold)}) &mdash; licencias prefabricadas</h2>')
        for c in cold:
            parts.append(_card_html(c, cls="cold", hoy=hoy))

    parts.append(f'<script>{_COPY_JS}</script></body></html>')
    return "".join(parts)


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
    cache = _cache_previa_filtrada(args)

    print(f"Ticket: {mask_ticket(ticket)}")
    print(f"Rango:  {desde} -> {hasta}")
    print(f"Cache:  {len(cache)} codigos excluidos (ya procesados; usar --incluir-procesadas para verlos)")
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
    html_path = OUTPUT_DIR / f"{stamp}.html"

    hoy = dt.date.today()
    lote_name = _nombre_lote(stamp)
    # Numeracion continua ordenada por urgencia de cierre: primero HOT (urgentes), despues WARM (urgentes).
    numeradas = _ordenar_por_urgencia(hot) + _ordenar_por_urgencia(warm)
    destinos = _crear_carpetas_inbox(numeradas, stamp)

    md_path.write_text(
        _render_markdown(resultado, desde, hasta, args.include_cold, hoy, numeradas, destinos, lote_name),
        encoding="utf-8",
    )
    html_path.write_text(
        _render_html(resultado, desde, hasta, args.include_cold, hoy, numeradas, destinos, lote_name),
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
    print(f"HTML:     {html_path}  (abrir en navegador para click-and-go)")
    if numeradas:
        print(f"Inbox:    {INBOX_DIR / lote_name}/  ({len(numeradas)} carpetas pre-creadas: {len(hot)} HOT + {len(warm)} WARM, ordenadas por urgencia de cierre)")
    print(f"Cache:    {DEFAULT_CACHE_PATH} ({len(merged)} codigos, ultimo_scan={hasta})")
    print(f"Estados:  {breakdown}")
    return 0


if __name__ == "__main__":
    sys.exit(main() or 0)
