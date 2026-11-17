# Estimacion interna KLG — dgac-chile

**Fecha:** 2026-10-19
**Modelo comercial detectado:** proyecto
**Moneda original de la licitacion:** CLP
**Tipo de cambio usado:** 2026-10-13 (⚠ 6 dias de antiguedad)

> ⚠ **SANITY CHECK PRESUPUESTO FALLADO**
>
> Suma comprometida (31324627.74 CLP, 356.6%) supera el techo del pliego (8784982.00). La formula no cierra — KLG + impuestos + partner (a ratio configurado) excede lo disponible.

## Resumen ejecutivo

DGAC Chile (organismo militar/aviacion) requiere desarrollar 4 APIs REST (Licencias, Empresas, Aerodromos, Aeronaves) sobre Java 17 + Spring Boot 3.4 + Keycloak/OAuth2, apoyadas en una BD de integracion que consolida informacion desde 5 fuentes institucionales (SIPA, CUBO, SAC, OSCAR, ARSV). El plazo es muy ajustado (30 dias, hito unico) y el presupuesto es minusculo (CLP 8.78M IVA incluido, ~USD 9k) para el scope real que incluye ETL/scheduler, modelo de conciliacion, CI/CD institucional (GitLab, Jenkins, SonarQube, Dependency Track, Instana, OWASP ZAP) y cesion total de IP. Ademas el pliego habilita presencialidad unilateral en dependencias DGAC (bloqueo estructural para KLG).

## Totales estimados por KLG

| Concepto | Bajo | Alto | Compromiso al partner |
|---|---|---|---|
| Horas hombre | 820 | 1308 | 820 |
| Horas con IA | 571 | 913 | — |
| USD KLG al partner | $16400.00 | $26160.00 | — |
| Costo interno estimado | $10660.00 | $17004.00 | — |
| Monto en CLP (a TC oficial 973) | 15950640.00 | 25443216.00 | — |



## Vigencia

- Meses de desarrollo: **1**
- Meses de garantia tecnica: **6**


## Ahorro por IA (tareas agilizables)

