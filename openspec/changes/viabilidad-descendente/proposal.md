# Change: viabilidad-descendente

## Why

El analisis de viabilidad de las Rondas 1 y 2 era **hacia adelante**: rate KLG (USD 20/h) - costo (USD 13/h) → margen 35%, siempre "viable" mientras esos numeros no cambien. Pero la foto del Excel del partner C.UNIX (compartida por el usuario el 2026-07-21) revelo que el modelo comercial real es **descendente**:

1. El pliego (o el partner) fija el precio total al cliente en moneda original.
2. El partner debe absorber impuestos (IVA + IIBB en Argentina) — plata que no cobra nadie.
3. El partner reserva su % sobre lo que queda.
4. **KLG cobra el resto**.

Con este modelo la viabilidad depende de si el resto le alcanza a KLG para cubrir su costo interno con margen. En la licitacion GCABA, KLG cobra USD 102.857 (5.760 h × 20 USD/h). Si el margen minimo es 25% y el costo alto es 88.530 USD, el margen peor caso queda en 13,9% — la licitacion es "ajustada", no "viable" como decia el analisis anterior.

## What Changes

### Schema v3

- `AgentOutput.precio_total_pliego: float | None = None` — precio total propuesto al cliente en moneda original (ARS para pliegos argentinos, UF para chilenos, USD para internacionales).
- `Config.impuestos_reserva_pct: float = 0.20` — reserva para IVA + IIBB (aprox del total facturado).
- `Config.partner_reserva_pct: float = 0.30` — reserva tipica del partner.
- Nuevo validador en Config: `impuestos_reserva_pct + partner_reserva_pct` debe ser < 100% (sino KLG no cobra nada).
- Bump `MAX_SUPPORTED_SCHEMA_VERSION = 3`.

### Pricing

- Nuevo dataclass `ViabilidadReserva` con el desglose completo: precio total, reservas absolutas (ARS o moneda original), KLG neto (ARS + USD), costo KLG rango, margen KLG peor/mejor caso, veredicto.
- Nueva funcion `calcular_viabilidad_reserva(precio_total, moneda, fx, tc_ars, config, costo_bajo, costo_alto)`.
- `Totales.viabilidad_reserva: ViabilidadReserva | None` — poblada por render_outputs cuando `precio_total_pliego` esta seteado.

### Veredicto en el analisis descendente

- **`viable`**: `margen_klg_bajo (peor caso, con costo_alto) >= viabilidad_margen_min`.
- **`ajustado`**: peor caso no alcanza pero `margen_klg_alto (mejor caso, con costo_bajo) >= viabilidad_margen_min`.
- **`no-viable`**: ni el mejor caso alcanza.

### Template interno

- Nueva seccion "Analisis de viabilidad descendente (con reservas)" que aparece cuando el subagent seteo `precio_total_pliego`.
- Muestra el desglose completo con los margenes peor/mejor caso y el veredicto en mayusculas.

### Subagent prompt

- Instrucciones para detectar `precio_total_pliego` del RFP (cuando el pliego fija monto o cuando conoces el precio propuesto por el partner).

### Config yaml

- Agrega `impuestos_reserva_pct: 0.20` y `partner_reserva_pct: 0.30`.
- Bump `schema_version: 3`.

## Migration

- Backwards compat total: `agent-output.json` sin `precio_total_pliego` sigue renderizando y omite la seccion de analisis descendente.
- `config.yaml` sin las dos claves nuevas usa defaults (20% imp, 30% partner).
- Estimaciones existentes se enriquecen agregando `precio_total_pliego` a mano en el JSON, sin re-invocar al subagent.

## Fuera de scope

- **Modelo comercial completo del partner** (facturacion, IVA discriminado dentro del limpio, IIBB por jurisdiccion): la reserva `%` es una aproximacion suficiente para el analisis de viabilidad. Modelar cada componente por separado seria util solo para un simulador de propuesta partner-side, no para el analisis KLG.
- **Multi-partner con parametros propios en config**: hoy los defaults sirven para el partner principal. Cuando aparezca un segundo partner con parametros muy distintos, se puede evolucionar a `catalogo/partners.yaml`.
- **Descuento del techo del pliego**: el partner en el Excel presenta 4% debajo del maximo. Hoy asumimos que `precio_total_pliego` ya trae el precio propuesto (no el techo). No hay conversion automatica.

## Impact

- Capabilities afectadas: `estimar-modulos` (nuevo campo `precio_total_pliego`), `calcular-precio` (nueva funcion `calcular_viabilidad_reserva`), `renderizar-entregables` (nueva seccion en interno).
- Tests: +3 schema (bump v3, reservas > 100%, defaults sin YAML), +6 pricing (todos los veredictos + USD + UF + neto negativo). 72/72 pasan, coverage 93.35%.
