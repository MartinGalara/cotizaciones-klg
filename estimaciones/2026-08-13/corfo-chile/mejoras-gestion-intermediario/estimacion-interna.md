# Estimacion interna KLG — corfo-chile

**Fecha:** 2026-08-13
**Modelo comercial detectado:** proyecto
**Moneda original de la licitacion:** UF
**Tipo de cambio usado:** 2026-08-13

> ⚠ **SANITY CHECK PRESUPUESTO FALLADO**
>
> Suma comprometida (651.01 UF, 133.0%) supera el techo del pliego (489.64). La formula no cierra — KLG + impuestos + partner (a ratio configurado) excede lo disponible.

## Resumen ejecutivo

Corfo (Gerencia de Inversion y Financiamiento) requiere implementar 8 requerimientos funcionales (RF01-RF08) sobre una plataforma existente para evaluacion de intermediarios financieros, formalizacion y registro de gestiones, bajo Convenio Marco Chilecompra 2239-19-LR23. Stack impuesto: React 18 + Fluent UI 8 + .NET Core 8 Web API + SQL Server 2014+. Plazo total 70 dias habiles (50 desarrollo + 20 QA Corfo), 2 hitos de pago (60/40), equipo minimo 2 full-stack senior + JP, entrega de codigo fuente en TFS y garantia 6 meses.

## Totales estimados por KLG

| Concepto | Bajo | Alto | Compromiso al partner |
|---|---|---|---|
| Horas hombre | 652 | 1080 | 652 |
| Horas con IA | 465 | 774 | — |
| USD KLG al partner | $13040.00 | $21600.00 | — |
| Costo interno estimado | $8476.00 | $14040.00 | — |
| Monto en UF | 291.48 | 482.82 | — |


## Vigencia

- Meses de desarrollo: **4**
- Meses de garantia tecnica: **6**


## Ahorro por IA (tareas agilizables)

