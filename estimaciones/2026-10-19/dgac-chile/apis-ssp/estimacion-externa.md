# Estimacion — dgac-chile

**Fecha:** 2026-10-19

## Resumen

DGAC Chile (organismo militar/aviacion) requiere desarrollar 4 APIs REST (Licencias, Empresas, Aerodromos, Aeronaves) sobre Java 17 + Spring Boot 3.4 + Keycloak/OAuth2, apoyadas en una BD de integracion que consolida informacion desde 5 fuentes institucionales (SIPA, CUBO, SAC, OSCAR, ARSV). El plazo es muy ajustado (30 dias, hito unico) y el presupuesto es minusculo (CLP 8.78M IVA incluido, ~USD 9k) para el scope real que incluye ETL/scheduler, modelo de conciliacion, CI/CD institucional (GitLab, Jenkins, SonarQube, Dependency Track, Instana, OWASP ZAP) y cesion total de IP. Ademas el pliego habilita presencialidad unilateral en dependencias DGAC (bloqueo estructural para KLG).

## Compromiso de esfuerzo por modulo



| Modulo | Horas | Perfiles asignados |
|--------|-------|--------------------|
| Setup, arquitectura e integracion CI/CD institucional | 102 | backend-sr, devops |
| BD de integracion (modelo staging + conciliacion + consolidado) | 130 | backend-sr, backend-ssr |
| ETL/Integracion de datos multi-fuente (SIPA, CUBO, SAC, OSCAR, ARSV) | 200 | backend-sr |
| Scheduler y automatizacion de procesos batch | 52 | backend-ssr, backend-sr |
| Seguridad (Spring Security + OAuth2 + Keycloak + JWT) | 84 | backend-sr |
| API Licencias y Habilitaciones | 42 | backend-ssr |
| API Empresas | 42 | backend-ssr |
| API Aerodromos | 30 | backend-ssr |
| API Aeronaves | 42 | backend-ssr |
| Testing y QA (unit + integracion + SonarQube + OWASP ZAP) | 132 | qa |
| Documentacion, entregables y handover | 124 | backend-ssr, backend-sr, devops |
| Gestion de proyecto y coordinacion | 84 | pm |
| **Total** | **1064** | |

## Alcance por modulo


### Setup, arquitectura e integracion CI/CD institucional

- Scaffolding Spring Boot 3.4.4 + Java 17, estructura Maven multimodulo, config inicial
- Integracion con pipeline institucional DGAC (GitLab, Jenkins, Artifactory, SonarQube, DependencyTrack, Instana, OWASP ZAP)
- Diseno de arquitectura tecnica y decisiones (ADRs, diagramas de componentes)
- Configuracion GitFlow + ramas + politicas de commit segun estandar DGAC


### BD de integracion (modelo staging + conciliacion + consolidado)

- Diseno modelo fisico: tablas staging por fuente, estructuras de conciliacion, tablas consolidadas
- Migraciones Flyway/Liquibase + scripts creacion + indices optimizados
- Trazabilidad de origen de datos (metadata, timestamps, source hash)
- Reglas de negocio para conciliacion y matching entre fuentes (RUT/DNI, codigos OACI, matricula)


### ETL/Integracion de datos multi-fuente (SIPA, CUBO, SAC, OSCAR, ARSV)

- Analisis y levantamiento de esquemas, conectividad y permisos para las 5 fuentes institucionales
- Conectores de extraccion SIPA (PostgreSQL) — fuente principal para Licencias
- Conectores de extraccion CUBO, SAC, OSCAR, ARSV (fuentes para Empresas, Aerodromos, Aeronaves)
- Pipeline de transformacion + normalizacion + validacion + matching + persistencia consolidada


### Scheduler y automatizacion de procesos batch

- Scheduler Spring (@Scheduled o Quartz) con registro de ejecucion y control de errores
- Mecanismo de reproceso y recuperacion ante fallos


### Seguridad (Spring Security + OAuth2 + Keycloak + JWT)

