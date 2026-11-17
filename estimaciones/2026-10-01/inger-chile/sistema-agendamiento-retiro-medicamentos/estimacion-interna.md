# Estimacion interna KLG — inger-chile

**Fecha:** 2026-10-01
**Modelo comercial detectado:** proyecto
**Moneda original de la licitacion:** CLP
**Tipo de cambio usado:** 2026-10-01

## Resumen ejecutivo

Sistema web para INGER (hospital geriatrico chileno) para agendamiento autonomo de retiro de medicamentos en farmacia, con control de aforo, subrogancias y bitacora. Alcance claro, dominio acotado, desacoplado de la ficha clinica (solo identificadores). Documento es alcance tecnico interno, no pliego formal: faltan datos administrativos/economicos.

## Totales estimados por KLG

| Concepto | Bajo | Alto | Compromiso al partner |
|---|---|---|---|
| Horas hombre | 1104 | 1808 | 1104 |
| Horas con IA | 724 | 1185 | — |
| USD KLG al partner | $22080.00 | $36160.00 | — |
| Costo interno estimado | $14352.00 | $23504.00 | — |
| Monto en CLP (a TC oficial 973) | 21475008.00 | 35169216.00 | — |



## Vigencia



## Ahorro por IA (tareas agilizables)

- **Setup inicial, arquitectura y modelo de datos / Setup repo, estructura base backend+frontend, lineamientos, CI inicial**: 50.0% agilizable — Scaffolding, templates y boilerplate acelerables con IA.
- **Setup inicial, arquitectura y modelo de datos / Diseno arquitectura y decisiones tecnicas (desacoplamiento, transaccionalidad, responsive)**: 25.0% agilizable — Templates de decisiones; validacion humana.
- **Setup inicial, arquitectura y modelo de datos / Modelo de datos (ordenes, citas, bloques horarios, usuarios, subrogancias, bitacora)**: 30.0% agilizable — Entidades acelerables; indices y restricciones de concurrencia requieren criterio humano.
- **Autenticacion y RBAC (operadores, jefatura, admin) / Login usuario/pass para personal interno con sesiones + timeout 2hs (RF09)**: 40.0% agilizable — Patron conocido; IA acelera boilerplate.
- **Autenticacion y RBAC (operadores, jefatura, admin) / RBAC con roles (Paciente, Operador, TENS, Jefatura/Admin, Subrogante)**: 35.0% agilizable — Matriz de permisos repetitiva; logica humana.
- **Autenticacion y RBAC (operadores, jefatura, admin) / ABM de usuarios internos del sistema**: 45.0% agilizable — CRUD estandar.
- **Carga de ordenes de retiro (HU01, RF01, RF02) / Carga unitaria de orden con validaciones (sin datos clinicos)**: 45.0% agilizable — Formulario + validaciones acelerables.
- **Carga de ordenes de retiro (HU01, RF01, RF02) / Carga masiva por planilla estructurada con validacion y feedback de errores**: 40.0% agilizable — Parser y validaciones por fila.
- **Carga de ordenes de retiro (HU01, RF01, RF02) / Generacion de clave unica aleatoria no secuencial de alta longitud por orden**: 50.0% agilizable — Generador criptografico simple.
- **Notificaciones y envio de convocatoria (HU02, RF03) / Integracion canal de envio (email y/o SMS) con proveedor**: 35.0% agilizable — SDK de proveedor; config humana.
- **Notificaciones y envio de convocatoria (HU02, RF03) / Template de notificacion con enlace seguro (sin datos clinicos)**: 50.0% agilizable — Template HTML/text acelerable.
- **Notificaciones y envio de convocatoria (HU02, RF03) / Registro de envio en bitacora (fecha, hora, destinatario)**: 50.0% agilizable — Hook sobre proveedor.
- **Portal publico paciente - agendamiento (HU03, RF04, RF05, RF11) / Interfaz publica responsive de validacion de clave unica**: 40.0% agilizable — UI simple pero UX critica; parte humana.
- **Portal publico paciente - agendamiento (HU03, RF04, RF05, RF11) / Backend validacion de clave + expiracion + mensajes neutros (RF04)**: 40.0% agilizable — Endpoint acotado con reglas claras.
- **Portal publico paciente - agendamiento (HU03, RF04, RF05, RF11) / UI seleccion de dia y bloque horario (grilla responsive)**: 35.0% agilizable — Componente de calendario custom.
- **Portal publico paciente - agendamiento (HU03, RF04, RF05, RF11) / Backend consulta de disponibilidad por bloque con cupos (RF05)**: 30.0% agilizable — Logica de aforo; queries optimizadas.
- **Portal publico paciente - agendamiento (HU03, RF04, RF05, RF11) / Mecanismo transaccional anti-sobreventa (lock pesimista/optimista en reserva)**: 15.0% agilizable — Logica critica de concurrencia; validacion humana.
- **Portal publico paciente - agendamiento (HU03, RF04, RF05, RF11) / Comprobante digital + inhabilitacion de clave post-reserva**: 45.0% agilizable — Pantalla simple + estado.
- **Nomina de preparacion anticipada (HU04, RF06) / Logica de consolidado cronologico del dia siguiente habil**: 40.0% agilizable — Query con reglas de dia habil.
- **Nomina de preparacion anticipada (HU04, RF06) / Vista web del listado + export/impresion (PDF/XLSX)**: 50.0% agilizable — Export estandar; template simple.
- **Validacion de entrega en ventanilla (HU05, RF07) / UI operador ventanilla: busqueda por codigo/ID paciente, estado cita**: 40.0% agilizable — UI de busqueda estandar; UX optimizada para velocidad.
- **Validacion de entrega en ventanilla (HU05, RF07) / Endpoint busqueda y endpoint confirmacion entrega (atomico, no duplicable)**: 40.0% agilizable — Endpoints acotados; regla de bloqueo.
- **Subrogancia programada e inmediata (HU06, HU07, RF08) / Modelo de subrogancia: titular, suplente, rango temporal, auto-revocacion**: 30.0% agilizable — Logica temporal + jobs de revocacion.
- **Subrogancia programada e inmediata (HU06, HU07, RF08) / Subrogancia programada por titular (HU06): UI + flujo**: 40.0% agilizable — Formulario + fechas; UI estandar.
- **Subrogancia programada e inmediata (HU06, HU07, RF08) / Subrogancia por contingencia por jefatura (HU07) + motivo + registro**: 40.0% agilizable — Flujo similar; permisos elevados.
- **Subrogancia programada e inmediata (HU06, HU07, RF08) / Doble trazabilidad en bitacora (ejecutor + titular subrogado)**: 35.0% agilizable — Hook en logging con contexto de sesion.
- **Configuracion de calendario y aforo (HU08) / ABM dias habiles, rangos horarios, duracion de bloque, cupos**: 40.0% agilizable — Configuracion rica; UI con validaciones.
- **Configuracion de calendario y aforo (HU08) / Bloqueo de dias festivos y ventanas de suspension**: 45.0% agilizable — CRUD de excepciones.
- **Reportes y estadisticas (HU09) / Dashboard con metricas: % agendamiento, inasistencias, tiempos de entrega**: 40.0% agilizable — Widgets estandar + queries.
- **Reportes y estadisticas (HU09) / Filtros por periodo y unidad + export a formatos estandar**: 45.0% agilizable — Patron estandar KLG.
- **Bitacora y auditoria inmutable (HU10, RF12) / Infraestructura de bitacora append-only (sin edicion/eliminacion)**: 30.0% agilizable — Logging estructurado con restricciones DB.
- **Bitacora y auditoria inmutable (HU10, RF12) / Hooks de auditoria en todas las operaciones (carga, agendamiento, entrega, subrogancia, config)**: 40.0% agilizable — Decoradores/interceptores reutilizables.
- **Bitacora y auditoria inmutable (HU10, RF12) / UI consulta de bitacora con filtros**: 45.0% agilizable — Tabla con filtros estandar.
- **Seguridad transversal (RF09, RF10) / Timeout de sesion 2h en terminales internas (RF09)**: 50.0% agilizable — Config estandar.
- **Seguridad transversal (RF09, RF10) / Rate limiting en endpoints publicos (RF10)**: 40.0% agilizable — Middleware; tuning humano.
- **Seguridad transversal (RF09, RF10) / Hardening general (HTTPS, CSP, CSRF, headers, validaciones de entrada)**: 35.0% agilizable — Checklist OWASP; validacion humana.
- **QA, pruebas automatizadas y UAT / Tests unitarios de reglas criticas (anti-sobreventa, revocacion subrogancia, inhabilitacion clave)**: 45.0% agilizable — Casos repetitivos acelerables.
- **QA, pruebas automatizadas y UAT / E2E Playwright de flujos criticos (agendamiento paciente, entrega, subrogancia)**: 35.0% agilizable — Scaffolding acelerable; flujos criticos humanos.
- **QA, pruebas automatizadas y UAT / QA exploratoria + soporte UAT con el INGER**: 10.0% agilizable — Validacion humana.
- **DevOps, despliegue y puesta en produccion / CI/CD + ambientes dev/qa/prod**: 40.0% agilizable — Pipeline estandar KLG.
- **DevOps, despliegue y puesta en produccion / Infra base (web+db+jobs) y hardening de ambientes**: 35.0% agilizable — Terraform; variables por ambiente.
- **DevOps, despliegue y puesta en produccion / Puesta en produccion, verificaciones y rollback plan**: 15.0% agilizable — Coordinacion con cliente; checklist.
- **Documentacion, capacitacion y handover / Documentacion tecnica (API, arquitectura, modelo de datos)**: 55.0% agilizable — Boilerplate documental acelerable.
- **Documentacion, capacitacion y handover / Manuales de usuario (operador, jefatura, admin)**: 55.0% agilizable — Capturas + descripcion; patron repetible.
- **Documentacion, capacitacion y handover / Capacitacion a usuarios internos del INGER (remota)**: 10.0% agilizable — Sesiones humanas.
- **Documentacion, capacitacion y handover / Handover tecnico**: 20.0% agilizable — Preparacion acelerable; sesiones humanas.
- **Gestion de proyecto y coordinacion / PM, planificacion, seguimiento y coordinacion con INGER**: 15.0% agilizable — IA asiste minutas e informes.
- **Gestion de proyecto y coordinacion / Reuniones de refinamiento, demos y ceremonias (remotas)**: 5.0% agilizable — Humano.


