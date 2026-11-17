# Estimacion — inger-chile

**Fecha:** 2026-10-01

## Resumen

Sistema web para INGER (hospital geriatrico chileno) para agendamiento autonomo de retiro de medicamentos en farmacia, con control de aforo, subrogancias y bitacora. Alcance claro, dominio acotado, desacoplado de la ficha clinica (solo identificadores). Documento es alcance tecnico interno, no pliego formal: faltan datos administrativos/economicos.

## Compromiso de esfuerzo por modulo



| Modulo | Horas | Perfiles asignados |
|--------|-------|--------------------|
| Setup inicial, arquitectura y modelo de datos | 96 | fullstack-sr, backend-sr |
| Autenticacion y RBAC (operadores, jefatura, admin) | 78 | backend-sr, backend-ssr |
| Carga de ordenes de retiro (HU01, RF01, RF02) | 78 | fullstack-ssr, backend-ssr, backend-sr |
| Notificaciones y envio de convocatoria (HU02, RF03) | 58 | backend-ssr, fullstack-ssr |
| Portal publico paciente - agendamiento (HU03, RF04, RF05, RF11) | 176 | frontend-sr, backend-sr, fullstack-ssr |
| Nomina de preparacion anticipada (HU04, RF06) | 46 | backend-ssr, fullstack-ssr |
| Validacion de entrega en ventanilla (HU05, RF07) | 52 | frontend-ssr, backend-sr |
| Subrogancia programada e inmediata (HU06, HU07, RF08) | 100 | backend-sr, fullstack-ssr |
| Configuracion de calendario y aforo (HU08) | 56 | fullstack-ssr |
| Reportes y estadisticas (HU09) | 70 | frontend-ssr, fullstack-ssr |
| Bitacora y auditoria inmutable (HU10, RF12) | 84 | backend-sr, frontend-ssr |
| Seguridad transversal (RF09, RF10) | 46 | backend-ssr, backend-sr |
| QA, pruebas automatizadas y UAT | 152 | qa |
| DevOps, despliegue y puesta en produccion | 112 | devops |
| Documentacion, capacitacion y handover | 100 | fullstack-sr, fullstack-ssr, pm |
| Gestion de proyecto y coordinacion | 152 | pm, fullstack-sr |
| **Total** | **1456** | |

## Alcance por modulo


### Setup inicial, arquitectura y modelo de datos

- Setup repo, estructura base backend+frontend, lineamientos, CI inicial
- Diseno arquitectura y decisiones tecnicas (desacoplamiento, transaccionalidad, responsive)
- Modelo de datos (ordenes, citas, bloques horarios, usuarios, subrogancias, bitacora)


### Autenticacion y RBAC (operadores, jefatura, admin)

- Login usuario/pass para personal interno con sesiones + timeout 2hs (RF09)
- RBAC con roles (Paciente, Operador, TENS, Jefatura/Admin, Subrogante)
- ABM de usuarios internos del sistema


### Carga de ordenes de retiro (HU01, RF01, RF02)

- Carga unitaria de orden con validaciones (sin datos clinicos)
- Carga masiva por planilla estructurada con validacion y feedback de errores
- Generacion de clave unica aleatoria no secuencial de alta longitud por orden


### Notificaciones y envio de convocatoria (HU02, RF03)

- Integracion canal de envio (email y/o SMS) con proveedor
- Template de notificacion con enlace seguro (sin datos clinicos)
- Registro de envio en bitacora (fecha, hora, destinatario)


### Portal publico paciente - agendamiento (HU03, RF04, RF05, RF11)

- Interfaz publica responsive de validacion de clave unica
- Backend validacion de clave + expiracion + mensajes neutros (RF04)
- UI seleccion de dia y bloque horario (grilla responsive)
- Backend consulta de disponibilidad por bloque con cupos (RF05)
- Mecanismo transaccional anti-sobreventa (lock pesimista/optimista en reserva)
- Comprobante digital + inhabilitacion de clave post-reserva


### Nomina de preparacion anticipada (HU04, RF06)

- Logica de consolidado cronologico del dia siguiente habil
- Vista web del listado + export/impresion (PDF/XLSX)


