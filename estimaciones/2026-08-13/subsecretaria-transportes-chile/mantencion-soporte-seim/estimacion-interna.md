# Estimacion interna KLG — subsecretaria-transportes-chile

**Fecha:** 2026-08-13
**Modelo comercial detectado:** proyecto
**Moneda original de la licitacion:** CLP
**Tipo de cambio usado:** 2026-08-13

> ⚠ **SANITY CHECK PRESUPUESTO FALLADO**
>
> Suma comprometida (19255285.10 CLP, 128.4%) supera el techo del pliego (15000000.00). La formula no cierra — KLG + impuestos + partner (a ratio configurado) excede lo disponible.

## Resumen ejecutivo

Servicio de mantencion, estabilizacion y soporte tecnico sobre la plataforma SEIM (BPM institucional de la Subsecretaria de Transportes de Chile) durante 3 meses, con 3 meses adicionales de garantia. No es desarrollo nuevo: es correccion de incidencias, estabilizacion de funcionalidades existentes, apoyo a QA/pasos a produccion, documentacion tecnica y transferencia tecnologica formal. Presupuesto tope 15M CLP (IVA incluido) contra tres hitos (30/50/20).

## Totales estimados por KLG

| Concepto | Bajo | Alto | Compromiso al partner |
|---|---|---|---|
| Horas hombre | 478 | 768 | 545 |
| Horas con IA | 346 | 558 | — |
| USD KLG al partner | $9560.00 | $15360.00 | — |
| Costo interno estimado | $6214.00 | $9984.00 | — |
| Monto en CLP (a TC oficial 913) | 8730192.00 | 14026752.00 | — |



## Vigencia

- Meses de desarrollo: **3**
- Meses de garantia tecnica: **3**


## Ahorro por IA (tareas agilizables)

