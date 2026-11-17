# Estimacion — sag-chile

**Fecha:** 2026-09-06

## Resumen

Desarrollo de 8 mejoras funcionales sobre el Sistema de Subdivision de Predios Rusticos (SPR) del SAG, incluyendo integracion con la plataforma SUPER, nuevo SSO institucional, firma electronica de resoluciones, integracion con mecanismo de IA proporcionado por el SAG y validacion de pagos contra Portal de Pagos. Stack impuesto: NodeJS + Angular + SQL Server + microservicios en Kubernetes, gestionado en Azure DevOps del SAG. Metodologia agil (Scrum) obligatoria. Plazo 8 meses, dos hitos (70/30). Presupuesto 1400 UF IVA incluido.

## Compromiso de esfuerzo por modulo



| Modulo | Horas | Perfiles asignados |
|--------|-------|--------------------|
| A. Integracion SPR - SUPER | 242 | backend-sr, frontend-ssr, qa |
| B. Cambio de mecanismo de autenticacion institucional (SSO) | 100 | backend-sr, frontend-ssr, qa |
| C. Reasignacion de solicitudes entre funcionarios | 74 | backend-ssr, frontend-ssr, qa |
| D. Generacion y firma electronica de resoluciones | 200 | backend-sr, backend-ssr, frontend-ssr, qa |
| E. Retroceso de solicitudes a etapa anterior | 80 | backend-sr, backend-ssr, frontend-ssr, qa |
| F. Restriccion / optimizacion visualizacion de auditoria | 55 | backend-sr, frontend-ssr, qa |
| G. Validacion documental mediante IA (mecanismo SAG) | 132 | backend-sr, backend-ssr, frontend-ssr, qa |
| H. Registro y validacion de pagos manuales (SPS + Portal de Pagos) | 118 | backend-sr, backend-ssr, frontend-ssr, qa |
| Overhead de proyecto (setup, kick off, ceremonias, coordinacion) | 334 | pm, devops |
| Aseguramiento de calidad (QA propio proveedor) | 282 | qa |
| Documentacion, despliegue y garantia | 226 | backend-sr, backend-ssr, devops, fullstack-ssr |
| **Total** | **1843** | |

## Alcance por modulo


### A. Integracion SPR - SUPER

- Analisis funcional de estados, secuencialidad y responsables SUPER; lineamientos SAG
- Diseno de contratos API de integracion (OpenAPI) SPR<->SUPER
- Implementacion microservicio de integracion (envio de estados, actualizacion de avance)
- Envio del acto administrativo final firmado a SUPER (payload + evidencia)
- Consistencia y trazabilidad de la informacion intercambiada (retries, idempotencia, logs)
- Ajustes en front SPR para reflejar estados/avance interoperables
- Pruebas de integracion end-to-end contra ambientes SUPER (mock/QA)


### B. Cambio de mecanismo de autenticacion institucional (SSO)

- Analisis del nuevo IdP institucional SAG y mapeo con perfiles/permisos existentes
- Implementacion de flujo SSO (OAuth/SAML) en backend NodeJS
- Ajustes en frontend Angular (login, callback, refresh, guards)
- Migracion y compatibilidad con perfiles y permisos vigentes; continuidad operativa
- Pruebas funcionales y de seguridad del nuevo SSO


### C. Reasignacion de solicitudes entre funcionarios

- Diseno funcional y modelo de datos (motivo, historico, actor, timestamp)
- Endpoint reasignacion + validaciones de rol/permiso
- Registro de auditoria y trazabilidad del cambio
- UI Angular: modal reasignacion, listado de reasignaciones, filtros
- Pruebas funcionales


### D. Generacion y firma electronica de resoluciones

- Analisis del flujo (generacion, revision, aprobacion, firma, almacenamiento)
- Motor de generacion documental (plantillas + merge de datos)
- Workflow de revision/aprobacion con estados y roles
- Integracion con servicio de firma electronica institucional (FirmaGob / equivalente SAG)
- Almacenamiento seguro del documento firmado + trazabilidad completa
- UI Angular: bandeja de resoluciones, editor, botones revision/firma
- Pruebas funcionales del ciclo completo generacion-firma-descarga


### E. Retroceso de solicitudes a etapa anterior

- Diseno funcional del retroceso controlado (etapas, motivos, autorizaciones)
- Endpoint retroceso + validaciones de integridad + motivo
- Historial de actuaciones (append-only, versionado del estado)
- UI Angular: dialogo de retroceso, seleccion de etapa, motivo obligatorio
- Pruebas funcionales y regresion del flujo global de estados


### F. Restriccion / optimizacion visualizacion de auditoria

- Analisis de performance actual y definicion de politica de acceso a auditoria
- Optimizacion consulta (indices, paginacion, filtros server-side, particionado)
- Ajustes UI para filtros + paginacion + control de acceso
- Pruebas de carga sobre volumen historico


### G. Validacion documental mediante IA (mecanismo SAG)