- Configuracion OAuth2 Resource Server + validacion JWT contra Keycloak institucional
- RBAC a nivel endpoint + politicas de acceso por rol
- Hardening segun ANEXO B/C/D (OWASP ZAP, umbrales SonarQube, gestion de alertas)


### API Licencias y Habilitaciones

- GET /api/licencias (rutDni + numeroLicencia) + modelo de respuesta + agregacion habilitaciones
- Logica de seleccion de vigencia mas reciente + manejo de titulares homonimos


### API Empresas

- GET /api/empresas con filtros y paginacion sobre catalogo consolidado
- Reglas de conciliacion especificas de empresas (nombre fantasia vs razon social, RUT)


### API Aerodromos

- GET /api/aerodromos/{codigoOaci} + modelo de respuesta consolidado
- Validaciones de codigo OACI y manejo de errores 404/400


### API Aeronaves

- GET /api/aeronaves con filtros (nacional/internacional) + paginacion
- Normalizacion matriculas + merge entre fuentes OSCAR / ARSV


### Testing y QA (unit + integracion + SonarQube + OWASP ZAP)

- Tests unitarios con JUnit 5 + Mockito (cobertura segun umbrales SonarQube)
- Tests de integracion con TestContainers (PostgreSQL, Keycloak)
- QA funcional end-to-end contra ambientes DGAC + validacion con contraparte


### Documentacion, entregables y handover

- Documentacion Swagger/SpringDoc OpenAPI segun estandar DGAC
- Manuales de usuario, sistema e instalacion
- Checklist ANEXO B + informe de cumplimiento de requerimientos no funcionales
- Transferencia formal de codigo + sesiones de handover al equipo TIC DGAC (cesion IP)
- Puesta en produccion coordinada con infra DGAC + certificado de conformidad


### Gestion de proyecto y coordinacion

- PM + Scrum master + coordinacion con contraparte DGAC durante los 30 dias
- Reuniones, refinamientos y demos con contraparte TIC + Logistica DGAC



## Supuestos

- El cliente provee acceso VPN a ambientes de desarrollo y a las 5 fuentes de datos (SIPA, CUBO, SAC, OSCAR, ARSV) desde el dia 1.
- La contraparte tecnica de DGAC esta disponible para validar reglas de conciliacion y resolver dudas sobre el dominio aeronautico en tiempos razonables.
- El equipo Keycloak institucional habilita el client registrado + roles necesarios antes del inicio de desarrollo de seguridad.
- El Convenio Marco 2239-19-LR23 aplica descuento por tramo UTM — el precio final al cliente se calcula sobre el precio base con descuento.
- El pliego exige cesion total de propiedad intelectual + transferencia de codigo fuente al finalizar (incluye manuales, scripts BD, inventario de componentes de terceros).
- Reuniones virtuales via Teams/Meet son aceptadas; sesiones de levantamiento, demos y handover se ejecutan en modalidad remota.
- El equipo debe cumplir horario administrativo DGAC (8:30 a 17:30 hora Chile) para las instancias de coordinacion.


## Riesgos

- Plazo muy ajustado (30 dias corridos para un hito unico que incluye BD de integracion + ETL multi-fuente + 4 APIs + seguridad + CI/CD institucional + documentacion).
- Integracion con 5 fuentes institucionales con documentacion limitada (CUBO, SAC, OSCAR, ARSV) puede generar retrabajos si las queries de referencia no estan completas.
- El stack de CI/CD institucional (GitLab, Jenkins, SonarQube, DependencyTrack, Instana, Artifactory, OWASP ZAP) requiere adaptacion a politicas DGAC que suelen demandar iteracion.
- Multas por incumplimiento de hitos: 1% por dia de retraso con tope 20% del hito final; superar 30 dias habilita termino anticipado del contrato.
- Umbrales de calidad SonarQube y OWASP ZAP institucionales pueden gatillar iteraciones adicionales no previstas.
- Garantia de 6 meses implica reservar capacidad para subsanar defectos sin cargo adicional.
