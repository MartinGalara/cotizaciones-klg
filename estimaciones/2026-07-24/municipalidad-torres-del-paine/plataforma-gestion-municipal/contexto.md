# Contexto de estimacion

**Cliente:** municipalidad-torres-del-paine
**Slug:** plataforma-gestion-municipal
**Fecha:** 2026-07-24

## Parametros de negocio

- Rate KLG al partner: USD 20.0/h
- Costo interno KLG: USD 13.0/h
- Margenes sugeridos al partner: 15%, 20%, 25%
- Margen minimo para viabilidad: 25%

## Tipo de cambio

```json
{
  "ars_blue": 1540.0,
  "ars_oficial": 1510.0,
  "uf_clp": 40844.79,
  "usd_clp": 946.24,
  "fecha": "2026-07-24",
  "stale_days": 0,
  "ars_mep": 1525.5
}
```



## Catalogo: modulos tipicos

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


## Catalogo: ajustes por cliente

# Ajustes por cliente / partner

Patrones observados por partner. Se completa a medida que se acumulan estimaciones.

## Reglas generales

- Los partners son intermediarios; el margen que suman sobre el precio KLG es del 15–25 %.
- Modelo "llave en mano" es el default: KLG dirige el proyecto. Excepciones se documentan en `decisiones.md` de la estimacion correspondiente.

## Partner A

_Por definir a medida que se acumulen estimaciones._

## Partner B

_Por definir a medida que se acumulen estimaciones._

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


## Catalogo: aprendizajes destilados

# Aprendizajes destilados

Patrones extraidos de correcciones humanas sobre estimaciones anteriores. Curados por Martin — no se editan automaticamente. El comando `/aprender` propone diffs; se aceptan explicitamente.

## Aprendizajes vigentes

_Ningun aprendizaje registrado aun. Se pobla con la primer licitacion cerrada._


## Documentos normalizados de esta licitacion

- `docs-normalizados/BASES_ADMINISTRATIVAS_GENERALES_ID_4589-12-LE26.md` (rol: sustancial, tipo: pdf-texto)
- `docs-normalizados/EETT-4589-12-LE26.md` (rol: sustancial, tipo: pdf-texto)
- `docs-normalizados/respuestas-DecretosA-514.md` (rol: sustancial, tipo: pdf-texto)

## Rol de documentos

| Archivo | Rol | Tipo | Paginas |
|---------|-----|------|---------|
| BASES_ADMINISTRATIVAS_GENERALES_ID_4589-12-LE26.md | sustancial | pdf-texto |  |
| EETT-4589-12-LE26.md | sustancial | pdf-texto |  |
| respuestas-DecretosA-514.md | sustancial | pdf-texto |  |

## Normativa chilena aplicable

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


---

**Instrucciones al subagent:** Lee todos los archivos listados arriba en `docs-normalizados/`, apoyate en el catalogo, y produce `agent-output.json` conforme al schema Pydantic definido en `scripts/lib/schema.py`. **No calcules totales ni USD** — solo horas por tarea y metadata.