- **Setup, arquitectura de referencia Corfo y alineamiento / Onboarding equipo, acceso VPN, revision codigo existente, configuracion equipos segun politicas Corfo**: 10.0% agilizable — Setup manual con dependencias operativas del cliente
- **Setup, arquitectura de referencia Corfo y alineamiento / Analisis funcional detallado, refinamiento de RFs con lider funcional Corfo, carta Gantt semanal**: 30.0% agilizable — IA acelera redaccion de historias y actas
- **RF01 - Busqueda de intermediarios / Endpoint de busqueda con filtros compuestos (RUT, fechas, etapa, instrumento, programa, ejecutivo, estado) + paginado + export Excel**: 40.0% agilizable — Patron CRUD/filtros conocido, boilerplate agilizable
- **RF01 - Busqueda de intermediarios / UI React + Fluent 8: filtros, grilla estandar Corfo (buscador, paginado, export), acciones por fila**: 35.0% agilizable — Componentes Fluent estandar, scaffolding con IA
- **RF02 - Crear intermediario (formulario, bitacora, historial) / Backend: creacion IFI, validacion RUT (formato + no duplicado), integracion consulta SII para razon social, gestion contactos multiples**: 25.0% agilizable — Integracion SII documentacion pobre, requiere trabajo manual
- **RF02 - Crear intermediario (formulario, bitacora, historial) / Backend: modelo y persistencia de bitacora + historial de cambios (audit trail con motivo, valor anterior/nuevo)**: 35.0% agilizable — Patron audit trail conocido
- **RF02 - Crear intermediario (formulario, bitacora, historial) / Frontend: formulario nuevo IFI, edicion, modal contactos, vistas bitacora e historial**: 35.0% agilizable — Formularios con validaciones, boilerplate agilizable
- **RF03 - Completar registro intermediario (portal externo + workflow) / Backend: formulario complementario con guardado parcial, integracion con motor de workflow existente (etapas, roles, acciones)**: 20.0% agilizable — Integracion con workflow legacy requiere descubrimiento
- **RF03 - Completar registro intermediario (portal externo + workflow) / Backend: carga de documentos (multi-formato configurable), storage, visualizacion y reemplazo**: 35.0% agilizable — Patron upload conocido
- **RF03 - Completar registro intermediario (portal externo + workflow) / Frontend: formulario multi-seccion + pestana antecedentes + carga/reemplazo docs + guardado parcial**: 30.0% agilizable — Formularios largos, IA agiliza componentes
- **RF04 - Ficha de intermediario (multi-pestana consolidada) / Backend: endpoints consolidados por pestana (info general, contactos, docs internos/externos, reuniones, usuarios, programas/cupos)**: 30.0% agilizable — CRUDs conocidos con reglas por perfil
- **RF04 - Ficha de intermediario (multi-pestana consolidada) / Frontend: ficha con 6 pestanas, control de visibilidad por rol (interno/externo), export Excel de contactos y usuarios**: 30.0% agilizable — Estructura repetitiva, IA acelera scaffolding
- **RF04 - Ficha de intermediario (multi-pestana consolidada) / Backend: cupos vigentes + historico por trimestre (obtencion desde cierres), pop-up historico**: 20.0% agilizable — Logica de negocio de cupos requiere clarificacion
- **RF05 - Registro de gestiones (reuniones) / Backend: CRUD reuniones + participantes + adjuntos + export Excel**: 45.0% agilizable — CRUD estandar
- **RF05 - Registro de gestiones (reuniones) / Frontend: pestana reuniones + modal alta con participantes dinamicos + edicion + acceso desde menu Gestion**: 40.0% agilizable — Componentes tabulares y modales agilizables
- **RF06 - Hoja de vida (export Excel + PDF) / Backend: consolidacion de datos + generacion Excel y PDF con template Corfo**: 30.0% agilizable — Templating PDF requiere ajuste fino
- **RF07 - Configuracion prepostulacion (modificacion modulo Postulaciones existente) / Backend: extender modulo Postulaciones (nuevo tipo, tabla config formularios/documentos por flujo, etapas post-aprobacion configurables por BBDD)**: 15.0% agilizable — Modificar codigo legacy con reglas de workflow, poco agilizable
- **RF07 - Configuracion prepostulacion (modificacion modulo Postulaciones existente) / Frontend: cambios en interfaz de Postulaciones (filtro, columna, export), nueva solicitud pop-up, activacion formularios/documentos, pestana solicitud info**: 25.0% agilizable — Ajustes sobre UI existente, cuidado con regresiones
- **RF08 - Seguimiento (periodicidad de cargas) / Backend: modelo periodicidad + calculo estado (pendiente/al dia) por tipo doc, IFI y periodo**: 20.0% agilizable — Logica de calendarizacion requiere trabajo custom
- **RF08 - Seguimiento (periodicidad de cargas) / Frontend: pestana Seguimiento, buscador, tabla con acciones subir/descargar**: 40.0% agilizable — Grilla estandar agilizable
- **QA, pauta de pruebas y certificacion / Pauta de pruebas para certificacion QA Corfo (documento formal)**: 45.0% agilizable — Redaccion de casos con IA a partir de RFs
- **QA, pauta de pruebas y certificacion / Ejecucion pruebas funcionales por RF + informe de pruebas del proveedor**: 15.0% agilizable — Ejecucion manual, poco agilizable
- **QA, pauta de pruebas y certificacion / Iteraciones QA Corfo (correcciones post-observaciones en ventana 20 dh)**: 10.0% agilizable — Depende de hallazgos de QA cliente
- **Documentacion, traspaso tecnico y capacitacion (transferencia a Corfo) / Documentacion de diseno tecnico y funcional segun plantillas Corfo (incluye +10-15% por transferencia formal codigo fuente)**: 55.0% agilizable — Redaccion tecnica altamente agilizable con IA
- **Documentacion, traspaso tecnico y capacitacion (transferencia a Corfo) / Pauta de traspaso entre ambientes + apoyo pasaje a produccion**: 35.0% agilizable — Runbooks agilizables con IA
- **Documentacion, traspaso tecnico y capacitacion (transferencia a Corfo) / Traspaso tecnico + sesion de presentacion al area + entrega codigo en TFS**: 20.0% agilizable — Sesion presencial/remota con handover
- **Gestion de proyecto (PM + reuniones semanales) / Jefe de proyecto: coordinacion equipo, reuniones semanales con Corfo, seguimiento Gantt (desviacion max 5%), gestion de hitos 60/40**: 25.0% agilizable — Redaccion de actas y reportes de avance con IA
- **Garantia 6 meses (soporte correctivo post go-live) / Reserva de horas para correccion de defectos durante garantia (6 meses desde termino del servicio)**: 25.0% agilizable — Debugging asistido por IA


Reduccion total estimada: **187h** (bajo) / **306h** (alto).

## Sugerencias de precio al partner

Rangos en USD sobre el precio base KLG:

| Margen | USD bajo | USD alto |
|---|---|---|
| +15% | $14996.00 | $24840.00 |
| +20% | $15648.00 | $25920.00 |
| +25% | $16300.00 | $27000.00 |


## Analisis competitivo del precio del pliego

**Modelo:** aplicamos la formula del partner (ratio fijo sobre lo que le paga a KLG). Del techo del pliego se descuentan KLG (horas promedio × rate × TC), impuestos e importe del partner. Lo que sobra es el **margen competitivo** — cuanto podemos bajar el precio de la oferta y seguir cerrando los numeros con la formula pactada.

