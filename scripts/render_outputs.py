"""Renderiza los dos entregables (externo e interno) desde agent-output.json."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined

from scripts.lib.fx import _days_between, load_cached_fx
from scripts.lib.pricing import (
    FxSnapshot,
    calcular_analisis_competitivo,
    calcular_analisis_competitivo_sdd,
    calcular_totales,
    convertir_a_moneda_original,
)
from scripts.lib.schema import load_config, parse_agent_output


def _fx_from_cache(cache_path: Path, today: str, max_days: int) -> FxSnapshot:
    data = load_cached_fx(cache_path)
    if not data:
        raise RuntimeError(f"Sin cache FX en {cache_path}. Corre fetch_fx primero.")
    age = _days_between(data["fecha"], today)
    if age > max_days:
        raise RuntimeError(
            f"Cache FX vencida: {age} dias de antiguedad (maximo {max_days}). "
            "Corre fetch_fx primero."
        )
    return FxSnapshot(
        ars_blue=data.get("ars_blue"),
        ars_oficial=data.get("ars_oficial"),
        ars_mep=data.get("ars_mep"),
        uf_clp=data.get("uf_clp"),
        usd_clp=data.get("usd_clp"),
        fecha=data["fecha"],
        stale_days=age,
    )


def _montos_ars(usd_bajo: float, usd_alto: float, fx: FxSnapshot) -> dict:
    """Devuelve dict con los 3 TC disponibles y sus conversiones bajo/alto."""
    out: dict = {}
    for tc, valor in (("oficial", fx.ars_oficial), ("blue", fx.ars_blue), ("mep", fx.ars_mep)):
        if valor is not None:
            out[tc] = {"tc": valor, "bajo": usd_bajo * valor, "alto": usd_alto * valor}
    return out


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
        if output.schema_version != cfg.schema_version:
            print(
                f"WARNING: agent-output es schema v{output.schema_version}, config es v{cfg.schema_version}. "
                "Puede haber campos faltantes o comportamiento inesperado.",
                file=sys.stderr,
            )
        fx = _fx_from_cache(
            args.catalogo_dir / "fx-cache.json", args.hoy, cfg.fx_cache_max_days
        )
        totales = calcular_totales(output, cfg)

        if output.precio_total_pliego is not None:
            totales.analisis_competitivo = calcular_analisis_competitivo(
                precio_total=output.precio_total_pliego,
                moneda=output.moneda_original,
                fx=fx,
                config=cfg,
                horas_bajo=totales.horas_bajo,
                horas_alto=totales.horas_alto,
                tc_ars="blue",
            )
            # Escenario SDD — solo tiene sentido si el schema es v5+ o si hay reducciones seteadas.
            totales.analisis_competitivo_sdd = calcular_analisis_competitivo_sdd(
                output=output,
                precio_total=output.precio_total_pliego,
                moneda=output.moneda_original,
                fx=fx,
                config=cfg,
                tc_ars="blue",
            )

        montos_ars = {}
        if output.moneda_original == "USD":
            m_bajo = None
            m_alto = None
        elif output.moneda_original == "ARS":
            montos_ars = _montos_ars(totales.usd_klg_bajo, totales.usd_klg_alto, fx)
            # Compatibilidad con templates anteriores: monto principal = blue si esta, sino primer TC disponible.
            preferido = montos_ars.get("blue") or next(iter(montos_ars.values()), None)
            m_bajo = preferido["bajo"] if preferido else None
            m_alto = preferido["alto"] if preferido else None
        elif output.moneda_original == "CLP":
            if fx.usd_clp is None:
                raise RuntimeError("FX USD/CLP no disponible")
            m_bajo = totales.usd_klg_bajo * fx.usd_clp
            m_alto = totales.usd_klg_alto * fx.usd_clp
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
        montos_ars=montos_ars,
        infra_umbral_pct=cfg.infra_pura_umbral_pct,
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