- **Setup, arquitectura e integracion CI/CD institucional / Scaffolding Spring Boot 3.4.4 + Java 17, estructura Maven multimodulo, config inicial**: 55.0% agilizable — Scaffolding Spring Boot estandar, altamente agilizable con generadores
- **Setup, arquitectura e integracion CI/CD institucional / Integracion con pipeline institucional DGAC (GitLab, Jenkins, Artifactory, SonarQube, DependencyTrack, Instana, OWASP ZAP)**: 15.0% agilizable — Integracion con stack institucional cerrado, trial-and-error contra plataformas DGAC
- **Setup, arquitectura e integracion CI/CD institucional / Diseno de arquitectura tecnica y decisiones (ADRs, diagramas de componentes)**: 25.0% agilizable — Template de decisiones arquitectonicas pre-existente
- **Setup, arquitectura e integracion CI/CD institucional / Configuracion GitFlow + ramas + politicas de commit segun estandar DGAC**: 30.0% agilizable — Config estandar
- **BD de integracion (modelo staging + conciliacion + consolidado) / Diseno modelo fisico: tablas staging por fuente, estructuras de conciliacion, tablas consolidadas**: 30.0% agilizable — Diseno estructural, requiere analisis humano del dominio aeronautico
- **BD de integracion (modelo staging + conciliacion + consolidado) / Migraciones Flyway/Liquibase + scripts creacion + indices optimizados**: 50.0% agilizable — Scripts repetitivos agilizables desde el modelo
- **BD de integracion (modelo staging + conciliacion + consolidado) / Trazabilidad de origen de datos (metadata, timestamps, source hash)**: 35.0% agilizable — Patron estandar de audit metadata
- **BD de integracion (modelo staging + conciliacion + consolidado) / Reglas de negocio para conciliacion y matching entre fuentes (RUT/DNI, codigos OACI, matricula)**: 20.0% agilizable — Logica de dominio con casos borde reales del rubro aeronautico
- **ETL/Integracion de datos multi-fuente (SIPA, CUBO, SAC, OSCAR, ARSV) / Analisis y levantamiento de esquemas, conectividad y permisos para las 5 fuentes institucionales**: 10.0% agilizable — Requiere entrevistas y validacion con equipos duenos de cada fuente
- **ETL/Integracion de datos multi-fuente (SIPA, CUBO, SAC, OSCAR, ARSV) / Conectores de extraccion SIPA (PostgreSQL) — fuente principal para Licencias**: 25.0% agilizable — Queries ya definidas en el pliego pero adaptables
- **ETL/Integracion de datos multi-fuente (SIPA, CUBO, SAC, OSCAR, ARSV) / Conectores de extraccion CUBO, SAC, OSCAR, ARSV (fuentes para Empresas, Aerodromos, Aeronaves)**: 15.0% agilizable — Fuentes legacy, documentacion limitada en el pliego
- **ETL/Integracion de datos multi-fuente (SIPA, CUBO, SAC, OSCAR, ARSV) / Pipeline de transformacion + normalizacion + validacion + matching + persistencia consolidada**: 25.0% agilizable — Logica de conciliacion compleja con casos borde reales
- **Scheduler y automatizacion de procesos batch / Scheduler Spring (@Scheduled o Quartz) con registro de ejecucion y control de errores**: 40.0% agilizable — Patron estandar de scheduler
- **Scheduler y automatizacion de procesos batch / Mecanismo de reproceso y recuperacion ante fallos**: 25.0% agilizable — Logica custom con decisiones humanas sobre idempotencia
- **Seguridad (Spring Security + OAuth2 + Keycloak + JWT) / Configuracion OAuth2 Resource Server + validacion JWT contra Keycloak institucional**: 35.0% agilizable — Patron Spring Security conocido, config contra Keycloak DGAC requiere pruebas
- **Seguridad (Spring Security + OAuth2 + Keycloak + JWT) / RBAC a nivel endpoint + politicas de acceso por rol**: 40.0% agilizable — RBAC estandar sobre anotaciones Spring
- **Seguridad (Spring Security + OAuth2 + Keycloak + JWT) / Hardening segun ANEXO B/C/D (OWASP ZAP, umbrales SonarQube, gestion de alertas)**: 25.0% agilizable — Iteracion con herramientas DGAC
- **API Licencias y Habilitaciones / GET /api/licencias (rutDni + numeroLicencia) + modelo de respuesta + agregacion habilitaciones**: 50.0% agilizable — Endpoint REST con query ya definida en el pliego
- **API Licencias y Habilitaciones / Logica de seleccion de vigencia mas reciente + manejo de titulares homonimos**: 35.0% agilizable — Reglas de negocio especificas
- **API Empresas / GET /api/empresas con filtros y paginacion sobre catalogo consolidado**: 50.0% agilizable — Endpoint REST sobre tabla consolidada
- **API Empresas / Reglas de conciliacion especificas de empresas (nombre fantasia vs razon social, RUT)**: 30.0% agilizable — Reglas de dominio
- **API Aerodromos / GET /api/aerodromos/{codigoOaci} + modelo de respuesta consolidado**: 50.0% agilizable — Endpoint REST simple por path parameter
- **API Aerodromos / Validaciones de codigo OACI y manejo de errores 404/400**: 55.0% agilizable — Validaciones repetitivas
- **API Aeronaves / GET /api/aeronaves con filtros (nacional/internacional) + paginacion**: 50.0% agilizable — Endpoint REST sobre catalogo consolidado
- **API Aeronaves / Normalizacion matriculas + merge entre fuentes OSCAR / ARSV**: 30.0% agilizable — Reglas de dominio aeronautico
- **Testing y QA (unit + integracion + SonarQube + OWASP ZAP) / Tests unitarios con JUnit 5 + Mockito (cobertura segun umbrales SonarQube)**: 55.0% agilizable — Tests boilerplate agilizables
- **Testing y QA (unit + integracion + SonarQube + OWASP ZAP) / Tests de integracion con TestContainers (PostgreSQL, Keycloak)**: 40.0% agilizable — Setup estandar
- **Testing y QA (unit + integracion + SonarQube + OWASP ZAP) / QA funcional end-to-end contra ambientes DGAC + validacion con contraparte**: 15.0% agilizable — QA humano iterando con la contraparte DGAC
- **Documentacion, entregables y handover / Documentacion Swagger/SpringDoc OpenAPI segun estandar DGAC**: 55.0% agilizable — Swagger auto-generado + ajustes
- **Documentacion, entregables y handover / Manuales de usuario, sistema e instalacion**: 55.0% agilizable — Documentos redactados con asistencia de IA. Incluye uplift por transferencia IP
- **Documentacion, entregables y handover / Checklist ANEXO B + informe de cumplimiento de requerimientos no funcionales**: 40.0% agilizable — Checklist estructurado
- **Documentacion, entregables y handover / Transferencia formal de codigo + sesiones de handover al equipo TIC DGAC (cesion IP)**: 15.0% agilizable — Sesiones humanas + ajuste docs. Incluye uplift por transferencia de IP exigida
- **Documentacion, entregables y handover / Puesta en produccion coordinada con infra DGAC + certificado de conformidad**: 10.0% agilizable — Coordinacion real con equipo DGAC
- **Gestion de proyecto y coordinacion / PM + Scrum master + coordinacion con contraparte DGAC durante los 30 dias**: 10.0% agilizable — IA solo asiste en minutas e informes
- **Gestion de proyecto y coordinacion / Reuniones, refinamientos y demos con contraparte TIC + Logistica DGAC**: 5.0% agilizable — Coordinacion humana


