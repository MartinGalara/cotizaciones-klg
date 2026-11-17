# Estimacion — dgtm-armada-chile

**Fecha:** 2026-08-28

## Resumen

DIRECTEMAR (Armada de Chile) licita el desarrollo de un nuevo Sistema de Emision de Documentos de Cobro (Ordenes de Ingreso/Egreso) y Gestion de Cobranza, con integraciones a sistemas legados de la Armada (SIAN, INTERMAR, Registro de Naves, Contabilidad CGU, planillas de practicaje/pilotaje/inspecciones) y medios de pago (Banco Estado, Transbank/Webpay POS y online). Stack impuesto (MS SQL 2022, Docker/Linux, LDAP AD, JWT, MFA email). Hitos hasta 30-ago-2027 + soporte 48 meses + garantia 3 meses. Presencialidad exigida para instalacion, marcha blanca y capacitacion (bloqueo estructural KLG).

## Compromiso de esfuerzo por modulo



| Modulo | Horas | Perfiles asignados |
|--------|-------|--------------------|
| Analisis funcional y diseno del sistema (Hito 1 - 15%) | 500 | fullstack-sr, ux, backend-sr |
| Setup + infraestructura + seguridad transversal | 304 | devops, backend-sr |
| Modulo Emision de Documentos de Cobro (Hito 2 parte 1) | 520 | backend-sr, backend-ssr, frontend-sr |
| Modulo Gestion de Documentos de Cobro (Hito 2 parte 2) | 282 | backend-sr, backend-ssr, frontend-sr |
| Modulo Administracion del Sistema (Hito 2 parte 3) | 204 | backend-ssr, frontend-ssr, backend-sr |
| Modulo Gestion de Cobranza (Hito 3 parte 1) | 412 | backend-sr, backend-ssr, frontend-sr |
| Modulo Reportes de Gestion y Trazabilidad (Hito 3 parte 2) | 420 | backend-sr, backend-ssr, frontend-sr |
| Modulo Pago a Terceros (Hito 3 parte 3) | 180 | backend-sr, frontend-ssr |
| Modulo Gestion de Tarifas (Hito 4) | 152 | backend-ssr, backend-sr, frontend-ssr |
| Integraciones con sistemas legados y externos | 628 | backend-sr |
| Migracion de datos historicos (desde 2003) | 200 | backend-sr, qa |
| Portal de incidencias y Mesa de Ayuda (a proveer) | 254 | fullstack-ssr, backend-ssr, frontend-ssr, pm |
| QA, testing y aseguramiento de calidad | 634 | qa, devops, backend-sr |
| Instalacion, marcha blanca, capacitacion y handover (Hito 5 - 5%) | 571 | devops, backend-sr, pm |
| Gestion de proyecto y coordinacion | 450 | pm |
| Soporte 48 meses post-garantia (compromiso separado del pliego) | 7400 | backend-ssr, backend-sr, devops |
| Bolsa mejoras evolutivas (400 HH minimo del pliego) | 400 | fullstack-sr |
| **Total** | **13511** | |

## Alcance por modulo


### Analisis funcional y diseno del sistema (Hito 1 - 15%)

- Levantamiento de requerimientos con Depto Finanzas + TECMAR + Div. Recaudaciones (60 Capitanias de Puerto)
- Mockups UI/UX de todos los modulos
- Modelo de base de datos (entidades, indices, RLS, plan de cuentas)
- Arquitectura de software (Docker, capas, contratos API)
- Documentacion de diseno (levantamiento + arquitectura + mockups + modelo BD)


### Setup + infraestructura + seguridad transversal

- Setup proyecto, Gitlab privado del adjudicatario, estructura de repos
- Docker host en Linux + configuracion MS SQL Server 2022
- CI/CD para ambientes prueba y produccion
- Autenticacion LDAP Active Directory + JWT + MFA correo institucional
- RBAC (roles/perfiles por modulo, permisos granulares)
- TLS 1.3 + certificados + hardening ciberseguridad (Ley 21.663, ISO 27001, DS 83)


### Modulo Emision de Documentos de Cobro (Hito 2 parte 1)

- Modelo de dominio OO.II. + OO.EE. con estados y trazabilidad
- Emision OO.II. en pesos y dolar con calculo automatico de mora e intereses
- Integracion valor dolar observado desde Banco Central / CMF
- Generacion PDF de OO.II. y OO.EE. con template oficial DIRECTEMAR
- Envio automatico via correo electronico al usuario maritimo
- Frontend emision (formularios complejos, seleccion multi-tarifa, unidad ejecutora)
- Logica separacion montos DIRECTEMAR / FONLIT / Viaticos / Terceros