- **Planificacion e inicio del servicio (Hito 1) / Reunion de kickoff, revision de antecedentes tecnicos/funcionales y levantamiento de componentes SEIM en produccion, QA y en estabilizacion**: 15.0% agilizable — IA ayuda a resumir documentacion existente y a preparar minutas, pero la comprension del motor BPM y del dominio Ley 20.958 requiere lectura humana.
- **Planificacion e inicio del servicio (Hito 1) / Elaboracion del Plan de Trabajo aprobado por la Contraparte Tecnica: metodologia, cronograma, priorizacion de incidencias/funcionalidades a intervenir**: 30.0% agilizable — Templates de plan de trabajo y cronograma se aceleran con IA; la priorizacion es criterio humano con Contraparte.
- **Planificacion e inicio del servicio (Hito 1) / Onboarding tecnico: acceso a repositorios, ambientes DEV/QA/PROD, credenciales, pipelines y setup del entorno del equipo**: 20.0% agilizable — Checklist estandar; IA agiliza scripts de bootstrap pero la coordinacion con TI del cliente es humana.
- **Planificacion e inicio del servicio (Hito 1) / Definicion del Modelo de Atencion y Soporte: procedimiento de ingreso, clasificacion, escalamiento, seguimiento (Anexos 3 y 4)**: 40.0% agilizable — Anexos 3 y 4 son formatos repetibles; IA acelera la redaccion de procedimientos y matrices de escalamiento.
- **Mantencion y estabilizacion de funcionalidades (Hito 2) / Correccion de incidencias funcionales priorizadas por la Contraparte Tecnica sobre componentes BPM y flujos de tramitacion IMIV**: 15.0% agilizable — Analisis de logs y sugerencia de fix con IA; debugging sobre motor BPM y reglas de negocio del DS 30/2017 es tarea de senior humano.
- **Mantencion y estabilizacion de funcionalidades (Hito 2) / Estabilizacion de funcionalidades parcialmente implementadas y pendientes de puesta en produccion**: 20.0% agilizable — Refactor guiado por IA en modulos identificados; validacion e integracion sobre plataforma legacy requiere juicio humano.
- **Mantencion y estabilizacion de funcionalidades (Hito 2) / Correccion de errores de validacion en formularios y flujos administrativos del SEIM**: 40.0% agilizable — Patron repetitivo de fixes de validacion, ideal para asistencia IA en boilerplate.
- **Mantencion y estabilizacion de funcionalidades (Hito 2) / Apoyo a pruebas funcionales y tecnicas de la Contraparte, preparacion de casos y evidencia de pruebas**: 25.0% agilizable — Generacion de casos de prueba y matrices con IA; ejecucion y validacion cruzada con contraparte es humana.
- **Mantencion y estabilizacion de funcionalidades (Hito 2) / Preparacion de ambientes de prueba, pipelines y validacion de despliegues previo a produccion**: 25.0% agilizable — Automatizacion de despliegue asistida por IA; troubleshooting de infra especifica del SEIM es humano.
- **Mantencion y estabilizacion de funcionalidades (Hito 2) / Apoyo tecnico durante los pasos a produccion autorizados por la Contraparte Tecnica**: 5.0% agilizable — Coordinacion en vivo, respuesta a incidentes de deploy; muy poco automatizable.
- **Documentacion tecnica (Hito 2) / Documentacion tecnica por intervencion: descripcion, diagnostico, solucion, componentes modificados, scripts, evidencia y recomendaciones**: 55.0% agilizable — Alta agilizacion con IA para redactar documentacion tecnica a partir de commits, diffs y logs; incluye ajuste +15% por exigencia de transferencia tecnologica.
- **Documentacion tecnica (Hito 2) / Documentacion de scripts, configuraciones, versiones de repositorio y procedimientos de despliegue**: 50.0% agilizable — IA genera runbooks y READMEs de despliegue a partir de pipelines existentes.
- **Transferencia tecnologica e Informe Final (Hito 3) / Reuniones de transferencia tecnologica con contraparte tecnica del MTT, preparacion de material y actas**: 30.0% agilizable — IA acelera la preparacion de decks, guiones y actas; la sesion en vivo es humana.
- **Transferencia tecnologica e Informe Final (Hito 3) / Sesiones de capacitacion sobre componentes intervenidos (BPM, flujos SEIM) al equipo tecnico institucional**: 25.0% agilizable — Ajuste +15% por transferencia formal exigida. IA ayuda a estructurar contenido; delivery es humano.
- **Transferencia tecnologica e Informe Final (Hito 3) / Elaboracion del Informe Final consolidado: actividades ejecutadas, componentes intervenidos, incidencias resueltas, riesgos y recomendaciones**: 55.0% agilizable — Consolidacion de reportes semanales, matrices de incidencias y recomendaciones altamente asistida por IA.
- **Atencion de SLA y soporte durante la vigencia / Atencion de incidencias criticas/altas/medias/bajas conforme SLA (respuesta 6h corridas / 12h habiles / 24h habiles / 2d habiles)**: 15.0% agilizable — Triage con asistencia IA para acelerar diagnostico; resolucion sobre codigo BPM es humana.
- **Atencion de SLA y soporte durante la vigencia / Registro, clasificacion, seguimiento y cierre de tickets, reporting periodico a Contraparte Tecnica**: 40.0% agilizable — Automatizacion de reportes desde herramienta de tickets.
- **Coordinacion, gestion de proyecto y overhead / Reuniones de seguimiento semanal con Contraparte Tecnica, refinamientos de plan, coordinacion del equipo**: 20.0% agilizable — Overhead recurrente ~10-15% del esfuerzo total; IA ayuda con actas y seguimiento pero la coordinacion es humana.


Reduccion total estimada: **132h** (bajo) / **210h** (alto).

## Sugerencias de precio al partner

Rangos en USD sobre el precio base KLG:

| Margen | USD bajo | USD alto |
|---|---|---|
| +15% | $10994.00 | $17664.00 |
| +20% | $11472.00 | $18432.00 |
| +25% | $11950.00 | $19200.00 |


