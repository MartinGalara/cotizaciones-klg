# Contexto de estimacion

**Cliente:** dgtm-armada-chile
**Slug:** sistema-cobranza-directemar
**Fecha:** 2026-08-28

## Parametros de negocio

- Rate KLG al partner: USD 20.0/h
- Costo interno KLG: USD 13.0/h
- Margenes sugeridos al partner: 15%, 20%, 25%
- Margen minimo para viabilidad: 25%

## Tipo de cambio

```json
{
  "ars_blue": 1555.0,
  "ars_oficial": 1535.0,
  "uf_clp": 40869.82,
  "usd_clp": 925.25,
  "fecha": "2026-08-28",
  "stale_days": 0,
  "ars_mep": 1540.0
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

---

# Restricciones estructurales KLG (aplican a TODO cliente)

## Presencialidad — descarte automatico

KLG opera **100% remoto desde Argentina**. Cualquier licitacion cuyo pliego:

- **Exija** reuniones presenciales en las dependencias del cliente, o
- **Autorice al cliente** a solicitar reuniones presenciales como derecho unilateral (aunque no sea todo el tiempo), o
- Exija instalacion / traslado de equipos fisicos en las oficinas del cliente,

se marca automaticamente como **`viabilidad.veredicto: no-viable`** y se agrega en `riesgos_internos` la razon: "requerimiento de presencialidad no compatible con KLG (equipo remoto en Argentina)".

**Frases tipicas a buscar en el pliego:**
- "reuniones presenciales"
- "asistencia en las dependencias del cliente / de la Corporacion / del Ministerio"
- "podran solicitar jornadas de trabajo en las oficinas" ← incluso si es opcional del cliente
- "instalacion en las oficinas"
- "traslado de equipos a las dependencias"
- "reuniones semanales presenciales"

**Excepcion aceptable:** reuniones virtuales via Microsoft Teams, Google Meet, Zoom, Webex o equivalentes son compatibles y NO gatillan el descarte.

**Consecuencia sobre el output del subagent:**
- Setear `viabilidad.veredicto: "no-viable"`.
- Agregar entrada a `riesgos_internos` con el texto exacto: "requerimiento de presencialidad no compatible con KLG (equipo remoto en Argentina) — referencia: [seccion del pliego]".
- En `viabilidad.razones` mencionar explicitamente el bloqueo de presencialidad como razon principal.
- NO ocultar esto al partner en `supuestos` visibles — el partner puede o no compartir esta restriccion, asi que se maneja como riesgo interno.


## Catalogo: aprendizajes destilados

# Aprendizajes destilados

Patrones extraidos de correcciones humanas sobre estimaciones anteriores. Curados por Martin — no se editan automaticamente. El comando `/aprender` propone diffs; se aceptan explicitamente.

## Aprendizajes vigentes

_Ningun aprendizaje registrado aun. Se pobla con la primer licitacion cerrada._


## Metodo SDD (para el escenario SDD)

# SDD (Specification-Driven Development) — Método KLG

Este documento describe el método SDD que aplica KLG en sus proyectos de software (validado en Clarix y AdminProp). Es la referencia para el estimador cuando evalua el **escenario SDD** de cada licitacion, en paralelo al escenario tradicional.

---

## 1. Qué es SDD en KLG

SDD es un enfoque donde **primero se escribe una especificación formal completa y luego se implementa** siguiendo esa especificacion como fuente de verdad. Cuando el codigo diverge del SDD, **el SDD manda** — se corrige el codigo, no la spec.

En proyectos KLG maduros, cada dominio funcional tiene 4-7 SDDs organizados por capa:

| SDD | Contenido | Impacto en horas |
|---|---|---|
| `sdd_01_prd` | Problem Requirements Document — problema, use cases, MVP, restricciones | Reemplaza documento de vision + carta de proyecto |
| `sdd_02_domain_model` | Entidades + invariantes numeradas (RN-XX) + glosario | Tests salen directamente del SDD |
| `sdd_03_api_contracts` | Endpoints REST, JWT, errores, RBAC (contrato vinculante backend-frontend) | Tipos frontend auto-generados desde OpenAPI. Sin desincronizacion. |
| `sdd_04_nonfunctional` | Performance, seguridad, compliance, observabilidad | Requerimientos no funcionales tratados como first-class desde el inicio |
| `spec_data_model` | Modelo fisico (tablas, RLS, indices) | Migraciones + seed data generados desde el SDD |
| `spec_module_XX` | Un SDD por modulo funcional | Paralelismo real entre modulos |
| `sdd_infra_XXX` | Arquitectura cloud, deploy, observability | Deploy templates re-usables |

**Reglas operativas del método KLG:**
- Toda decision arquitectonica se registra numerada (Decision 1..N) con su fuente.
- Cambios en SDDs compartidos (contratos API, domain model, RNF) requieren coordinacion explicita.
- Un SDD tiene versionado semantico (1.0, 1.x, 2.0 = breaking).
- Antes de tocar codigo, se lee el SDD correspondiente. Sin excepcion.

---

## 2. Reduccion de horas por tipo de tarea

Estas son las tasas de reduccion **empiricas** que aplica KLG. Se usan para calcular el escenario SDD en las estimaciones.

### Tareas que reducen fuerte con SDD (40-70%)

| Tarea | Reduccion | Por que |
|---|---:|---|
| Documentacion tecnica | **60-80%** | Los SDDs SON la documentacion. Se re-formatean al template del cliente. |
| Tests unitarios | **50-70%** | RN-XX invariantes → tests uno a uno. |
| Tests de integracion | **40-60%** | Contratos API definidos → casos de prueba salen del SDD. |
| Desarrollo backend rutinario (CRUDs, endpoints simples) | **50-60%** | Scaffolding + validaciones + serializacion generadas desde spec. |
| Desarrollo frontend rutinario (formularios, tablas, CRUDs) | **50-60%** | Componentes generados desde tipos TS auto-generados de OpenAPI. |
| Boilerplate, scaffolding, migraciones simples | **60-80%** | Templates y generadores. |
| Diseno de API | **40-50%** | Contratos siguiendo un patron ya establecido. |
| Modelado de datos | **30-40%** | Entidades salen de SDD domain model; solo se ajustan indices y RLS. |

### Tareas que reducen medio con SDD (20-40%)

| Tarea | Reduccion | Por que |
|---|---:|---|
| Analisis funcional / levantamiento | **10-20%** | Mejor estructura desde el inicio, pero requiere igual entrevistas y validacion humana. |
| Arquitectura / diseno tecnico | **25-40%** | Templates de decisiones arquitectonicas ya definidos. |
| Desarrollo backend con logica compleja | **25-40%** | La logica de negocio sigue siendo humana; SDD acelera lo circundante. |
| Desarrollo frontend con UX especifica | **25-40%** | Componentes visuales custom siguen siendo humanos. |
| Refactor / limpieza | **30-50%** | IA acelera transformaciones mecanicas. |

### Tareas que reducen poco con SDD (0-15%)

| Tarea | Reduccion | Por que |
|---|---:|---|
| UX research (entrevistas, personas, journey maps) | **0-10%** | 100% humano. |
| Coordinacion con contrapartes / reuniones | **0-5%** | 100% humano. |
| Gestion de proyecto / Scrum Master | **0-10%** | IA solo asiste en minutas e informes. |
| QA formal del cliente (iteraciones con QA interno del organismo) | **5-15%** | Depende del cliente, no de KLG. |
| Migracion de datos legacy | **10-20%** | Datos reales requieren analisis humano. |
| Integraciones con sistemas externos sin docs | **10-15%** | Trial-and-error contra el sistema real, no aceleraciones automaticas. |
| Capacitacion de usuarios finales | **0-10%** | Sesiones humanas. |
| Handover / transferencia formal | **10-25%** | Documentacion se acelera; sesiones humanas no. |
| Puesta en produccion / despliegue final | **5-15%** | Requiere coordinacion real con equipos de infra del cliente. |

### Reduccion por tipo de licitacion (rango del TOTAL de horas)

| Perfil de licitacion | Reduccion total tipica |
|---|---:|
| Desarrollo greenfield con dominio claro | **35-45%** |
| Rediseno + migracion de dominio conocido | **25-35%** |
| Mantencion evolutiva sobre sistema existente | **20-30%** |
| Integracion con legacy sin docs | **15-25%** |
| Prototipado / diseno sin construccion productiva | **20-30%** |

---

## 3. Bloqueantes SDD — que buscar en el pliego

El estimador debe leer el pliego y detectar clausulas que impidan o restrinjan el uso del método SDD. Estos son los 5 bloqueantes reales, ordenados por impacto:

### Bloqueantes DUROS (SDD no aplica)

**B1. Prohibicion explicita de IA generativa externa**
- Frases tipicas: "no se podra utilizar herramientas de IA generativa externas que impliquen transferencia de informacion institucional", "prohibicion de servicios de terceros para procesamiento de datos", "modelos de lenguaje externos".
- Ley 21.719 de Datos Personales Chile puede motivar clausulas asi.
- **Efecto:** SDD queda restringido a IA hosteada por KLG (Ollama local, etc.) — el ahorro cae ~50% del ahorro previsto.

**B2. Auditoria formal de codigo por auditores externos**
- Frases: "auditoria de codigo por consultora externa", "revision manual linea a linea del codigo entregado".
- **Efecto:** codigo SDD-generado puede requerir intervencion humana adicional para adaptarse a patrones especificos del auditor. Ahorro cae ~30%.

### Bloqueantes SUAVES (SDD aplica con restricciones)

**B3. Documentacion obligatoria en plantillas institucionales**
- Frases: "documentacion siguiendo plantilla institucional", "manual en formato del cliente", "informes segun Anexo Y".
- **Efecto:** el SDD sigue siendo el borrador de trabajo, pero se re-formatea al final. Ahorro se conserva ~90%.

**B4. Metodologia especifica obligatoria**
- Frases: "metodologia Scrum obligatoria", "gestion por RUP", "PMI".
- **Efecto:** SDD encaja como "artefactos de diseno" dentro de la metodologia declarada. Ahorro se conserva ~95%.

**B5. Confidencialidad estricta de informacion institucional**
- Frases: "informacion confidencial", "prohibicion de compartir con terceros".
- **Efecto:** si aplica SOLO a datos productivos (comun): sin impacto en SDD. Si aplica a specs y codigo: obliga a IA local (similar a B1 pero mas leve).

### Estados de viabilidad SDD

- **`viable`** — sin bloqueantes duros. Ahorro completo aplicable.
- **`restringido`** — hay bloqueantes suaves (B3, B4, B5). Ahorro se aplica al 90-95%.
- **`no-aplica`** — hay bloqueantes duros (B1, B2). Ahorro cae al 30-50% del previsto o se descarta SDD.

---

## 4. Como el estimador aplica esto

Cuando el subagent `estimador-klg` procesa un pliego:

1. **Detecta bloqueantes SDD** — busca las frases del punto 3 en `docs-normalizados/*.md`. Rellena el campo `bloqueantes_sdd` con las clausulas encontradas (verbatim, con cita de la seccion). Fija `sdd_viabilidad` en base a lo detectado.

2. **Por cada tarea, asigna `sdd_reduccion_pct`** — usando la tabla del punto 2. El % refleja **cuanto se reduce la tarea con SDD**, condicionado por el estado de viabilidad global (si es `restringido`, se multiplica el % por 0.9-0.95; si es `no-aplica`, por 0.3-0.5).

3. **El pipeline downstream** calcula 2 escenarios:
   - **Tradicional:** con horas originales.
   - **SDD:** con horas reducidas por `sdd_reduccion_pct`.

Ambos escenarios se muestran side-by-side en la estimacion interna, con su propio margen competitivo. El semaforo se muestra doble: `tradicional: X% / SDD: Y%`.

---

## 5. Regla dorada del estimador

**Nunca inflar la reduccion.** Si dudas entre 40% y 50% de reduccion para una tarea, usa 40%. El escenario SDD debe ser **defendible y ejecutable**, no aspiracional. Si no podes justificar el numero apuntando a una tabla del punto 2, poner cero.


## Documentos normalizados de esta licitacion

- `docs-normalizados/1-DGTM_ORD_NRO_4100-900-146_DEL_11AGO2026.md` (rol: sustancial, tipo: pdf-texto)
- `docs-normalizados/2-ANEXOS_DE_BASES.md` (rol: sustancial, tipo: docx)
- `docs-normalizados/3-Res_4100-900-135_BASES_DE_LICITACIÓN.md` (rol: sustancial, tipo: pdf-texto)
- `docs-normalizados/PDF3134-72-LR26.md` (rol: sustancial, tipo: pdf-escaneado, paginas: 12)

## Rol de documentos

| Archivo | Rol | Tipo | Paginas |
|---------|-----|------|---------|
| 1-DGTM_ORD_NRO_4100-900-146_DEL_11AGO2026.md | sustancial | pdf-texto |  |
| 2-ANEXOS_DE_BASES.md | sustancial | docx |  |
| 3-Res_4100-900-135_BASES_DE_LICITACIÓN.md | sustancial | pdf-texto |  |
| PDF3134-72-LR26.md | sustancial | pdf-escaneado | 12 |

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