Reduccion total estimada: **249h** (bajo) / **395h** (alto).

## Sugerencias de precio al partner

Rangos en USD sobre el precio base KLG:

| Margen | USD bajo | USD alto |
|---|---|---|
| +15% | $18860.00 | $30084.00 |
| +20% | $19680.00 | $31392.00 |
| +25% | $20500.00 | $32700.00 |


## Analisis competitivo del precio del pliego

**Modelo:** aplicamos la formula del partner (ratio fijo sobre lo que le paga a KLG). Del techo del pliego se descuentan KLG (horas promedio × rate × TC), impuestos e importe del partner. Lo que sobra es el **margen competitivo** — cuanto podemos bajar el precio de la oferta y seguir cerrando los numeros con la formula pactada.

**Horas KLG (promedio):** 1064 h ≡ **20696928.00 CLP** al rate KLG × TC vigente.

| Concepto | Valor (CLP) | % del total |
|---|---:|---:|
| Total de la licitacion | 8784982.00 | 100.0% |
| — KLG (horas promedio × rate) | 20696928.00 | 235.6% |
| — Impuestos (20% del total) | 1756996.40 | 20.0% |
| — Partner (42.9% de KLG) | 8870703.34 | 101.0% |
| = **Suma comprometida** | **31324627.74** | **356.6%** |
| = **Margen competitivo** | **-22539645.74** | **-256.6%** |

Sin margen competitivo: la suma KLG + impuestos + partner (356.6%) supera el 100% del techo del pliego. Descartar u obtener descuento del partner.

_TC USD → CLP: 972.6000._



## Analisis competitivo — Escenario SDD (Specification-Driven Development)

**Metodo:** aplicamos el metodo SDD KLG (ver `catalogo/sdd-klg.md`): SDDs formales por dominio → codigo generado + verificado desde spec → docs son los SDDs mismos. La reduccion se aplica **tarea por tarea** en base al campo `sdd_reduccion_pct` que el estimador asigna, condicionado por bloqueantes del pliego.

**Estado de viabilidad SDD:** `viable` (factor de ahorro aplicable: **100%**)

_No se detectaron bloqueantes SDD en el pliego._

> ⚠ **SDD SANITY WARNING**
>
> Con SDD la suma comprometida sigue superando el techo del pliego.

### Comparativa Tradicional vs SDD

| Concepto | Tradicional | SDD | Ahorro |
|---|---:|---:|---:|
| Horas KLG (promedio) | 1064 h | 702 h | **-362 h (34.0%)** |
| KLG en CLP | 20696928.00 | 13657249.20 | -7039678.80 |
| Suma comprometida | 31324627.74 (356.6%) | 21267742.61 (242.1%) | — |
| **Margen competitivo** | **-22539645.74 (-256.6%)** | **-12482760.61 (-142.1%)** | — |

### Descomposicion del escenario SDD

| Concepto | Valor (CLP) | % del total |
|---|---:|---:|
| Total de la licitacion | 8784982.00 | 100.0% |
| — KLG SDD (horas reducidas × rate) | 13657249.20 | 155.5% |
| — Impuestos (20% del total) | 1756996.40 | 20.0% |
| — Partner (42.9% de KLG SDD) | 5853497.01 | 66.6% |
| = **Suma comprometida SDD** | **21267742.61** | **242.1%** |
| = **Margen competitivo SDD** | **-12482760.61** | **-142.1%** |

Escenario SDD sin margen (-142.1%). El metodo SDD no alcanza para cerrar la ecuacion; revisar bloqueantes o combinar con otras palancas (ratio partner, rate).

### Semaforo doble

- **Tradicional:** -256.6% margen — no viable
- **SDD:** -142.1% margen — no viable

_Nota del estimador sobre SDD:_ Pliego 100% compatible con SDD: no prohibe IA generativa, no exige auditoria externa de codigo, no obliga metodologia especifica y la confidencialidad declarada aplica a datos productivos e informacion institucional (no limita el uso de specs internas KLG). El scope (4 APIs REST + modelo de datos + ETL) es ideal para SDD: contratos API con OpenAPI/SpringDoc, dominio con RN explicitas en el ANEXO A, tests derivables uno-a-uno. Ahorro global esperado 35-45% del total si el proyecto se ejecutara, con palancas mas fuertes en documentacion (60-70%), tests (50-60%) y endpoints CRUD/consulta (50-55%).



## Viabilidad

