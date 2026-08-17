# Estimacion — sag-chile

**Fecha:** 2026-07-29

## Resumen

Mejoras funcionales e integracion del Sistema SPR (Subdivision de Predios Rusticos) del SAG con la plataforma SUPER (Sistema Unificado de Permisos), sumado a cambio de mecanismo de autenticacion institucional (SSO) y cinco mejoras funcionales adicionales. Stack impuesto por SAG: NodeJS + Angular + SQL Server + microservicios + Kubernetes, todo gestionado en Azure DevOps institucional. Contrato bajo Convenio Marco Chilecompra, presupuesto 1400 UF IVA incluido, 8 meses de ejecucion, pagos en 2 hitos (70% + 30%). Equipo minimo obligatorio de 4 profesionales senior (arquitecto, desarrollador, scrum master, QA) todos con 5+ anios de experiencia.

## Compromiso de esfuerzo por modulo



| Modulo | Horas | Perfiles asignados |
|--------|-------|--------------------|
| Setup y kickoff del proyecto | 88 | fullstack-sr, pm, devops |
| A. Integracion SPR - plataforma SUPER | 344 | backend-sr, frontend-ssr, qa |
| B. Cambio de mecanismo de autenticacion institucional (SSO) | 140 | backend-sr, frontend-ssr, backend-ssr |
| C. Reasignacion de solicitudes entre funcionarios | 74 | backend-ssr, frontend-ssr |
| D. Generacion y firma electronica de resoluciones | 202 | backend-sr, backend-ssr, frontend-ssr |
| E. Retroceso de solicitudes a etapa anterior | 92 | backend-sr, frontend-ssr |
| F. Restriccion de visualizacion de auditoria (performance) | 86 | backend-sr, frontend-ssr |
| QA transversal (proveedor) | 276 | qa, fullstack-ssr |
| DevOps / CI-CD sobre Azure DevOps | 108 | devops |
| Documentacion, handover y transferencia | 128 | fullstack-sr, fullstack-ssr |
| Gestion agil, ceremonias y coordinacion | 284 | pm, fullstack-sr |
| **Total** | **1822** | |

## Alcance por modulo


### Setup y kickoff del proyecto

- Reunion tecnica con SAG, revision de Guia de Desarrollo, estandares de arquitectura/seguridad, plantillas y CI/CD Azure DevOps
- Kick off, planificacion general, Carta Gantt, backlog priorizado, definicion de sprints
- Onboarding en Azure DevOps del SAG, licencias VS Professional, clonado inicial de repos y setup local


### A. Integracion SPR - plataforma SUPER

- Analisis HU, modelo de intercambio con SUPER, contrato de integracion, OpenAPI/Swagger, modelo de estados alineado a SUPER
- Microservicio NodeJS de integracion: endpoints envio/actualizacion de estados de solicitudes (secuencialidad, exhaustividad de estados, responsable por etapa)
- Publicacion del acto administrativo final firmado hacia SUPER, encoding Base64 y trazabilidad
- Reintento, idempotencia, correlacion y logging entre SPR y SUPER (patron outbox/dead-letter)
- Angular SPR: consumo/visualizacion del estado sincronizado con SUPER, indicadores y avisos
- Pruebas de integracion punta a punta con ambiente/mock de SUPER, sincronizacion/desincronizacion, matriz de trazabilidad


### B. Cambio de mecanismo de autenticacion institucional (SSO)

- Analisis del nuevo servicio SSO institucional SAG, definicion de flujo (OIDC/SAML), mapeo a perfiles/permisos existentes
- Cliente SSO en backend NodeJS (JWT, sesion 15 min + alerta reactivacion 3 min, argon2/bcrypt, trazabilidad UTC, captcha, 3 intentos, bloqueo)
- Front Angular: login/redireccion SSO, modal de continuar sesion, logout seguro
- Migracion de usuarios y roles existentes al nuevo mecanismo, compatibilidad y continuidad operativa


### C. Reasignacion de solicitudes entre funcionarios

- HU y diseño: autorizacion para reasignar, conservacion de trazabilidad e historia
- Backend NodeJS: endpoints de reasignacion, registro de accion, permisos y tabla de historial
- Frontend Angular: UI de reasignacion (buscador funcionarios, motivo, historial visible)


### D. Generacion y firma electronica de resoluciones

- Analisis y diseño del flujo generacion -> revision -> aprobacion -> firma -> almacenamiento; plantillas
- Motor de generacion de PDF de resoluciones parametrizable (template + datos)
- Integracion con firma electronica institucional (FirmaGob u equivalente segun Ley 19.799)
- Almacenamiento seguro del documento firmado, versioning, hash y trazabilidad
- Angular: pantallas de revision, aprobacion, firma, descarga y historial