### Modulo Gestion de Documentos de Cobro (Hito 2 parte 2)

- Maquina de estados (impaga/pagada/anulada/incobrable/depositada)
- Autorizaciones especiales del Usuario Finanzas (cambio moneda, excepciones)
- Audit trail y trazabilidad (usuario, timestamps, comentarios)
- Frontend gestion documentos con filtros y cambios de estado
- Comprobantes de pago (PDF + duplicados)


### Modulo Administracion del Sistema (Hito 2 parte 3)

- CRUD usuarios internos, roles/perfiles y asociacion a modulos
- Parametros globales + locales por modulo
- Frontend administracion (usuarios, roles, parametros)
- Auditoria de cambios administrativos


### Modulo Gestion de Cobranza (Hito 3 parte 1)

- Seguimiento de OO.II. impagas y consulta por Rut/Unidad Ejecutora
- Apremios de cobranza (llamados agendados, emails automaticos, suspension de servicios)
- API consulta de suspension para sistemas externos
- Alertas automaticas en fechas clave y pop-ups a Usuario Local
- Compromisos de pago y comentarios por OO.II. o grupo
- Frontend gestion cobranza (dashboards, alertas, filtros)


### Modulo Reportes de Gestion y Trazabilidad (Hito 3 parte 2)

- Motor de reportes parametrizables por filtros combinados
- Reportes especificos: vista rapida, emision diaria, conciliacion diaria, cuadratura mensual
- Registro de Transacciones inmutable para auditoria
- Export a PDF y Excel de todos los reportes
- Frontend reportes con filtros combinados y URL sync


### Modulo Pago a Terceros (Hito 3 parte 3)

- Reportes parametrizables de pago a terceros (practicos, inspectores)
- Logica separacion viaticos, maniobras, asignaciones especiales (DS 427)
- Frontend pago a terceros


### Modulo Gestion de Tarifas (Hito 4)

- CRUD de tarifas con historial (creacion, modificacion, eliminacion) segun DS 427
- Formulas de calculo (monto fijo + porcentaje de dato especifico)
- Frontend administracion de tarifas


### Integraciones con sistemas legados y externos

- Integracion SIAN (Sistema Integral de Atencion a la Nave)
- Integracion INTERMAR
- Integracion Registro de Naves
- Integracion con sistema Contable externo (registro de hechos economicos)
- Integracion planillas practicaje / pilotaje / inspecciones
- Integracion Banco Estado (Caja Vecina, botones pago, TXT diarios pesos y dolar)
- Integracion Transbank / Webpay (POS presencial + boton pago online)
- Vistas BD equivalentes a tablas actuales (backward compatibility con sistemas legados)
- APIs para creacion de OO.II. desde sistemas legados actuales


### Migracion de datos historicos (desde 2003)

- Analisis de fuente y mapping de datos historicos
- Scripts ETL de migracion
- Validacion y reconciliacion de datos migrados


### Portal de incidencias y Mesa de Ayuda (a proveer)

- Portal de tickets con SLA, escalamiento jerarquico, evidencias
- Reportes SLA (exportables por criterios)
- Frontend portal incidencias (usuarios internos DIRECTEMAR)
- Setup mesa de ayuda (numero telefonico Chile + email + procesos)


### QA, testing y aseguramiento de calidad

- Unit tests (paralelo al desarrollo, ~20% del esfuerzo backend)
- Tests de integracion (flujos con sistemas legados y contable)
- E2E tests (Playwright/Cypress) para flujos criticos
- Setup fixtures + seed data
- Coordinacion pentesting (KLG facilita, ejecuta DIRECTEMAR o tercero)
- Correcciones de iteraciones QA (hasta 3 gratuitas por modulo, riesgo de multas)


### Instalacion, marcha blanca, capacitacion y handover (Hito 5 - 5%)

- Instalacion presencial en ambientes prueba y produccion (Valparaiso)
- Marcha blanca 30 dias corridos por Hito (soporte activo, correccion incidencias)
- Manuales (instalacion, tecnico con diccionario de datos, usuario)
- Capacitacion tecnica + usuarios finales (min 1 semana x 8h presencial u online)
- Handover formal a DIRECTEMAR y equipo TECMAR (transferencia codigo fuente + IP)
- Transferencia repositorio Gitlab + documentacion + IP


### Gestion de proyecto y coordinacion

- PM + Comision de Reconocimiento y Recepcion (~10% del esfuerzo)
- Reuniones semanales, refinamientos, demos y actas (via Teams/online)