### Validacion de entrega en ventanilla (HU05, RF07)

- UI operador ventanilla: busqueda por codigo/ID paciente, estado cita
- Endpoint busqueda y endpoint confirmacion entrega (atomico, no duplicable)


### Subrogancia programada e inmediata (HU06, HU07, RF08)

- Modelo de subrogancia: titular, suplente, rango temporal, auto-revocacion
- Subrogancia programada por titular (HU06): UI + flujo
- Subrogancia por contingencia por jefatura (HU07) + motivo + registro
- Doble trazabilidad en bitacora (ejecutor + titular subrogado)


### Configuracion de calendario y aforo (HU08)

- ABM dias habiles, rangos horarios, duracion de bloque, cupos
- Bloqueo de dias festivos y ventanas de suspension


### Reportes y estadisticas (HU09)

- Dashboard con metricas: % agendamiento, inasistencias, tiempos de entrega
- Filtros por periodo y unidad + export a formatos estandar


### Bitacora y auditoria inmutable (HU10, RF12)

- Infraestructura de bitacora append-only (sin edicion/eliminacion)
- Hooks de auditoria en todas las operaciones (carga, agendamiento, entrega, subrogancia, config)
- UI consulta de bitacora con filtros


### Seguridad transversal (RF09, RF10)

- Timeout de sesion 2h en terminales internas (RF09)
- Rate limiting en endpoints publicos (RF10)
- Hardening general (HTTPS, CSP, CSRF, headers, validaciones de entrada)


### QA, pruebas automatizadas y UAT

- Tests unitarios de reglas criticas (anti-sobreventa, revocacion subrogancia, inhabilitacion clave)
- E2E Playwright de flujos criticos (agendamiento paciente, entrega, subrogancia)
- QA exploratoria + soporte UAT con el INGER


### DevOps, despliegue y puesta en produccion

- CI/CD + ambientes dev/qa/prod
- Infra base (web+db+jobs) y hardening de ambientes
- Puesta en produccion, verificaciones y rollback plan


### Documentacion, capacitacion y handover

- Documentacion tecnica (API, arquitectura, modelo de datos)
- Manuales de usuario (operador, jefatura, admin)
- Capacitacion a usuarios internos del INGER (remota)
- Handover tecnico


### Gestion de proyecto y coordinacion

- PM, planificacion, seguimiento y coordinacion con INGER
- Reuniones de refinamiento, demos y ceremonias (remotas)



## Supuestos

- Todas las reuniones, demos y ceremonias se realizan en modalidad remota (Teams/Meet/Zoom). KLG opera 100% remoto desde Argentina.
- El canal de notificacion (email y/o SMS) y su proveedor son provistos y financiados por INGER; KLG integra con el SDK/API del proveedor seleccionado.
- El sistema clinico hospitalario central expone (o se le dejan disponibles) identificadores de orden y codigos de paciente; no se requiere modificacion de ese sistema.
- No se gestionan ni almacenan datos clinicos sensibles (diagnosticos, farmacos, dosis, patologias) conforme RF01 y HU01 CA2.
- La solucion se despliega en infraestructura cloud gestionada por KLG o en infraestructura del INGER con accesos remotos adecuados.
- El autenticador de usuarios internos es local al sistema (no se integra con directorio institucional en esta fase); si se requiere SSO corporativo, se cotiza como extension.
- La maquetacion UX del portal paciente se basa en los 4 prototipos entregados por INGER; refinamientos visuales mayores quedan fuera de alcance.


## Riesgos

- El documento es un alcance tecnico interno (Unidad de Informatica INGER), no un pliego de licitacion formal: no hay plazos, hitos de pago, SLA ni modelo contractual definidos.
- La integracion con el sistema clinico hospitalario central (transferencia de identificadores) no esta documentada tecnicamente; podrian aparecer costos adicionales si se requiere desarrollo del lado del sistema central.
- La seleccion del proveedor de notificaciones (email/SMS) impacta costos operativos recurrentes a cargo del INGER.
- El mecanismo anti-sobreventa requiere pruebas de carga/concurrencia dedicadas; incidentes en produccion sin estas pruebas afectarian la operacion.
