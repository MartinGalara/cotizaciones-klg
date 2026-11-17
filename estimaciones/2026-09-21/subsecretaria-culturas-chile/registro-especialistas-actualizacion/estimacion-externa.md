# Estimacion — subsecretaria-culturas-chile

**Fecha:** 2026-09-21

## Resumen

Renovacion del Sistema de Gestion del Registro de Especialistas para la Subsecretaria de las Culturas y las Artes (Chile). Alcance efectivo: Etapa 1 (Registro, Convocatoria y Postulacion) con auth ClaveUnica (OIDC), integracion a servicio de pension de alimentos, RBAC, auditoria y stack React+PHP sobre Docker/GitLab CI/CD. Plazo agresivo (40 dias habiles) y presupuesto UF 750 hacen el proyecto economicamente ajustado; SDD aplica y ayuda a comprimir horas de desarrollo rutinario y documentacion.

## Compromiso de esfuerzo por modulo



| Modulo | Horas | Perfiles asignados |
|--------|-------|--------------------|
| Gestion de proyecto y coordinacion | 84 | pm |
| Analisis funcional y diseño de solucion | 116 | fullstack-sr, backend-sr |
| Infraestructura, contenedores y CI/CD | 84 | devops |
| Autenticacion y autorizacion | 116 | backend-sr, backend-ssr |
| Registro de especialistas | 120 | backend-sr, fullstack-ssr, backend-ssr |
| Gestion de convocatorias | 82 | backend-ssr, backend-sr, frontend-ssr |
| Gestion de postulaciones | 156 | fullstack-sr, backend-sr, backend-ssr, frontend-sr |
| Administracion del sistema | 52 | fullstack-ssr, backend-ssr, backend-sr |
| Integracion pension de alimentos | 44 | backend-sr |
| Auditoria y trazabilidad | 50 | backend-sr, frontend-ssr |
| Seguridad OWASP ASVS | 82 | backend-sr, devops |
| QA y testing | 148 | qa, backend-ssr |
| Documentacion tecnica y transferencia | 112 | fullstack-sr, fullstack-ssr, backend-sr |
| Puesta en produccion y estabilizacion | 84 | devops, fullstack-sr |
| **Total** | **1330** | |

## Alcance por modulo


### Gestion de proyecto y coordinacion

- Carta Gantt, plan de actividades, metodologia agil, definicion de equipo y roles (entregable inicial)
- Reuniones de seguimiento, demos por sprint, minutas y coordinacion con TIC/Fomento/Gabinete


### Analisis funcional y diseño de solucion

- Levantamiento AS IS y TO BE, entrevistas con Depto Fomento, definicion de procesos institucionales
- Requerimientos funcionales y no funcionales, historias de usuario, reglas de negocio
- Arquitectura tecnica React+PHP + diseño de API RESTful + modelo de datos


### Infraestructura, contenedores y CI/CD

- Docker + Docker Compose para React/PHP+Nginx, config de servicios y variables
- Pipeline GitLab CI/CD (build, tests, validaciones, deploy a dev/qa/prod)
- Configuracion de 3 ambientes (dev/qa/prod) y estrategia de ramas/tags


### Autenticacion y autorizacion

- Integracion Clave Unica (SSO OIDC/OAuth2) — flujos, callbacks, refresh, manejo de sesion
- Registro alternativo por email + verificacion + bloqueo de duplicados por RUT/DNI
- JWT (Sanctum / TymonJWT) + rate limiting + CORS + guards frontend
- RBAC — perfiles postulante/funcionario/seleccionador + permisos + guardas backend


### Registro de especialistas

- Modelo de especialista (chileno/extranjero, con/sin RUT), validaciones de identidad y duplicados
- Ficha personal/profesional/administrativa (datos, direccion, discapacidad, etc.)
- Adjunto de documentos digitales (certificados, antecedentes) con storage seguro
- Mantenedor de perfiles/palabras clave y asignacion multiple a especialistas


### Gestion de convocatorias

- Modelo y CRUD de fondos, lineas y modalidades
- Configuracion de periodos, activacion/desactivacion, requisitos minimos y reglas por convocatoria
- UI de administracion de convocatorias (frontend)


