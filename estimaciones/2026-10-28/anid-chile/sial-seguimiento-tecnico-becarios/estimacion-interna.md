# Estimacion interna KLG — anid-chile

**Fecha:** 2026-10-28
**Modelo comercial detectado:** proyecto
**Moneda original de la licitacion:** UF
**Tipo de cambio usado:** 2026-10-28

> ⚠ **SANITY CHECK PRESUPUESTO FALLADO**
>
> Suma comprometida (1719.22 UF, 136.0%) supera el techo del pliego (1264.00). La formula no cierra — KLG + impuestos + partner (a ratio configurado) excede lo disponible.

## Resumen ejecutivo

Modernizacion del Sistema de Informes Academicos en Linea (SIAL) de ANID para seguimiento tecnico de becarios: levantamiento AS IS/TO BE, rediseno, desarrollo Angular 16+ / PHP 8 Symfony, integracion con autenticacion ANID y sistemas institucionales, migracion desde Informix hacia Postgres, pruebas, puesta en produccion y transferencia. Plazo 6 meses, pago por hitos (30/25/25/20%). Factoria mixta con equipo interno ANID. El TDR autoriza expresamente a ANID a solicitar trabajo en sus dependencias, lo que choca con la operacion 100% remota de KLG.

## Totales estimados por KLG

| Concepto | Bajo | Alto | Compromiso al partner |
|---|---|---|---|
| Horas hombre | 1680 | 2654 | 1680 |
| Horas con IA | 1209 | 1906 | — |
| USD KLG al partner | $33600.00 | $53080.00 | — |
| Costo interno estimado | $21840.00 | $34502.00 | — |
| Monto en UF | 795.79 | 1257.16 | — |


## Vigencia

- Meses de desarrollo: **6**
- Meses de garantia tecnica: **3**


## Ahorro por IA (tareas agilizables)