## Analisis competitivo del precio del pliego

**Modelo:** aplicamos la formula del partner (ratio fijo sobre lo que le paga a KLG). Del techo del pliego se descuentan KLG (horas promedio × rate × TC), impuestos e importe del partner. Lo que sobra es el **margen competitivo** — cuanto podemos bajar el precio de la oferta y seguir cerrando los numeros con la formula pactada.

**Horas KLG (promedio):** 623 h ≡ **11378472.00 CLP** al rate KLG × TC vigente.

| Concepto | Valor (CLP) | % del total |
|---|---:|---:|
| Total de la licitacion | 15000000.00 | 100.0% |
| — KLG (horas promedio × rate) | 11378472.00 | 75.9% |
| — Impuestos (20% del total) | 3000000.00 | 20.0% |
| — Partner (42.9% de KLG) | 4876813.10 | 32.5% |
| = **Suma comprometida** | **19255285.10** | **128.4%** |
| = **Margen competitivo** | **-4255285.10** | **-28.4%** |

Sin margen competitivo: la suma KLG + impuestos + partner (128.4%) supera el 100% del techo del pliego. Descartar u obtener descuento del partner.

_TC USD → CLP: 913.2000._



## Analisis competitivo — Escenario SDD (Specification-Driven Development)

**Metodo:** aplicamos el metodo SDD KLG (ver `catalogo/sdd-klg.md`): SDDs formales por dominio → codigo generado + verificado desde spec → docs son los SDDs mismos. La reduccion se aplica **tarea por tarea** en base al campo `sdd_reduccion_pct` que el estimador asigna, condicionado por bloqueantes del pliego.

**Estado de viabilidad SDD:** `restringido` (factor de ahorro aplicable: **90%**)

**Bloqueantes detectados en el pliego:**
- B5: Confidencialidad estricta por 5 anos post contrato aplicable especificamente al codigo fuente, repositorios, configuraciones, documentacion tecnica, diagramas y arquitectura del sistema; obliga a usar IA local/hosteada por KLG para procesamiento de specs y codigo, no solo datos productivos (fuente: SERVICIO_DE_MANTENCION_Y_SOPORTE_INFRAESTRUCTURA_SEIM_CONTROL_DE_CAMBIOS.md, seccion 19 CONFIDENCIALIDAD).
- B4: Metodologia de trabajo obligatoria con etapas minimas definidas (reunion de inicio, revision antecedentes, plan de trabajo aprobado, priorizacion, ejecucion, pruebas, correccion, documentacion tecnica, transferencia tecnologica, recepcion conforme); SDD encaja como artefactos de diseno dentro de la metodologia declarada (fuente: SERVICIO_DE_MANTENCION_Y_SOPORTE_INFRAESTRUCTURA_SEIM_CONTROL_DE_CAMBIOS.md, seccion 8 METODOLOGIA DE TRABAJO).
- B3: Documentacion tecnica exigida por intervencion, ademas de Plan de Trabajo, Modelo de Atencion (Anexos 3 y 4) e Informe Final consolidado con formatos institucionales; los SDDs deben re-formatearse a los formatos exigidos al momento de entregar (fuente: SERVICIO_DE_MANTENCION_Y_SOPORTE_INFRAESTRUCTURA_SEIM_CONTROL_DE_CAMBIOS.md, secciones de hitos y anexos).


> ⚠ **SDD SANITY WARNING**
>
> Con SDD la suma comprometida sigue superando el techo del pliego.

### Comparativa Tradicional vs SDD

| Concepto | Tradicional | SDD | Ahorro |
|---|---:|---:|---:|
| Horas KLG (promedio) | 623 h | 492 h | **-131 h (21.0%)** |
| KLG en CLP | 11378472.00 | 8986801.20 | -2391670.80 |
| Suma comprometida | 19255285.10 (128.4%) | 15838544.19 (105.6%) | — |
| **Margen competitivo** | **-4255285.10 (-28.4%)** | **-838544.19 (-5.6%)** | — |