**Horas KLG (promedio):** 866 h ≡ **387.15 UF** al rate KLG × TC vigente.

| Concepto | Valor (UF) | % del total |
|---|---:|---:|
| Total de la licitacion | 489.64 | 100.0% |
| — KLG (horas promedio × rate) | 387.15 | 79.1% |
| — Impuestos (20% del total) | 97.93 | 20.0% |
| — Partner (42.9% de KLG) | 165.93 | 33.9% |
| = **Suma comprometida** | **651.01** | **133.0%** |
| = **Margen competitivo** | **-161.37** | **-33.0%** |

Sin margen competitivo: la suma KLG + impuestos + partner (133.0%) supera el 100% del techo del pliego. Descartar u obtener descuento del partner.

_TC USD → UF: 0.0224._



## Analisis competitivo — Escenario SDD (Specification-Driven Development)

**Metodo:** aplicamos el metodo SDD KLG (ver `catalogo/sdd-klg.md`): SDDs formales por dominio → codigo generado + verificado desde spec → docs son los SDDs mismos. La reduccion se aplica **tarea por tarea** en base al campo `sdd_reduccion_pct` que el estimador asigna, condicionado por bloqueantes del pliego.

**Estado de viabilidad SDD:** `restringido` (factor de ahorro aplicable: **90%**)