- **Analisis y levantamiento (AS IS / TO BE) / Levantamiento de necesidades con becarios, revisores DTP y stakeholders ANID**: 10.0% agilizable — Entrevistas y validacion humana; IA solo asiste con sintesis de notas
- **Analisis y levantamiento (AS IS / TO BE) / Modelamiento procesos AS IS (presentacion, revision, observacion, subsanacion, seguimiento informes)**: 20.0% agilizable — Diagramacion BPMN acelerable
- **Analisis y levantamiento (AS IS / TO BE) / Modelamiento procesos TO BE + journey map becario y revisor**: 20.0% agilizable — Templates y variantes agilizables
- **Analisis y levantamiento (AS IS / TO BE) / Backlog, historias de usuario y criterios de aceptacion (validados por ANID)**: 35.0% agilizable — Generacion de HU a partir del PRD + refinamiento con IA
- **Diseno tecnico (arquitectura C4, modelo de datos, integraciones) / Arquitectura C4 (contexto, contenedores, componentes) alineada al stack ANID**: 30.0% agilizable — Templates C4 + draw.io scripting agilizable
- **Diseno tecnico (arquitectura C4, modelo de datos, integraciones) / Diseno modelo conceptual + fisico (migracion Informix a Postgres, mapeo de entidades)**: 30.0% agilizable — Analisis legacy humano; scripting de migracion asistido con IA
- **Diseno tecnico (arquitectura C4, modelo de datos, integraciones) / Diseno de API REST (contratos OpenAPI, errores, autenticacion)**: 40.0% agilizable — OpenAPI scaffolding automatizable
- **Diseno tecnico (arquitectura C4, modelo de datos, integraciones) / Especificacion de integraciones con sistemas institucionales ANID + autenticacion/perfiles**: 20.0% agilizable — Documentacion de integraciones depende del acceso real a sistemas ANID
- **Diseno tecnico (arquitectura C4, modelo de datos, integraciones) / Diseno UI/UX (wireframes + prototipo navegable de pantallas clave)**: 25.0% agilizable — Generacion de variantes de layout con IA
- **Backend PHP 8 / Symfony (modernizacion y nuevas funcionalidades) / Scaffolding Symfony + estructura de proyecto + capa de datos (Doctrine Informix/Postgres)**: 50.0% agilizable — Boilerplate Symfony autogenerable
- **Backend PHP 8 / Symfony (modernizacion y nuevas funcionalidades) / Modulo presentacion de informes academicos por becario (CRUD + versionado + estados)**: 35.0% agilizable — Logica de estados especifica; CRUD acelerable con IA
- **Backend PHP 8 / Symfony (modernizacion y nuevas funcionalidades) / Modulo revision de informes (asignacion a revisores, workflow de aprobacion/rechazo)**: 30.0% agilizable — Workflow custom; IA ayuda con tests y boilerplate
- **Backend PHP 8 / Symfony (modernizacion y nuevas funcionalidades) / Modulo observaciones y subsanaciones (ciclo iterativo, notificacion, historico)**: 30.0% agilizable — Ciclo de subsanacion con reglas de negocio ANID
- **Backend PHP 8 / Symfony (modernizacion y nuevas funcionalidades) / Consulta de resultados + trazabilidad / auditoria de actuaciones**: 40.0% agilizable — Audit trail estandar
- **Backend PHP 8 / Symfony (modernizacion y nuevas funcionalidades) / Autenticacion / perfiles ANID (SSO institucional) + RBAC**: 25.0% agilizable — Integracion con IdP ANID requiere coordinacion humana
- **Frontend Angular 16+ / Setup Angular + routing + layout institucional + guards + interceptors**: 50.0% agilizable — Scaffolding Angular acelerable
- **Frontend Angular 16+ / Pantallas becario (listado, presentacion informe, carga adjuntos, estado)**: 35.0% agilizable — Formularios complejos con validaciones
- **Frontend Angular 16+ / Pantallas revisor (bandeja, revision, observaciones, aprobacion)**: 35.0% agilizable — UI de workflow
- **Frontend Angular 16+ / Pantallas consulta de resultados + reportes / exports**: 40.0% agilizable — Tablas + filtros estandar
- **Frontend Angular 16+ / Accesibilidad (Ley 21.180) + i18n + responsive**: 30.0% agilizable — Checklist WCAG asistido con IA
- **Integraciones con sistemas institucionales ANID / Integracion con sistema de becas / fuente de datos de becarios**: 15.0% agilizable — Documentacion legacy puede ser pobre
- **Integraciones con sistemas institucionales ANID / Integracion con servicios de notificacion / mail institucional**: 30.0% agilizable — API conocidas, boilerplate acelerable
- **Integraciones con sistemas institucionales ANID / Manejo de errores, reintentos y trazabilidad de transacciones**: 30.0% agilizable — Patrones de resiliencia conocidos
- **Migracion de datos legacy (Informix a Postgres) / Analisis de datos legacy en Informix + mapeo semantico**: 20.0% agilizable — Analisis humano del dato real
- **Migracion de datos legacy (Informix a Postgres) / Scripts ETL + validacion + reconciliacion de datos**: 40.0% agilizable — Scripting ETL acelerable
- **QA y pruebas / Plan de pruebas + casos funcionales + regresion**: 30.0% agilizable — Generacion de casos a partir de HUs
- **QA y pruebas / Pruebas unitarias backend + frontend (cobertura)**: 50.0% agilizable — IA genera unit tests desde codigo
- **QA y pruebas / Pruebas de integracion + aceptacion con areas usuarias ANID**: 15.0% agilizable — Coordinacion humana
- **QA y pruebas / Ajustes y correcciones derivados de pruebas**: 30.0% agilizable — Bug fixing clasico
- **Puesta en produccion y soporte inicial / CI/CD en Jenkins + control de versiones Kallithea**: 30.0% agilizable — Templates CI/CD acelerables
- **Puesta en produccion y soporte inicial / Plan de despliegue + rollback + respaldo**: 20.0% agilizable — Coordinacion con infra ANID
- **Puesta en produccion y soporte inicial / Despliegue productivo + estabilizacion + soporte inicial**: 10.0% agilizable — Coordinacion humana con equipos ANID
- **Documentacion, transferencia y capacitacion / Documentacion tecnica (arquitectura, API, modelo datos) — incrementada por transferencia de codigo fuente**: 50.0% agilizable — Generacion desde codigo + templates
- **Documentacion, transferencia y capacitacion / Manual de usuario + manuales operativos**: 45.0% agilizable — Templates + capturas asistidas
- **Documentacion, transferencia y capacitacion / Handover formal + sesiones de traspaso a equipo tecnico ANID — incrementado por transferencia de codigo fuente**: 15.0% agilizable — Sesiones humanas
- **Documentacion, transferencia y capacitacion / Capacitacion a usuarios finales designados por ANID**: 10.0% agilizable — Sesiones humanas
- **Gestion de proyecto y ceremonias Scrum / Scrum Master / PM (ceremonias, Jira, coordinacion con equipo ANID en modalidad factoria mixta)**: 20.0% agilizable — Minutas e informes asistidos con IA
- **Gestion de proyecto y ceremonias Scrum / Reuniones + demos + validaciones con stakeholders ANID**: 10.0% agilizable — Humano


Reduccion total estimada: **471h** (bajo) / **748h** (alto).

## Sugerencias de precio al partner

Rangos en USD sobre el precio base KLG:

| Margen | USD bajo | USD alto |
|---|---|---|
| +15% | $38640.00 | $61042.00 |
| +20% | $40320.00 | $63696.00 |
| +25% | $42000.00 | $66350.00 |


