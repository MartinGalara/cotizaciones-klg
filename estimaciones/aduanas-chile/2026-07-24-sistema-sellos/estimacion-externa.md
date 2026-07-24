# Estimacion — aduanas-chile

**Fecha:** 2026-07-24

## Resumen

El Servicio Nacional de Aduanas (Chile) licita, bajo el Convenio Marco 2239-19-LR23 (Chilecompra), el desarrollo de un nuevo Sistema de Control de Sellos de seguridad aduaneros (gestion de compra, stock, distribucion, precintado y trazabilidad), reemplazando el sistema actual y con integracion a sistemas legados (Java 1.6-11, Oracle 11g, JBoss EAP). El proyecto exige metodologia agil formal, MVP desplegado productivamente en AWS provisto por Aduana, equipo minimo dedicado (PM 25%, Arquitecto 25%, 2 Analistas Programadores 100%, QA 50%) y transferencia total de codigo fuente y documentacion. Presupuesto maximo 4.752 UF (impuestos incluidos), vigencia de 15 meses (10 desarrollo + 5 garantia tecnica), pago contra 3 etapas fijas (20%/40%/40%).

## Compromiso de esfuerzo por modulo



| Modulo | Horas | Perfiles asignados |
|--------|-------|--------------------|
| Gestion del Proyecto y Coordinacion | 400 | pm |
| Arquitectura de Solucion y Diseno Tecnico | 400 | backend-sr |
| Administracion de Sellos | 440 | backend-ssr, backend-sr, frontend-ssr |
| Consultar y Precintar | 420 | backend-sr, frontend-ssr, backend-ssr |
| Auditoria de Acciones | 220 | backend-sr, frontend-ssr, backend-ssr, qa |
| Notificaciones y Alertas por Correo | 100 | backend-ssr, qa |
| Integracion con Sistemas Legados de Aduanas | 360 | backend-sr, backend-ssr |
| Gestion de Usuarios y Seguridad | 210 | backend-sr, frontend-ssr, qa |
| QA, Testing y Aseguramiento de Calidad | 540 | qa |
| Documentacion Tecnica, Transferencia de Codigo y Handover | 140 | backend-ssr, devops, pm |
| Garantia Tecnica Post-Produccion | 160 | backend-ssr, devops, pm |
| **Total** | **3390** | |

## Alcance por modulo


### Gestion del Proyecto y Coordinacion

- Plan de gestion, cronograma y propuesta metodologica agil (Etapa 1)
- Backlog general del proyecto y roadmap de sprints
- Coordinacion institucional: actas, minutas, validaciones con contraparte
- Retrospectivas y mejora continua metodologica (3 etapas)
- Seguimiento de avance, reportes de gestion y riesgos
- Capacitacion e induccion a usuarios clave
- Buffer de coordinacion transversal PM (10 meses)


### Arquitectura de Solucion y Diseno Tecnico

- Arquitectura AWS: diagrama de componentes e integraciones
- Modelo de datos logico y fisico
- Matriz de integracion con sistemas legados/externos de Aduanas
- Politicas de seguridad, respaldo y monitoreo
- Estimacion de costos AWS y validacion de arquitectura
- Acompanamiento tecnico continuo a desarrollo (10 meses)
- PoC / validacion de integraciones criticas con AWS


### Administracion de Sellos

- Modelo de datos y CRUD de sellos (alta, stock, compra)
- Gestion de ciclo de vida y distribucion de sellos a puntos de control
- Control de stock y trazabilidad de inventario
- Frontend: pantallas de administracion de sellos
- Reportes y exportes de stock/movimientos
- Validaciones de negocio y reglas de asignacion/estados
- Import/export masivo (bulk, CSV) de sellos
- Unit tests del modulo


### Consultar y Precintar

- Diseno y modelo de flujo de precintado
- Backend: registro de precintado y consulta en terreno
- Frontend: pantalla de consulta y precintado para operadores
- Validacion de identidad unica del sello y control de estado
- Soporte de escaneo/lectura de identificador de sello
- Historial de precintado y consultas
- Unit e integration tests del modulo


### Auditoria de Acciones

