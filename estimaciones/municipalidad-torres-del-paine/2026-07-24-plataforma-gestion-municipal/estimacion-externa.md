# Estimacion — municipalidad-torres-del-paine

**Fecha:** 2026-07-24

## Resumen

Licitacion publica (LE, sin Convenio Marco) de la Municipalidad de Torres del Paine (ID 4589-12-LE26) para una plataforma web integral de gestion municipal (SaaS/Cloud) con 14 modulos obligatorios: gestion documental con firma electronica avanzada, expediente electronico, correspondencia/oficina de partes, DTE, compras, viajes/flota, RRHH completo, portal ciudadano, OIRS, reportabilidad, control horario, PMG, Ley Karin y gestion de tareas/calendario/subrogancias, mas integraciones obligatorias con ClaveUnica, FirmaGob, DocDigital y SII. Contrato a suma alzada por 24 meses, presupuesto maximo CLP 30.000.000 impuestos incluidos, puesta en marcha completa en 30 dias corridos y soporte 8x5 con SLA y multas por incumplimiento de hasta 10% del contrato. El alcance funcional es propio de un ERP municipal completo; el presupuesto disponible es extremadamente bajo en relacion al esfuerzo de implementacion y 24 meses de soporte/mantenimiento requeridos.

## Compromiso de esfuerzo por modulo



| Modulo | Horas | Perfiles asignados |
|--------|-------|--------------------|
| Infraestructura y arquitectura base | 192 | devops |
| Seguridad, autenticacion y auditoria | 180 | backend-sr, backend-ssr, devops |
| Gestion documental | 388 | frontend-sr, backend-sr, backend-ssr |
| Expediente electronico | 132 | backend-ssr, backend-sr |
| Correspondencia y oficina de partes | 112 | backend-ssr, backend-sr |
| Gestion de DTE, facturas y boletas | 112 | backend-sr, backend-ssr |
| Solicitudes de compra y control de pago de facturas | 60 | backend-ssr |
| Viajes, cometidos, decretos y flota | 92 | backend-ssr |
| Modulos de recursos humanos | 164 | backend-ssr, backend-sr, fullstack-ssr |
| Portal ciudadano | 272 | backend-sr, fullstack-sr, fullstack-ssr, backend-ssr, frontend-sr |
| Oficina OIRS | 40 | backend-ssr |
| Reportabilidad | 112 | backend-sr, backend-ssr, frontend-ssr |
| Control horario | 60 | backend-sr, backend-ssr |
| Control y seguimiento PMG | 60 | backend-ssr |
| Modulo Ley Karin | 40 | backend-sr |
| Gestion de tareas, calendario institucional y subrogancias | 104 | fullstack-ssr, backend-ssr |
| Migracion de datos historicos | 140 | backend-sr, backend-ssr |
| Capacitacion y documentacion | 52 | ux, pm |
| QA y testing integral | 156 | qa |
| Gestion de proyecto (24 meses) | 260 | pm |
| Soporte y mantenimiento (24 meses) | 1104 | devops, backend-ssr |
| **Total** | **3832** | |

## Alcance por modulo


### Infraestructura y arquitectura base

- Diseno de arquitectura SaaS multi-modulo y ambientes (dev/qa/prod)
- CI/CD pipelines para despliegue continuo
- Infraestructura cloud con HA 99.9%, monitoreo y alerting
- Politicas de backup diario, DR (RPO 24h/RTO 8h) y pruebas de restauracion


### Seguridad, autenticacion y auditoria

- RBAC multi-perfil por usuario, rol y unidad
- MFA para cuentas administradoras y privilegiadas
- Integracion ClaveUnica (OAuth gubernamental)
- Auditoria de eventos y trazabilidad de cambios criticos
- Cifrado en transito/reposo y gestion de vulnerabilidades


### Gestion documental

- Editor de documentos WYSIWYG en linea con plantillas por tipo documental
- Motor de plantillas, campos automaticos y numeracion configurable (por unidad/tipo/serie)
- Flujos de visacion, V°B° y devolucion con observaciones
- Firma electronica simple/multiple e integracion FirmaGob
- Versionamiento y trazabilidad completa de documentos
- Clasificacion de confidencialidad (publico/reservado/confidencial) y permisos
- Distribucion de documentos (interna, email, DocDigital)
- Validacion de documento final (QR, hash, codigo verificador)


### Expediente electronico

- CRUD de expedientes con metadatos y estados
- Asociacion documental, cronologia e indice/foliacion
- Consulta, busqueda y exportacion integra del expediente
- Comparticion controlada por permisos entre unidades


### Correspondencia y oficina de partes

- Ingreso, derivacion y seguimiento de correspondencia interna/externa
- Clasificacion de reserva/confidencialidad de correspondencia
- Casilla electronica institucional y comprobantes de recepcion/despacho
- Vinculacion de correspondencia con expedientes y documentos


### Gestion de DTE, facturas y boletas

- Registro, derivacion y control de estados de DTE/facturas/boletas
- Integracion/consulta con SII para validacion de DTE
- Alertas de plazos y vinculacion con solicitudes de compra/decretos de pago


### Solicitudes de compra y control de pago de facturas