## Analisis competitivo del precio del pliego

**Modelo:** aplicamos la formula del partner (ratio fijo sobre lo que le paga a KLG). Del techo del pliego se descuentan KLG (horas promedio × rate × TC), impuestos e importe del partner. Lo que sobra es el **margen competitivo** — cuanto podemos bajar el precio de la oferta y seguir cerrando los numeros con la formula pactada.

**Horas KLG (promedio):** 2167 h ≡ **1026.47 UF** al rate KLG × TC vigente.

| Concepto | Valor (UF) | % del total |
|---|---:|---:|
| Total de la licitacion | 1264.00 | 100.0% |
| — KLG (horas promedio × rate) | 1026.47 | 81.2% |
| — Impuestos (20% del total) | 252.80 | 20.0% |
| — Partner (42.9% de KLG) | 439.95 | 34.8% |
| = **Suma comprometida** | **1719.22** | **136.0%** |
| = **Margen competitivo** | **-455.22** | **-36.0%** |

Sin margen competitivo: la suma KLG + impuestos + partner (136.0%) supera el 100% del techo del pliego. Descartar u obtener descuento del partner.

_TC USD → UF: 0.0237._



## Analisis competitivo — Escenario SDD (Specification-Driven Development)

**Metodo:** aplicamos el metodo SDD KLG (ver `catalogo/sdd-klg.md`): SDDs formales por dominio → codigo generado + verificado desde spec → docs son los SDDs mismos. La reduccion se aplica **tarea por tarea** en base al campo `sdd_reduccion_pct` que el estimador asigna, condicionado por bloqueantes del pliego.

**Estado de viabilidad SDD:** `restringido` (factor de ahorro aplicable: **90%**)

**Bloqueantes detectados en el pliego:**
- B4: metodologia Scrum/Kanban con sprints, ceremonias y Jira institucional obligatoria (fuente: TDR pagina 3 'Enfoque metodologico' + pagina 4 'Stack tecnologico - Metodologia')
- B5: confidencialidad estricta de toda informacion ANID, con prohibicion de copiar y obligacion de devolver/destruir backups (fuente: TDR paginas 5-6 seccion 7 'Politica de confidencialidad' + Resolucion Exenta N°5349/2011)
- B3: documentacion y entregables en formatos institucionales por fases con anexos N°4 a N°7 (fuente: TDR paginas 7-8 'Planificacion de Fases' + Anexos)


> ⚠ **SDD SANITY WARNING**
>
> Con SDD la suma comprometida sigue superando el techo del pliego.

### Comparativa Tradicional vs SDD

| Concepto | Tradicional | SDD | Ahorro |
|---|---:|---:|---:|
| Horas KLG (promedio) | 2167 h | 1635 h | **-532 h (24.6%)** |
| KLG en UF | 1026.47 | 774.46 | -252.02 |
| Suma comprometida | 1719.22 (136.0%) | 1359.19 (107.5%) | — |
| **Margen competitivo** | **-455.22 (-36.0%)** | **-95.19 (-7.5%)** | — |

### Descomposicion del escenario SDD

| Concepto | Valor (UF) | % del total |
|---|---:|---:|
| Total de la licitacion | 1264.00 | 100.0% |
| — KLG SDD (horas reducidas × rate) | 774.46 | 61.3% |
| — Impuestos (20% del total) | 252.80 | 20.0% |
| — Partner (42.9% de KLG SDD) | 331.93 | 26.3% |
| = **Suma comprometida SDD** | **1359.19** | **107.5%** |
| = **Margen competitivo SDD** | **-95.19** | **-7.5%** |

Escenario SDD sin margen (-7.5%). El metodo SDD no alcanza para cerrar la ecuacion; revisar bloqueantes o combinar con otras palancas (ratio partner, rate).

### Semaforo doble

- **Tradicional:** -36.0% margen — no viable
- **SDD:** -7.5% margen — no viable

_Nota del estimador sobre SDD:_ SDD aplicable con restricciones: la metodologia Scrum obligatoria y los formatos institucionales no bloquean SDD pero obligan a re-formatear outputs. La confidencialidad estricta sobre informacion ANID podria restringir el uso de IA generativa externa para procesar specs con datos sensibles — mitigable usando IA local sobre specs anonimizadas. Ahorro bruto esperado ~25-35% (perfil 'rediseno + migracion de dominio conocido'); con el factor 0.9 por restriccion queda neto ~22-32%. Palancas mas fuertes: documentacion tecnica y manuales (los SDDs son la documentacion), tests unitarios desde invariantes del domain model y scaffolding Symfony/Angular desde contratos API.



## Viabilidad