Reduccion total estimada: **380h** (bajo) / **623h** (alto).

## Sugerencias de precio al partner

Rangos en USD sobre el precio base KLG:

| Margen | USD bajo | USD alto |
|---|---|---|
| +15% | $25392.00 | $41584.00 |
| +20% | $26496.00 | $43392.00 |
| +25% | $27600.00 | $45200.00 |






## Viabilidad

- **Numerica (rate vs costo):** viable
- **Cualitativa (subagent):** viable
  - Razones: Dominio tecnico claro y acotado: agendamiento + control de aforo + bitacora + subrogancias, con desacoplamiento explicito de la ficha clinica (RF01). Los 12 RF y 10 HU estan bien formulados y encajan en el stack habitual KLG. No se detectan requerimientos de presencialidad ni restricciones tecnicas incompatibles. Factibilidad tecnica alta.
  - Sugerencias: Esperar a la version formal del pliego para evaluacion economica completa. Validar con INGER el proveedor de notificaciones y el mecanismo de interoperabilidad con el sistema clinico central. Proponer piloto por 60 dias para calibrar aforo y UX paciente.
  

## Supuestos (visibles al partner)

- Todas las reuniones, demos y ceremonias se realizan en modalidad remota (Teams/Meet/Zoom). KLG opera 100% remoto desde Argentina.
- El canal de notificacion (email y/o SMS) y su proveedor son provistos y financiados por INGER; KLG integra con el SDK/API del proveedor seleccionado.
- El sistema clinico hospitalario central expone (o se le dejan disponibles) identificadores de orden y codigos de paciente; no se requiere modificacion de ese sistema.
- No se gestionan ni almacenan datos clinicos sensibles (diagnosticos, farmacos, dosis, patologias) conforme RF01 y HU01 CA2.
- La solucion se despliega en infraestructura cloud gestionada por KLG o en infraestructura del INGER con accesos remotos adecuados.
- El autenticador de usuarios internos es local al sistema (no se integra con directorio institucional en esta fase); si se requiere SSO corporativo, se cotiza como extension.
- La maquetacion UX del portal paciente se basa en los 4 prototipos entregados por INGER; refinamientos visuales mayores quedan fuera de alcance.