- Diseno de modelo de auditoria (eventos, trazabilidad)
- Implementacion de logging/audit trail transversal
- Consulta y visualizacion de auditoria (frontend)
- Reportes de auditoria exportables
- Tests de auditoria


### Notificaciones y Alertas por Correo

- Diseno de reglas de alertas (stock bajo, vencimientos, anomalias)
- Integracion de envio de correo transaccional institucional
- Configuracion de plantillas y destinatarios
- Tests de notificaciones


### Integracion con Sistemas Legados de Aduanas

- Analisis de interfaces legadas (Java 1.6-11, Oracle 11g, JBoss EAP 6.4/7, PL/SQL)
- Desarrollo de conectores hacia sistemas de negocio aduanero
- Desarrollo de conectores hacia sistemas administrativos
- Pruebas de integracion end-to-end con sistemas legados
- Manejo de errores, reintentos y resiliencia en integraciones
- Documentacion de matriz de integracion operativa


### Gestion de Usuarios y Seguridad

- Autenticacion y gestion de usuarios (login, roles)
- RBAC: roles y permisos por perfil (aduanero, admin, punto de control)
- Frontend gestion de usuarios
- Integracion con mecanismo de autenticacion institucional (SSO/AD si aplica)
- Tests de seguridad de autenticacion/autorizacion


### QA, Testing y Aseguramiento de Calidad

- Plan de pruebas y diseno de casos
- Pruebas funcionales de regresion - etapa 1 (sprints iniciales)
- Pruebas funcionales de regresion - etapa 2 (sprints intermedios)
- Pruebas funcionales de regresion - etapa 3 (cierre/MVP)
- Pruebas de seguridad (hardening basico)
- Pruebas de rendimiento y carga
- Pruebas de usabilidad con usuarios clave
- Setup de fixtures, datos de prueba y ambientes de test
- Gestion y seguimiento de defectos (bugs)
- Automatizacion de pruebas E2E de flujos criticos


### Documentacion Tecnica, Transferencia de Codigo y Handover

- Manual tecnico detallado y manual de administracion
- Documentacion de APIs y flujos funcionales
- Preparacion y versionado de repositorio institucional (GitLab) con codigo fuente completo
- Sesiones formales de handover y capacitacion tecnica al equipo cliente


### Garantia Tecnica Post-Produccion

- Soporte correctivo y resolucion de incidencias durante garantia (5 meses)
- Monitoreo, ajustes menores y seguimiento post go-live
- Cierre de garantia: acta y validacion final institucional



## Supuestos

- Los servicios se prestan en modalidad 100% remota; reuniones presenciales solo por mutuo acuerdo y en Valparaiso.
- El pliego exige equipo minimo obligatorio: 1 Jefe de Proyecto (25% dedicacion), 1 Arquitecto (25%), 2 Analistas Programadores (100% c/u) y 1 Analista QA (50%), todos con titulo en Informatica y experiencia en proyectos AWS.
- Toda la infraestructura de desarrollo, pruebas y produccion debe alojarse en AWS de Aduanas; no se permite infraestructura propia ni de terceros salvo autorizacion explicita.
- El pliego exige transferencia total de codigo fuente, modelos de datos, documentacion tecnica, scripts de despliegue y APIs a favor del Servicio Nacional de Aduanas, versionados en repositorio institucional (GitLab), como condicion de aceptacion de entregables.
- Las certificaciones AWS y Scrum Master del equipo de trabajo son parte del criterio de evaluacion tecnica (40% del puntaje) y conviene maximizarlas en la oferta.
- Metodologia agil formal obligatoria (Scrum/Kanban) con definicion de MVP y pago contra 3 etapas fijas (20% / 40% / 40%).


## Riesgos

- Integracion con sistemas legados de Aduanas (Java 1.6-11, Oracle 11g, JBoss EAP 6.4/7, PL/SQL) con documentacion probablemente limitada, riesgo de sobreesfuerzo en la etapa de integracion.
- Plazo de 10 meses para desplegar un MVP completo en produccion con validacion institucional, considerado ajustado dado el alcance (6 modulos minimos + integraciones legadas).
- La evaluacion economica se realiza sobre el 'valor final' luego de aplicar el descuento por tramo UTM del Convenio Marco 2239-19-LR23; el precio ofertado no es el que efectivamente se recibe.