### E. Retroceso de solicitudes a etapa anterior

- Diseño del retroceso controlado: reglas por rol, etapas permitidas, motivo obligatorio, historial de actuaciones
- Backend NodeJS: endpoints de retroceso, reglas, registro de motivo, integridad transaccional
- Frontend Angular: UI de retroceso con motivo obligatorio e historial


### F. Restriccion de visualizacion de auditoria (performance)

- Analisis de queries sobre logs de auditoria, diagnostico de cuellos (indices, particionamiento, retencion)
- Optimizacion SQL Server (indices, particionamiento, vista/tabla resumen) + refactor de endpoint con paginacion/filtros
- Frontend Angular: ajustes en pantalla de auditoria con filtros obligatorios y paginacion


### QA transversal (proveedor)

- Plan de Pruebas maestro, casos y escenarios por HU, matriz de trazabilidad HU-criterios-casos
- Ejecucion de pruebas funcionales, integracion y regresion por Sprint; evidencias y datos de prueba
- Correccion de observaciones levantadas por QA SAG y Unidad Usuaria (retrabajo por Sprint)
- Informes de resultados de pruebas por Sprint y por hito


### DevOps / CI-CD sobre Azure DevOps

- Pipelines CI/CD en Azure DevOps segun plantillas SAG, GitFlow (develop/master/feature/release), PR policies
- Endpoints health/info por microservicio segun estandar SAG, dockerizacion y manifests Kubernetes
- Apoyo a despliegues y coordinacion con Seccion de Soporte y Despliegue SAG por Sprint


### Documentacion, handover y transferencia

- Documentacion tecnica en Wiki Azure DevOps: componentes, comunicacion, integracion, modelo de datos, endpoints
- Documentacion funcional, configuracion, despliegue y rollback por Sprint
- Handover formal a la Seccion de Soporte y Despliegue SAG, transferencia de conocimiento, protocolo de desvinculacion


### Gestion agil, ceremonias y coordinacion

- Scrum Master: facilitacion de ceremonias (planning, daily, review, retro) durante 8 meses
- Coordinacion tecnica con SAG, minutas, seguimiento de riesgos, gestion de reemplazos y Anexo N°3
- Sprint Review y demos al SAG, correccion de observaciones formales



## Supuestos

- SAG provee ambientes de Desarrollo, QA, TEST y Produccion, junto con Azure DevOps institucional, plantillas base y pipelines CI/CD.
- El detalle funcional se entrega mediante Historias de Usuario y criterios de aceptacion en Azure DevOps durante la ejecucion.
- Equipo minimo obligatorio de 4 profesionales senior (Arquitecto, Desarrollador, Scrum Master, QA) con 5+ anios de experiencia acreditada.
- Stack tecnologico impuesto por el SAG: NodeJS, Angular, SQL Server, microservicios, Kubernetes, Azure DevOps.
- Ejecucion 100% remota con reuniones por Microsoft Teams; disponibilidad lunes a jueves 07:00-19:00 y viernes 07:00-18:00 hora Chile.
- El SAG mantiene propiedad plena del codigo fuente e IP; documentacion tecnica y funcional se entrega en la Wiki de Azure DevOps al finalizar.
- Metodologia Scrum con sprints de hasta 4 semanas; pagos en 2 hitos (70% + 30%) segun pliego.
- El servicio de firma electronica institucional (FirmaGob o equivalente) esta disponible con documentacion de integracion provista por el SAG.
- La plataforma SUPER expone contratos de integracion documentados y ambiente de pruebas disponible durante todo el proyecto.
- El QA interno del SAG participa en la validacion y coordina calendario de pruebas con el proveedor.
- La oferta considera el descuento por Gran Compra publicado en la Tienda Electronica del Convenio Marco.


## Riesgos

- Curva de aprendizaje de la Guia de Desarrollo SAG (arquitectura, seguridad, GitFlow, endpoints health/info, timeouts 15+3 min de sesion) consume esfuerzo inicial no trivial.
- Integracion con plataforma SUPER: especificacion final de estados/eventos y ambiente de pruebas dependen de un tercero; riesgo de bloqueos si la documentacion es incompleta.
- Integracion con firma electronica institucional: proyectos comparables muestran documentacion escasa y multiples iteraciones de prueba.
- El SAG puede repriorizar requerimientos durante la ejecucion; aunque no cambia el alcance, puede reordenar sprints y afectar los hitos 70/30.
- Correccion de observaciones de QA SAG y Unidad Usuaria puede exceder la reserva planificada si las HU son ambiguas.
- Requerimiento de propiedad plena del codigo fuente por parte del SAG obliga a documentacion tecnica exhaustiva (impacta ~10-15% en tareas de docs y handover).