## Supuestos internos KLG (no compartidos)

- Este documento NO es un TDR de licitacion formal. Es un 'Documento de Alcance y Especificacion de Requerimientos' interno de la Unidad de Informatica del INGER (Marcos Cifuentes / Luis Arias, Sep 2026). Faltan datos administrativos clave (monto, plazo, hitos, equipo minimo, convenio marco, bases administrativas, SLA) para evaluacion economica completa.
- Probablemente derive en: (a) licitacion formal posterior (recotizar sobre bases), (b) contratacion directa, o (c) desarrollo interno INGER. Mantener estimacion como base para los 3 escenarios.
- Rangos amplios en modulos de concurrencia (anti-sobreventa) y UX paciente para absorber posibles cambios cuando el documento se vuelva pliego formal.
- No se declara expresamente transferencia de codigo fuente+IP, pero al ser organismo publico chileno hospitalario, es muy probable que la version final del pliego la exija: proyectar aumento 10-15% en documentacion/handover al recotizar.
- Dominio alcanzado (agendamiento + aforo + bitacora, sin datos clinicos) es ideal para SDD: alto ahorro potencial.


## Riesgos (visibles al partner)

- El documento es un alcance tecnico interno (Unidad de Informatica INGER), no un pliego de licitacion formal: no hay plazos, hitos de pago, SLA ni modelo contractual definidos.
- La integracion con el sistema clinico hospitalario central (transferencia de identificadores) no esta documentada tecnicamente; podrian aparecer costos adicionales si se requiere desarrollo del lado del sistema central.
- La seleccion del proveedor de notificaciones (email/SMS) impacta costos operativos recurrentes a cargo del INGER.
- El mecanismo anti-sobreventa requiere pruebas de carga/concurrencia dedicadas; incidentes en produccion sin estas pruebas afectarian la operacion.


## Riesgos internos KLG (no compartidos)

- Al no haber plazo declarado, cualquier estimacion horaria asume ritmo KLG estandar; si el pliego formal exige entrega agresiva (<4 meses) habria que revisar equipo y costo.
- INGER es servicio publico de salud chileno: potenciales exigencias futuras de Ley 21.719 (Datos Personales Chile), auditoria externa de codigo, documentacion segun plantilla MINSAL — todos posibles bloqueantes SDD en la version formal del pliego.
- Riesgo de que, al formalizarse el pliego, aparezca clausula de presencialidad (habitual en hospitales chilenos). En ese escenario, aplica regla dura KLG: descarte.