- **Numerica (rate vs costo):** viable
- **Cualitativa (subagent):** no-viable
  - Razones: Bloqueo estructural de presencialidad: el pliego autoriza a la DGAC a solicitar unilateralmente ejecucion presencial del mantenimiento evolutivo en sus dependencias (seccion 1.8 Condiciones del Servicio). KLG opera 100% remoto desde Argentina — descarte automatico por regla dura. Secundariamente, el presupuesto declarado (CLP 8.78M IVA incluido, ~USD 9k bruto) es ampliamente insuficiente para el scope real (BD de integracion con 5 fuentes + ETL + scheduler + 4 APIs + seguridad OAuth2/Keycloak + CI/CD institucional + documentacion + cesion IP + garantia 6 meses) en el plazo exigido (30 dias corridos).
  - Sugerencias: Si el partner puede negociar explicitamente la exclusion de la clausula de presencialidad (solo via remota VPN) y ampliar presupuesto/plazo, se podria reevaluar. Caso contrario, declinar.
  

## Supuestos (visibles al partner)

- El cliente provee acceso VPN a ambientes de desarrollo y a las 5 fuentes de datos (SIPA, CUBO, SAC, OSCAR, ARSV) desde el dia 1.
- La contraparte tecnica de DGAC esta disponible para validar reglas de conciliacion y resolver dudas sobre el dominio aeronautico en tiempos razonables.
- El equipo Keycloak institucional habilita el client registrado + roles necesarios antes del inicio de desarrollo de seguridad.
- El Convenio Marco 2239-19-LR23 aplica descuento por tramo UTM — el precio final al cliente se calcula sobre el precio base con descuento.
- El pliego exige cesion total de propiedad intelectual + transferencia de codigo fuente al finalizar (incluye manuales, scripts BD, inventario de componentes de terceros).
- Reuniones virtuales via Teams/Meet son aceptadas; sesiones de levantamiento, demos y handover se ejecutan en modalidad remota.
- El equipo debe cumplir horario administrativo DGAC (8:30 a 17:30 hora Chile) para las instancias de coordinacion.


## Supuestos internos KLG (no compartidos)

- Monto del pliego es CLP 8.784.982 IVA incluido (~CLP 7.38M neto / ~USD 7.6k) — scope real excede ampliamente este presupuesto. Opera como loss-leader o se cotiza entendiendo que no es viable salvo descuento imposible.
- Convenio Marco 2239-19-LR23 obliga a descuento por tramo UTM. Para esta cotizacion (entre 100 y 1000 UTM, tramo 2) hay que restar el porcentaje antes de calcular reservas.
- Participacion como subcontratista de un adjudicatario del Convenio Marco — KLG no esta inscrito directamente.
- El margen interno exigido (25%) dificilmente se alcanza con el presupuesto declarado dado el scope. Candidata a declinar u ofrecer alcance reducido explicito.


## Riesgos (visibles al partner)

- Plazo muy ajustado (30 dias corridos para un hito unico que incluye BD de integracion + ETL multi-fuente + 4 APIs + seguridad + CI/CD institucional + documentacion).
- Integracion con 5 fuentes institucionales con documentacion limitada (CUBO, SAC, OSCAR, ARSV) puede generar retrabajos si las queries de referencia no estan completas.
- El stack de CI/CD institucional (GitLab, Jenkins, SonarQube, DependencyTrack, Instana, Artifactory, OWASP ZAP) requiere adaptacion a politicas DGAC que suelen demandar iteracion.
- Multas por incumplimiento de hitos: 1% por dia de retraso con tope 20% del hito final; superar 30 dias habilita termino anticipado del contrato.
- Umbrales de calidad SonarQube y OWASP ZAP institucionales pueden gatillar iteraciones adicionales no previstas.
- Garantia de 6 meses implica reservar capacidad para subsanar defectos sin cargo adicional.


## Riesgos internos KLG (no compartidos)

- requerimiento de presencialidad no compatible con KLG (equipo remoto en Argentina) — referencia: seccion 1.8 CONDICIONES DEL SERVICIO punto 1 (horario de trabajo) del TDR: 'la DGAC podra solicitar su ejecucion de forma presencial en dependencias de la DGAC o en modalidad via remota a traves de una VPN'. Es derecho unilateral del cliente para mantenimiento evolutivo.
- Horario 8:30 a 17:30 hora Chile — compatible con AR en huso de verano pero genera friccion operativa.
- Garantia 6 meses post-conformidad obliga a reservar capacidad del equipo original para subsanar sin cargo.
- Monto en CLP implica exposicion cambiaria; si CLP se devalua vs USD durante los 30 dias + 6 meses de garantia, el margen interno real baja.
- Si el adjudicatario del convenio marco negocia honorarios a KLG debajo del rate interno, el proyecto pasa a sub-costo rapidamente.


## Transferencia de codigo fuente / IP

> El contrato exige transferencia de código fuente y propiedad intelectual al cliente al finalizar.
>
> **Impacto en estimacion:** mayor esfuerzo de documentacion tecnica, handover formal y capacitacion (~+10-15% en modulos de documentacion y capacitacion).
