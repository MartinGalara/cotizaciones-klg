# Estimacion — anid-chile

**Fecha:** 2026-10-28

## Resumen

Modernizacion del Sistema de Informes Academicos en Linea (SIAL) de ANID para seguimiento tecnico de becarios: levantamiento AS IS/TO BE, rediseno, desarrollo Angular 16+ / PHP 8 Symfony, integracion con autenticacion ANID y sistemas institucionales, migracion desde Informix hacia Postgres, pruebas, puesta en produccion y transferencia. Plazo 6 meses, pago por hitos (30/25/25/20%). Factoria mixta con equipo interno ANID. El TDR autoriza expresamente a ANID a solicitar trabajo en sus dependencias, lo que choca con la operacion 100% remota de KLG.

## Compromiso de esfuerzo por modulo



| Modulo | Horas | Perfiles asignados |
|--------|-------|--------------------|
| Analisis y levantamiento (AS IS / TO BE) | 225 | ux, pm |
| Diseno tecnico (arquitectura C4, modelo de datos, integraciones) | 240 | backend-sr, ux |
| Backend PHP 8 / Symfony (modernizacion y nuevas funcionalidades) | 368 | backend-sr, backend-ssr |
| Frontend Angular 16+ | 292 | frontend-sr, frontend-ssr |
| Integraciones con sistemas institucionales ANID | 128 | backend-sr, backend-ssr |
| Migracion de datos legacy (Informix a Postgres) | 100 | backend-sr, backend-ssr |
| QA y pruebas | 212 | qa, fullstack-ssr |
| Puesta en produccion y soporte inicial | 120 | devops |
| Documentacion, transferencia y capacitacion | 172 | fullstack-sr, fullstack-ssr, ux |
| Gestion de proyecto y ceremonias Scrum | 310 | pm |
| **Total** | **2167** | |

## Alcance por modulo


### Analisis y levantamiento (AS IS / TO BE)

- Levantamiento de necesidades con becarios, revisores DTP y stakeholders ANID
- Modelamiento procesos AS IS (presentacion, revision, observacion, subsanacion, seguimiento informes)
- Modelamiento procesos TO BE + journey map becario y revisor
- Backlog, historias de usuario y criterios de aceptacion (validados por ANID)


### Diseno tecnico (arquitectura C4, modelo de datos, integraciones)

- Arquitectura C4 (contexto, contenedores, componentes) alineada al stack ANID
- Diseno modelo conceptual + fisico (migracion Informix a Postgres, mapeo de entidades)
- Diseno de API REST (contratos OpenAPI, errores, autenticacion)
- Especificacion de integraciones con sistemas institucionales ANID + autenticacion/perfiles
- Diseno UI/UX (wireframes + prototipo navegable de pantallas clave)


### Backend PHP 8 / Symfony (modernizacion y nuevas funcionalidades)

- Scaffolding Symfony + estructura de proyecto + capa de datos (Doctrine Informix/Postgres)
- Modulo presentacion de informes academicos por becario (CRUD + versionado + estados)
- Modulo revision de informes (asignacion a revisores, workflow de aprobacion/rechazo)
- Modulo observaciones y subsanaciones (ciclo iterativo, notificacion, historico)
- Consulta de resultados + trazabilidad / auditoria de actuaciones
- Autenticacion / perfiles ANID (SSO institucional) + RBAC


### Frontend Angular 16+

- Setup Angular + routing + layout institucional + guards + interceptors
- Pantallas becario (listado, presentacion informe, carga adjuntos, estado)
- Pantallas revisor (bandeja, revision, observaciones, aprobacion)
- Pantallas consulta de resultados + reportes / exports
- Accesibilidad (Ley 21.180) + i18n + responsive


### Integraciones con sistemas institucionales ANID

- Integracion con sistema de becas / fuente de datos de becarios
- Integracion con servicios de notificacion / mail institucional
- Manejo de errores, reintentos y trazabilidad de transacciones


### Migracion de datos legacy (Informix a Postgres)

- Analisis de datos legacy en Informix + mapeo semantico
- Scripts ETL + validacion + reconciliacion de datos


### QA y pruebas

- Plan de pruebas + casos funcionales + regresion
- Pruebas unitarias backend + frontend (cobertura)
- Pruebas de integracion + aceptacion con areas usuarias ANID
- Ajustes y correcciones derivados de pruebas


### Puesta en produccion y soporte inicial

- CI/CD en Jenkins + control de versiones Kallithea
- Plan de despliegue + rollback + respaldo
- Despliegue productivo + estabilizacion + soporte inicial


### Documentacion, transferencia y capacitacion

- Documentacion tecnica (arquitectura, API, modelo datos) — incrementada por transferencia de codigo fuente
- Manual de usuario + manuales operativos
- Handover formal + sesiones de traspaso a equipo tecnico ANID — incrementado por transferencia de codigo fuente
- Capacitacion a usuarios finales designados por ANID


### Gestion de proyecto y ceremonias Scrum

- Scrum Master / PM (ceremonias, Jira, coordinacion con equipo ANID en modalidad factoria mixta)
- Reuniones + demos + validaciones con stakeholders ANID



## Supuestos

- El TDR exige entrega de codigo fuente, documentacion y capacitacion al cierre: se contempla +10-15% en documentacion y handover.
- Stack obligatorio: Angular 16+, PHP 8 Symfony 5+, Informix (actual) y Postgres (nueva). Equipo acreditara experiencia en todos.
- Modalidad de factoria mixta: integracion con equipos ANID, uso de Jira, Kallithea, Jenkins institucionales.
- Autenticacion / perfiles reutilizan componentes institucionales ANID disponibles.
- ANID valida product backlog, HUs y criterios de aceptacion antes del desarrollo de cada sprint.
- Pago por hitos (30/25/25/20%) coherente con las 4 fases del TDR.
- Garantia de fiel cumplimiento 5% con vigencia 90 dias post termino.


## Riesgos

- La migracion de Informix a Postgres puede sacar a la luz inconsistencias en los datos legacy, con impacto en cronograma.
- Equipo minimo exige 2 o mas certificaciones vigentes por profesional (Design Thinking, Lean Design, LabGob, UX, Scrum para el Analista; Angular/Symfony, DevOps/CI-CD, Scrum para el Dev): perfil escaso en el mercado.
- Multas: 1% diario con tope 10% por hito y 20% en hito final; multa 20% por no reparar fallas post-implementacion.
- Metodologia Scrum obligatoria y uso de Jira institucional: ceremonias y ritmo marcado por ANID.
- Experiencia del oferente: 10 proyectos de desarrollo, 5 de integracion y 4 en sector publico en los ultimos 5 anos, acreditable por factura.
- 6 meses de plazo son ajustados para cubrir levantamiento + rediseno + desarrollo + integracion + pruebas + puesta en produccion de un sistema legacy.