### Descomposicion del escenario SDD

| Concepto | Valor (CLP) | % del total |
|---|---:|---:|
| Total de la licitacion | 15000000.00 | 100.0% |
| — KLG SDD (horas reducidas × rate) | 8986801.20 | 59.9% |
| — Impuestos (20% del total) | 3000000.00 | 20.0% |
| — Partner (42.9% de KLG SDD) | 3851742.99 | 25.7% |
| = **Suma comprometida SDD** | **15838544.19** | **105.6%** |
| = **Margen competitivo SDD** | **-838544.19** | **-5.6%** |

Escenario SDD sin margen (-5.6%). El metodo SDD no alcanza para cerrar la ecuacion; revisar bloqueantes o combinar con otras palancas (ratio partner, rate).

### Semaforo doble

- **Tradicional:** -28.4% margen — no viable
- **SDD:** -5.6% margen — no viable

_Nota del estimador sobre SDD:_ Mantencion evolutiva sobre plataforma legacy existente (SEIM/BPM): rango de reduccion tipico 20-30% sobre el total. No hay bloqueantes duros (no se prohibe IA generativa externa, no se exige auditoria manual linea a linea), pero la confidencialidad de 5 anos sobre codigo fuente, repos y docs tecnicas obliga a operar con IA hosteada por KLG (Ollama local u equivalente), no con servicios externos que impliquen transferencia de informacion institucional. La metodologia declarada y la documentacion en formato institucional son bloqueantes suaves (SDD como borrador de trabajo re-formateado al final). Reducciones tarea a tarea conservadoras: fuerte solo en documentacion tecnica y correccion de validaciones rutinarias; nula/muy baja en coordinacion, SLA, puesta en produccion, capacitacion y sesiones humanas de transferencia. Ahorro efectivo esperado del proyecto: ~20-22%.



## Viabilidad

- **Numerica (rate vs costo):** viable
- **Cualitativa (subagent):** ajustado
  - Razones: El presupuesto tope 15M CLP inc. IVA (~USD 13.8k netos) es coherente con un equipo de 3 perfiles part-time por 3 meses, pero deja margen operativo estrecho para KLG considerando rate partner USD 20/h, IVA, potencial descuento por tramo UTM del Convenio Marco 2234535 y el margen del partner. El rango de horas estimado satura el techo economico. Requiere disciplina de scope y priorizacion firme por parte de la Contraparte Tecnica.
  - Sugerencias: Ofertar cerca del tope, blindar en la propuesta que el alcance es priorizacion de incidencias por Contraparte (no bolsa abierta), acotar dedicacion horaria implicita y explicitar que la garantia de 3 meses cubre solo componentes intervenidos. Evaluar operar bajo modelo de dedicacion parcial explicita (Coordinador 30-40%, Full Stack 60-70%, DevOps 20-30%) para controlar consumo horario. Confirmar con partner que no se aplica descuento adicional al precio bruto del CM.
  

## Supuestos (visibles al partner)

- Prestacion 100% remota; sin desplazamientos presenciales requeridos (excepto reuniones puntuales de kickoff/cierre si la Contraparte las convoca).
- El equipo minimo ofertado (Coordinador Tecnico + Full Stack + DevOps) cumple los requisitos del pliego y acredita experiencia en motores BPM y arquitecturas orientadas a procesos.
- El alcance se limita a componentes intervenidos: correccion de incidencias, estabilizacion de funcionalidades existentes y apoyo a paso a produccion; no incluye desarrollo de nuevas funcionalidades ni nuevos modulos.
- La Contraparte Tecnica provee acceso oportuno a repositorios, ambientes DEV/QA/PROD, credenciales y documentacion existente del SEIM al inicio del contrato.
- La priorizacion de incidencias y funcionalidades a intervenir la define la Contraparte Tecnica en el Plan de Trabajo del Hito 1.
- Se entrega transferencia tecnologica formal (reuniones, actas, documentacion) y transferencia de codigo fuente/documentacion de las intervenciones a la Contraparte Tecnica al cierre.
- La garantia tecnica de 3 meses posterior al cierre cubre unicamente los componentes intervenidos durante la ejecucion (no la plataforma completa).