- Analisis del mecanismo IA provisto por el SAG (contratos, formatos, seguridad)
- Cliente de integracion (envio de documentos, recepcion de resultado)
- Procesamiento de resultado, incorporacion al flujo de tramitacion
- Registro y trazabilidad de validaciones (auditoria)
- UI Angular: mostrar resultado de validacion IA en la HU asociada
- Pruebas funcionales con documentos reales/simulados


### H. Registro y validacion de pagos manuales (SPS + Portal de Pagos)

- Analisis funcional del flujo SPS y contrato con Portal de Pagos
- Integracion con Portal de Pagos (consulta estado SPS)
- Endpoint registro de pago manual + validaciones (existe, corresponde, pagada)
- Transicion automatica a etapa recepcion cuando el pago se valida
- UI Angular: formulario ingreso SPS + feedback de validacion
- Pruebas funcionales end-to-end con Portal de Pagos QA


### Overhead de proyecto (setup, kick off, ceremonias, coordinacion)

- Reunion tecnica inicial + revision Guia de Desarrollo SAG + kick off
- Setup del proyecto en Azure DevOps (repos, pipelines, Wiki, tableros)
- Carta Gantt y planificacion general de Sprints
- Scrum Master: ceremonias (planning, daily, review, retro) durante 8 meses
- Coordinacion tecnica con QA SAG y contrapartes (backlog, refinamiento)


### Aseguramiento de calidad (QA propio proveedor)

- Plan de Pruebas maestro + estrategia QA
- Diseno y ejecucion de casos por sprint (funcional + regresion)
- Matriz de trazabilidad HU-CA-CP + informes por sprint
- Coordinacion con QA interno SAG (defectos, retesting)


### Documentacion, despliegue y garantia

- Documentacion tecnica (arquitectura, API, base de datos) en Wiki Azure DevOps
- Documentacion funcional, configuracion, despliegue y rollback
- Handover formal + sesiones de traspaso al equipo SAG (transferencia codigo fuente + IP)
- Apoyo al paso a produccion (deploy en infra SAG) y ventana de estabilizacion
- Reserva de garantia (correccion de bugs post-entrega)



## Supuestos

- Ambientes de desarrollo, QA y produccion son provistos por el SAG (no se estima infraestructura propia).
- El detalle funcional se recibe como Historias de Usuario con criterios de aceptacion registrados en Azure DevOps del SAG.
- El mecanismo de validacion documental por IA es provisto y hosteado por el SAG; el proveedor solo integra contra el.
- El servicio de firma electronica institucional (o equivalente) esta operativo y con documentacion tecnica disponible.
- El nuevo IdP institucional (SSO) esta operativo con documentacion tecnica de contratos disponible al inicio del proyecto.
- La plataforma SUPER expone los contratos de integracion documentados y ambientes QA/homologacion accesibles.
- El Portal de Pagos expone endpoint de consulta de estado por SPS documentado y con ambiente QA.
- Equipo minimo obligatorio: 4 profesionales senior (Arquitecto, Desarrollador, Scrum Master, QA) con las tecnologias exigidas (NodeJS, Angular, SQL Server, microservicios, Kubernetes, Azure DevOps).
- Todos los profesionales acreditan >= 5 anos de experiencia post-titulacion (requisito minimo del pliego).
- El SAG mantiene la propiedad exclusiva y plena del codigo fuente e IP; incluye handover formal y transferencia al equipo SAG al finalizar (impacto ~10-15% en documentacion y handover ya considerado).
- El codigo se gestiona exclusivamente en Azure DevOps del SAG (prohibido usar repositorios externos).
- Metodologia Scrum obligatoria con Sprints, dailies opcionales, reviews y retros.
- La comunicacion oficial es via correo institucional y Microsoft Teams; las reuniones se ejecutan por Teams.
- El horario de coordinacion es lunes a jueves 07:00-19:00 y viernes 07:00-18:00 hora Chile (aprox 4 hs de solape horario con Argentina).


## Riesgos

- El mecanismo de IA del SAG es provisto por el cliente: cualquier cambio de contrato o demora en su disponibilidad impacta el hito 1.
- Integracion con SUPER, Portal de Pagos y firma electronica dependen de terceros; latencia de coordinacion puede afectar el cronograma de 8 meses.
- El pliego exige que el equipo pueda asistir a reuniones presenciales previamente coordinadas — requiere ser aclarado antes de la oferta.
- El pago del hito 1 (70%) esta condicionado a la finalizacion de 4 requerimientos criticos (A, B, D, G); un atraso en cualquiera bloquea el pago mayor.
- Restricciones del Convenio Marco (descuento por tramo UTM Chilecompra) reducen el precio efectivo cobrable respecto al monto nominal 1400 UF.
- Guia de Desarrollo SAG obliga a patrones especificos (microservicios, Kubernetes, plantillas institucionales) — costo de adecuacion a lineamientos.
- Prohibicion expresa del SAG de enviar codigo fuente o datos sensibles a herramientas de IA publicas no aprobadas (Normativa 11.9.4 Guia v6).