- Flujo de solicitud, visacion y aprobacion de compras
- Vinculacion con DTE, facturas y documentos de respaldo


### Viajes, cometidos, decretos y flota

- Flujo de solicitud de cometidos/viajes y decretos asociados
- Administracion de vehiculos institucionales, conductores y vencimientos
- Alertas de vencimientos y conflictos de disponibilidad


### Modulos de recursos humanos

- Permisos administrativos y vacaciones/feriados legales
- Registro y control de horas extraordinarias
- Licencias medicas/de salud con confidencialidad reforzada
- Ficha de funcionario parametrizable
- Liquidaciones de remuneraciones (carga, firma, consulta, descarga)
- Autoservicio de funcionario (saldos, historial, estados) y administracion de reglas


### Portal ciudadano

- Autenticacion ciudadana via ClaveUnica y perfil externo
- Formularios electronicos dinamicos y presentacion de tramites
- Seguimiento de estado de tramites y notificaciones al ciudadano
- Oficina de partes digital externa (recepcion de documentos/facturas)
- Mapa georreferenciado de servicios, noticias y calendario administrable
- UI accesible (temas, contraste, tamano de fuente, responsive, persistencia de preferencias)


### Oficina OIRS

- Ingreso, derivacion, plazos, trazabilidad y cierre de solicitudes ciudadanas


### Reportabilidad

- Motor de reportes y paneles configurables multi-modulo
- Exportacion XLSX/CSV/PDF de reportes y listados
- Dashboards con graficos por modulo


### Control horario

- Registro de marcacion, restricciones por dispositivo/IP/ubicacion
- Reportabilidad, historial y exportacion de marcaciones


### Control y seguimiento PMG

- Gestion de metas, responsables, evidencias y estados de cumplimiento
- Reportabilidad, impresion/exportacion y consulta de solo lectura para concejales


### Modulo Ley Karin

- Flujo confidencial de denuncias con perfiles de acceso restringidos


### Gestion de tareas, calendario institucional y subrogancias

- Asignacion y seguimiento de tareas con notificaciones
- Calendario institucional con exportacion/sincronizacion estandar
- Gestion de subrogancias y redireccion automatica de tareas


### Migracion de datos historicos

- Analisis de datos legacy y mapeo hacia el nuevo modelo
- Migracion de prueba e informe de resultados
- Migracion definitiva y validacion por muestras/totales de control
- Repositorio historico consultable para datos no migrables estructuradamente


### Capacitacion y documentacion

- Preparacion de manuales, videos e instructivos para usuarios y administradores
- Ejecucion de capacitacion inicial (12h cronologicas minimas) a administradores y usuarios


### QA y testing integral

- Plan de pruebas y casos funcionales por modulo (14 modulos + integraciones)
- Ejecucion de pruebas integrales y marcha blanca (10 dias habiles)
- Regresion y ajustes post marcha blanca


### Gestion de proyecto (24 meses)

- Kickoff, planificacion y plan de implementacion/migracion/pruebas
- Coordinacion y seguimiento mensual con Unidad Tecnica durante 24 meses
- Reporting de cumplimiento SLA y disponibilidad durante 24 meses


### Soporte y mantenimiento (24 meses)

- Soporte tecnico correctivo 8x5 y mesa de ayuda/tickets durante 24 meses
- Mantenimiento evolutivo y adecuaciones normativas durante 24 meses
- Monitoreo de disponibilidad (99.9%) y reporting de SLA durante 24 meses



## Supuestos

- La prestacion del servicio permite trabajo remoto para el equipo de desarrollo; solo hitos especificos (capacitacion, marcha blanca) podrian requerir presencia segun defina la Municipalidad.
- El equipo del partner/oferente cuenta con experiencia previa en integraciones con plataformas estatales chilenas (ClaveUnica, FirmaGob, DocDigital, SII).
- La Municipalidad entregara oportunamente las credenciales, habilitaciones y antecedentes necesarios para las integraciones obligatorias con plataformas del Estado.
- Los datos historicos a migrar seran entregados por el proveedor saliente en formatos exportables y documentados; datos no estructurados se incorporaran a un repositorio historico consultable, segun lo permiten las bases.
- Las 12 horas cronologicas minimas de capacitacion se ejecutan en modalidad remota o presencial segun disponibilidad, sin overhead logistico mayor.


## Riesgos

- El plazo de puesta en marcha completa (30 dias corridos desde credenciales) es muy ajustado para el alcance de 14 modulos obligatorios mas integraciones estatales criticas; existe riesgo de multas por atraso (1 UTM por dia habil) desde el inicio del contrato.
- La disponibilidad y estabilidad de las integraciones estatales (ClaveUnica, FirmaGob, DocDigital, SII) depende de terceros fuera del control del oferente; demoras en su habilitacion pueden impactar la aceptacion de la puesta en marcha.
- El presupuesto maximo disponible (CLP 30.000.000 impuestos incluidos por 24 meses) es considerablemente bajo en relacion al alcance funcional exigido (ERP municipal completo con 14 modulos, SLA 24/7 y soporte continuo), lo que puede presionar recortes de calidad o incumplimientos de SLA no deseables para ningun oferente serio.