- **Numerica (rate vs costo):** viable
- **Cualitativa (subagent):** no-viable
  - Razones: El TDR (pagina 9, Requerimientos tecnicos minimos punto 1) exige que el equipo tenga 'disponibilidad de trabajar en dependencias de ANID si es requerido' como condicion de admisibilidad. Es derecho unilateral de ANID y choca con la restriccion estructural de KLG de operar 100% remoto desde Argentina. Ademas, la 'modalidad de factoria mixta' refuerza la expectativa de co-presencia operacional con el equipo interno ANID. Se aplica la regla dura de presencialidad y se descarta la licitacion. En lo demas el alcance es viable tecnicamente: stack conocido (Angular + Symfony + Postgres), plazo 6 meses ajustado pero factible para un equipo de 2 personas, y UF 1.264 esta dentro del tramo del Convenio Marco.
  - Sugerencias: Negociar con el oferente formal chileno un modelo donde KLG opera 100% remoto y el oferente cubre eventuales presencias puntuales en ANID. Si no es posible, declinar.
  

## Supuestos (visibles al partner)

- El TDR exige entrega de codigo fuente, documentacion y capacitacion al cierre: se contempla +10-15% en documentacion y handover.
- Stack obligatorio: Angular 16+, PHP 8 Symfony 5+, Informix (actual) y Postgres (nueva). Equipo acreditara experiencia en todos.
- Modalidad de factoria mixta: integracion con equipos ANID, uso de Jira, Kallithea, Jenkins institucionales.
- Autenticacion / perfiles reutilizan componentes institucionales ANID disponibles.
- ANID valida product backlog, HUs y criterios de aceptacion antes del desarrollo de cada sprint.
- Pago por hitos (30/25/25/20%) coherente con las 4 fases del TDR.
- Garantia de fiel cumplimiento 5% con vigencia 90 dias post termino.


## Supuestos internos KLG (no compartidos)

- Modelado como proyecto llave en mano con pago por hitos; la bolsa de UF 1.264 se trata como precio fijo.
- Rate KLG USD 20/h al partner; margen minimo 25%. UF/CLP 41.065,38 al 2026-10-28.
- KLG actua como subcontratista de un oferente formal chileno que cumple la experiencia local (10/5/4 proyectos) y aporta los perfiles con certificaciones acreditables.
- Transferencia de codigo fuente + IP: documentacion reforzada pero sin retrabajos si repo esta en Kallithea institucional desde el dia 1.
- SDD aplicable como motor interno: ahorro bruto ~25-35% recortado por metodologia Scrum obligatoria y confidencialidad estricta.


## Riesgos (visibles al partner)

- La migracion de Informix a Postgres puede sacar a la luz inconsistencias en los datos legacy, con impacto en cronograma.
- Equipo minimo exige 2 o mas certificaciones vigentes por profesional (Design Thinking, Lean Design, LabGob, UX, Scrum para el Analista; Angular/Symfony, DevOps/CI-CD, Scrum para el Dev): perfil escaso en el mercado.
- Multas: 1% diario con tope 10% por hito y 20% en hito final; multa 20% por no reparar fallas post-implementacion.
- Metodologia Scrum obligatoria y uso de Jira institucional: ceremonias y ritmo marcado por ANID.
- Experiencia del oferente: 10 proyectos de desarrollo, 5 de integracion y 4 en sector publico en los ultimos 5 anos, acreditable por factura.
- 6 meses de plazo son ajustados para cubrir levantamiento + rediseno + desarrollo + integracion + pruebas + puesta en produccion de un sistema legacy.


## Riesgos internos KLG (no compartidos)

- requerimiento de presencialidad no compatible con KLG (equipo remoto en Argentina) — referencia: TDR pagina 9, Modalidad de evaluacion, Requerimientos tecnicos minimos (1): 'dos profesionales con dedicacion exclusiva y disponibilidad de trabajar en dependencias de ANID si es requerido'. Es derecho unilateral de ANID.
- Modalidad 'factoria mixta' con integracion operacional al equipo interno ANID aumenta la expectativa de co-presencia; dificil de defender como 100% remoto.
- Dedicacion exclusiva de los 2 perfiles por 6 meses: imposibilita reutilizar personas entre proyectos; alto costo de oportunidad.
- El TDR prohibe que los profesionales asignados esten en otros contratos vigentes con ANID sin autorizacion expresa.
- UF 1.264 en 6 meses para rediseno + modernizacion de un legacy con Informix es ajustado si aparecen integraciones no documentadas.
- Multas acumulables hasta 30% del contrato pueden erosionar el margen si hay deslizamientos.


## Transferencia de codigo fuente / IP

> El contrato exige transferencia de código fuente y propiedad intelectual al cliente al finalizar.
>
> **Impacto en estimacion:** mayor esfuerzo de documentacion tecnica, handover formal y capacitacion (~+10-15% en modulos de documentacion y capacitacion).