### Gestion de postulaciones

- Formulario dinamico de postulacion con campos y validaciones por fondo/linea/modalidad
- Maquina de estados de postulacion (POSTULADO, EN REVISION, NO ADMITIDO, PRESELECCIONADO, SELECCIONADO, DESHABILITADA) con reglas de transicion
- Regla anti-duplicado (una postulacion por combinacion fondo/linea/modalidad por convocatoria)
- Adjunto de nuevos documentos a la postulacion (solo estado POSTULADO)
- UI de postulante: postular, editar, ver estado (solo lectura post revision)


### Administracion del sistema

- Gestion de usuarios internos y roles/permisos
- Configuracion de parametros del sistema
- Inhabilitar/habilitar postulante con cascada a postulaciones (DESHABILITADA)


### Integracion pension de alimentos

- Integracion con servicio institucional/registro publico de deuda de pension de alimentos (consulta por RUT + logica de inhabilitacion)


### Auditoria y trazabilidad

- Registro de auditoria (usuario, fecha, accion, registro afectado, estado anterior/nuevo) transversal
- Consulta de auditoria para usuarios autorizados (UI + filtros)


### Seguridad OWASP ASVS

- Hardening: hashing, TLS, headers, sanitizacion, prevencion SQLi/XSS/CSRF, gestion de secretos
- SAST + reporte de codigo limpio (Altas/Criticas)
- Pentest / ethical hacking + remediaciones


### QA y testing

- Plan de pruebas y casos de prueba funcional
- Tests unitarios backend (Laravel/Symfony)
- Tests E2E de flujos criticos (registro, postulacion, admin)
- Setup fixtures + seed data
- Iteraciones con QA/contraparte del cliente


### Documentacion tecnica y transferencia

- Documentacion tecnica (arquitectura, modelo de datos, API, despliegue) — ampliada por exigencia de transferencia de codigo + IP
- Manuales de operacion, administracion y de usuario
- Documentacion de integraciones (ClaveUnica, pension alimentos)
- Handover formal + capacitacion tecnica al equipo TIC (habilitar operacion autonoma)


### Puesta en produccion y estabilizacion

- Plan de despliegue, validacion productiva, informe de puesta en marcha
- Estabilizacion 30 dias corridos: atencion de incidentes, correcciones y ajustes



## Supuestos

- Alcance efectivo cotizado: Etapa 1 (Registro, Convocatoria y Postulacion). Etapa 2 (evaluacion/seleccion) queda fuera del monto UF 750 y se aborda como fase posterior contratada por separado.
- Cliente proveera credenciales de integracion con ClaveUnica (produccion y sandbox) dentro de los primeros 5 dias habiles.
- El servicio de consulta de deuda de pension de alimentos esta disponible via API institucional documentada.
- Cliente aporta GitLab institucional operativo y ambientes dev/qa/prod con acceso remoto habilitado desde inicio.
- Todas las reuniones (levantamiento, demos, seguimiento) se realizan por Microsoft Teams o Google Meet. No hay presencial requerido.
- Se entrega transferencia completa de codigo fuente + IP al cierre, con documentacion tecnica ampliada para habilitar operacion autonoma del equipo TIC.
- Metodologia agil segun ceremonias razonables (sprints cortos, demos, backlog), sin exigencia de framework Scrum estricto.
- Contraparte funcional (Departamento de Fomento) disponible para validaciones semanales en ventana acordada.


## Riesgos

- Plazo agresivo: 40 dias habiles para levantamiento + diseño + desarrollo + QA + puesta en produccion es apretado. Cualquier demora en definiciones de negocio comprime QA y estabilizacion.
- Formulario de postulacion dinamico por fondo/linea/modalidad puede escalar en complejidad segun reglas reales — a validar en levantamiento.
- Integracion con servicio de deuda de pension de alimentos depende de disponibilidad y calidad de documentacion del servicio institucional.
- Pentest y SAST podrian gatillar remediaciones no previstas si el alcance de vulnerabilidades es amplio.
- Fecha objetivo (proceso 2027) presiona por priorizacion agresiva sobre alcance minimo funcional.