**Bloqueantes detectados en el pliego:**
- B3: Toda la documentacion (Diseno Tecnico/Funcional, Pauta de pruebas, Informe de pruebas, Pauta de traspaso) debe elaborarse sobre plantillas entregadas por Corfo al inicio del proyecto y en formato original (fuente: formulario_de_cotizacion-_mejoras_gestion_intermediario_ok-1786455975.md seccion 'Servicios/productos entregables esperados').
- B3: Stack tecnologico impuesto (React 18 + Fluent UI 8 + .NET Core 8 + SQL Server 2014+, patron MVC, C#) y arquitectura de referencia Corfo obligatoria — SDD debe adaptarse a las convenciones Corfo, no a plantillas KLG (fuente: formulario_de_cotizacion-_mejoras_gestion_intermediario_ok-1786455975.md seccion 'Requerimientos Tecnicos Minimos').


> ⚠ **SDD SANITY WARNING**
>
> Con SDD la suma comprometida sigue superando el techo del pliego.

### Comparativa Tradicional vs SDD

| Concepto | Tradicional | SDD | Ahorro |
|---|---:|---:|---:|
| Horas KLG (promedio) | 866 h | 633 h | **-233 h (26.9%)** |
| KLG en UF | 387.15 | 282.94 | -104.21 |
| Suma comprometida | 651.01 (133.0%) | 502.14 (102.6%) | — |
| **Margen competitivo** | **-161.37 (-33.0%)** | **-12.50 (-2.6%)** | — |

### Descomposicion del escenario SDD

| Concepto | Valor (UF) | % del total |
|---|---:|---:|
| Total de la licitacion | 489.64 | 100.0% |
| — KLG SDD (horas reducidas × rate) | 282.94 | 57.8% |
| — Impuestos (20% del total) | 97.93 | 20.0% |
| — Partner (42.9% de KLG SDD) | 121.27 | 24.8% |
| = **Suma comprometida SDD** | **502.14** | **102.6%** |
| = **Margen competitivo SDD** | **-12.50** | **-2.6%** |

Escenario SDD sin margen (-2.6%). El metodo SDD no alcanza para cerrar la ecuacion; revisar bloqueantes o combinar con otras palancas (ratio partner, rate).

### Semaforo doble

- **Tradicional:** -33.0% margen — no viable
- **SDD:** -2.6% margen — no viable

_Nota del estimador sobre SDD:_ Escenario SDD aplicable con restricciones suaves (B3). No hay bloqueantes duros: el pliego no prohibe IA generativa externa ni exige auditoria externa de codigo. La reduccion se conserva al ~90-95% pero se atempera por la mezcla greenfield (RF01, RF02, RF04, RF05, RF06, RF08) e integracion con codigo legacy sin docs (RF03 workflow existente, RF07 modulo Postulaciones). Reduccion global esperada 25-30%, ubicandose en el rango 'Rediseno + migracion de dominio conocido' segun tabla SDD. Los mayores ahorros vienen de documentacion tecnica sobre plantillas Corfo (los SDDs son el borrador y se re-formatean al Anexo), scaffolding de CRUDs Fluent + .NET Core, tests unitarios de RN, y frontend rutinario Fluent 8. Reducciones minimas en QA Corfo, integracion SII, workflow legacy y coordinacion presencial Moneda 921.



## Viabilidad

- **Numerica (rate vs costo):** viable
- **Cualitativa (subagent):** ajustado
  - Razones: El alcance funcional (8 RFs + modificacion de modulo existente + documentacion formal + capacitacion + garantia 6 meses) es coherente con el rango estimado, pero el presupuesto de UF ~490 sobre un Convenio Marco con descuento por tramo deja poco margen. El plazo de 50 dh de implementacion es agresivo dado el equipo minimo de 2 devs. Viable si el descuento del convenio marco es moderado (<15-20%) y el modulo Postulaciones a modificar (RF07) esta razonablemente documentado.
  - Sugerencias: Solicitar al partner el porcentaje de descuento adjudicado antes de comprometer precio. Negociar acceso temprano al repo y a la doc del modulo Postulaciones. Priorizar entrega hito 1 con equipo full y ajustar buffer con horas_alto internamente para iteraciones QA.
  

## Supuestos (visibles al partner)

- El equipo minimo obligatorio es 2 desarrolladores Full Stack (React 18 + Fluent UI 8 + .NET Core 8 + SQL Server) con dedicacion completa + 1 Jefe de Proyecto.
- Corfo entrega al inicio: plantillas de documentacion, arquitectura de referencia, acceso al codigo actual y credenciales VPN.
- Existe motor de workflow ya operativo en el sistema (usado en RF03 y RF07); se reutilizan sus tablas y logica.
- El modulo 'Postulaciones' esta operativo y sera modificado en RF07 sin refactor estructural.
- Servicio de consulta SII para razon social por RUT esta disponible con documentacion.
- Entrega de todos los componentes de software actualizados en TFS + documentacion tecnica/funcional + pauta y traspaso a Corfo.
- Garantia de 6 meses desde el termino del servicio para correccion de defectos.
- Reuniones semanales presenciales u online en Moneda 921, Santiago; gastos de traslado por cuenta del proveedor.


## Supuestos internos KLG (no compartidos)

- Presupuesto pliego: UF 489,6427 (~CLP 20.000.000). Convenio Marco 2239-19-LR23 aplica descuento por tramo UTM sobre el precio base; a este monto le corresponde tramo 1 (< 500 UTM), lo que reduce el ingreso neto real.
- Rate KLG al partner USD 20/h; costo interno USD 13/h. Margen ajustado; conviene comprometer horas_bajo por modulo y usar horas_alto como buffer interno.
- Modelo llave en mano; KLG dirige tecnicamente aunque el partner sea la cara visible ante Corfo.
- Distribucion mental: ~60% del esfuerzo se consume antes del hito 1 (RF01, RF02, RF03, RF07 + docs) para calzar con la mecanica de pago 60/40.
- Garantia de 6 meses: reservamos horas conservadoras; historicamente el consumo real es 30-50% de la reserva.
- SDD viable con restricciones suaves (B3 plantillas Corfo). Se estima reduccion global 25-30% en el escenario SDD, no llegando al techo de 35-45% por la componente de integracion legacy (RF03/RF07) y la exigencia de re-formateo de docs a plantillas Corfo.


## Riesgos (visibles al partner)

- Plazo agresivo: 50 dias habiles de implementacion + 20 dh de pruebas Corfo. Desviacion maxima permitida 5% respecto a Gantt.
- Codigo existente puede tener deuda tecnica o falta de documentacion que impacte tiempos de descubrimiento en RF03 y RF07.
- Iteraciones de QA Corfo pueden requerir esfuerzo adicional no acotado si las observaciones son extensas.
- Integracion con SII (razon social por RUT) depende de disponibilidad del servicio y de su documentacion.


## Riesgos internos KLG (no compartidos)

- Descuento del Convenio Marco puede erosionar significativamente el margen — verificar el descuento adjudicado antes de firmar.
- Si el descuento supera 25-30%, el margen KLG cae por debajo del 25% minimo de viabilidad y el proyecto se vuelve sub-costo para el partner.
- Modificar codigo legacy en RF07 sin acceso previo al repositorio es riesgo alto de subestimacion; el rango alto puede ser el real.
- Hito 1 concentra 4 RFs (RF01, RF02, RF03, RF07) + toda la documentacion en 35 dias habiles; presion de caja si se atrasa.
- Exigencia de continuidad de personal y aprobacion de cambios por Corfo limita flexibilidad de reasignacion interna.
- Escenario SDD: la re-adaptacion del SDD a las plantillas Corfo puede consumir mas de lo previsto si las plantillas son extensas o rigidas — sensibilizar la reduccion de doc tecnica antes de comprometer precio SDD.


## Transferencia de codigo fuente / IP

> El contrato exige transferencia de código fuente y propiedad intelectual al cliente al finalizar.
>
> **Impacto en estimacion:** mayor esfuerzo de documentacion tecnica, handover formal y capacitacion (~+10-15% en modulos de documentacion y capacitacion).