## Supuestos internos KLG (no compartidos)

- Presupuesto tope 15M CLP incluye IVA 19%; neto ~12.6M CLP.
- Convenio Marco 2234535 puede exigir descuento por tramo UTM al momento de la OC; el precio final al cliente sera menor al ofertado bruto.
- El equipo se dimensiona part-time (~50-70% dedicacion) sobre el trimestre, no full-time; el compromiso del pliego es por entregables, no por dedicacion horaria explicita.
- Se prohibe subcontratacion (clausula 16); la relacion con partner debe estructurarse como venta directa o cesion contractual, no como subcontrato del adjudicatario.
- La confidencialidad por 5 anos post contrato limita reutilizacion de codigo/documentacion en otros clientes.
- El Informe Final y transferencia tecnologica implican riesgo de dejar al cliente en capacidad de continuar sin nosotros; renovacion no garantizada.
- SDD viable pero restringido: la confidencialidad estricta sobre codigo y docs (5 anos) obliga a operar con IA hosteada por KLG (Ollama local u equivalente), no con servicios externos; se pierde una fraccion del ahorro potencial.
- El escenario SDD reduce el esfuerzo aprox. 20-22% respecto al tradicional, alineado con el rango de mantencion evolutiva (20-30%); el ahorro se concentra en documentacion tecnica y correccion de validaciones rutinarias.


## Riesgos (visibles al partner)

- Documentacion tecnica preexistente del SEIM incompleta o desactualizada: puede extender los tiempos de diagnostico y estabilizacion.
- SLA exigente para incidencias criticas (6h corridas) implica disponibilidad extendida del equipo tecnico durante los 3 meses.
- Motor BPM y componentes en estabilizacion no diagnosticados hoy pueden esconder complejidad estructural mayor que la observable en el pliego.
- Dependencia de la Contraparte Tecnica para autorizacion de pasos a produccion puede introducir tiempos muertos no controlables por el proveedor.
- Vigencia de solo 3 meses obliga a ejecutar plan de trabajo, intervenciones, documentacion y transferencia en ventana corta; cualquier retraso en el kickoff comprime el resto.


## Riesgos internos KLG (no compartidos)

- Presupuesto extremadamente ajustado: al rate KLG partner USD 20/h el neto solo cubre ~550-690h, y el rango alto de la estimacion supera esa cifra. Margen operativo estrecho.
- Riesgo cambiario CLP/USD durante los 3 meses de ejecucion (pago en CLP contra facturacion interna KLG en USD).
- SLA de 6h corridas para incidencia critica puede requerir cobertura tipo guardia; costo real de disponibilidad no esta reflejado como partida.
- Prohibicion de subcontratacion: si operamos como subcontratistas del partner de facto, hay riesgo contractual con la Subsecretaria.
- Retencion de pago del Hito 3 (20%) hasta cierre y transferencia formal: riesgo de bloqueo si la Contraparte demora recepcion conforme.
- 3 meses de garantia tecnica post-cierre no estan compensados economicamente; se absorben en el precio del contrato.
- Escenario SDD depende de disciplina interna KLG para operar con IA local en todo el ciclo; cualquier uso inadvertido de IA externa sobre codigo/docs del SEIM configura incumplimiento contractual (art. 19).


## Transferencia de codigo fuente / IP

> El contrato exige transferencia de código fuente y propiedad intelectual al cliente al finalizar.
>
> **Impacto en estimacion:** mayor esfuerzo de documentacion tecnica, handover formal y capacitacion (~+10-15% en modulos de documentacion y capacitacion).