### Soporte 48 meses post-garantia (compromiso separado del pliego)

- Mesa de ayuda 8-17h dias habiles + monitoreo + atencion incidencias
- Mantencion correctiva + parches + upgrades de componentes (48 meses)
- Asistencia presencial en dependencias DIRECTEMAR cuando se agotan instancias remotas
- Actualizaciones de seguridad (Ley 21.663) + informes ante vulnerabilidades


### Bolsa mejoras evolutivas (400 HH minimo del pliego)

- Bolsa de horas para desarrollos y mejoras evolutivas autorizadas por administrador de contrato



## Supuestos

- Se ofertan servicios de desarrollo llave en mano + soporte 48 meses + garantia 3 meses post puesta en marcha, segun bases del pliego.
- Stack impuesto por DIRECTEMAR: MS SQL Server 2022, Docker sobre Linux, Java/Node/Python/JS/TS (ultima version estable), JWT, LDAP Active Directory, MFA por correo institucional.
- Se incluye transferencia integra de propiedad intelectual y codigo fuente a DIRECTEMAR al momento de la puesta en produccion (repositorio Gitlab privado del adjudicatario transferido). Esto implica documentacion tecnica exhaustiva, manuales de instalacion, tecnicos y de usuario, y capacitacion tecnica del equipo receptor de DIRECTEMAR.
- Se cumple con normativa Chile: Ley 21.663 (Ciberseguridad), Ley 21.719 (Datos personales), Ley 21.180 (Transformacion digital), ISO 27001, DS 83, DS 93.
- Se incluye Mesa de Ayuda con numero telefonico Chile + email + portal de incidencias (SLA con multas UF); integracion contable externa (CGU) es critica y se incluyen ~9 integraciones con sistemas legados (SIAN, INTERMAR, Registro Naves, Planillas practicaje/pilotaje/inspecciones, Contabilidad, Banco Estado, Transbank/Webpay, valor dolar BC/CMF).
- Migracion de datos historicos desde el sistema actual (en produccion desde 2003) esta incluida.
- Se contempla al menos 400 HH de bolsa para desarrollos y mejoras evolutivas dentro del contrato, autorizadas por el administrador de contrato.
- El plazo total de desarrollo es de aprox. 12 meses (Hito 1 al 30-nov-2026; Hitos 2-5 al 30-ago-2027) con 5 hitos secuenciales sujetos a QA de DIRECTEMAR o tercero autorizado.


## Riesgos

- Regimen de multas UF exigente: 3 UF por dia de atraso por Hito; 5 UF por cada rechazo desde el 4to en QA con tope de 5 correcciones (6ta = termino anticipado); topes de 60/45 UF por Hitos y multas por SLA. Requiere planificacion estricta y buffer de calidad.
- Documentacion tecnica y funcional de los sistemas legados (SIAN, INTERMAR, Registro Naves, Planillas, Contabilidad CGU) puede ser pobre o inexistente, lo que aumenta el esfuerzo real de integracion mas alla del rango bajo.
- Comision de Reconocimiento y Recepcion (Jefe Finanzas + asesor Finanzas + asesor TECMAR) tiene 5 dias habiles para observar y 10 dias habiles el adjudicatario para corregir; hitos son secuenciales (no se puede avanzar al Hito N+1 sin Hito N aprobado).
- El pliego exige asistencia presencial del adjudicatario en dependencias de la DIRECTEMAR (Valparaiso) para: instalacion en servidor, marcha blanca, capacitacion, personal permanente en sitio y asistencia presencial ante falla cuando no se resuelve remoto (bases tecnicas puntos 5.a, 5.i, 5.j, 6.j y clausula 24). Este es un requerimiento estructural del cliente.
- Ley 21.663 de Ciberseguridad exige medidas tecnicas y administrativas + pruebas de pentesting por terceros autorizados durante toda la vigencia del contrato; subsanacion de hallazgos dentro de plazos de bases (potencial esfuerzo adicional no cuantificado).
- Ley 21.719 de Datos Personales entra en vigencia el 01-dic-2026 (mismo periodo del desarrollo); el sistema debe proveer herramientas para cumplirla desde el arranque.
- Ventanas de bloqueo mensuales para actualizaciones/parches: entre dia 25 del mes en curso y dia 10 del mes siguiente por cierres contables (limita ventanas de deploy).
- El proceso anterior (ID 3134-10-LR26) se declaro desierto por no cumplir requisitos, lo que sugiere umbrales tecnicos y de experiencia altos.
