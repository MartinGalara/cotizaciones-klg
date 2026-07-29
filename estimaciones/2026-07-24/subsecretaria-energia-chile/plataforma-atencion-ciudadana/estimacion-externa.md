# Estimacion — subsecretaria-energia-chile

**Fecha:** 2026-07-24

## Resumen

Licitacion bajo Convenio Marco Chilecompra 2239-19-LR23 para desarrollar e implementar una Plataforma Integral de Atencion Ciudadana para la Subsecretaria de Energia (Chile), que centraliza portal ciudadano, catalogo de tramites, gestion de requerimientos ciudadanos, solicitudes SAIP (Ley 20.285) y oficios parlamentarios, con modulos transversales de bandejas, notificaciones, reporteria, interoperabilidad (Clave Unica, AD/Entra ID) y seguridad/auditoria. El desarrollo debe entregarse en 120 dias corridos (3 informes hito) con garantia posterior de 6 meses, stack obligatorio .NET/C# + React 18 + SQL Server, y transferencia completa de codigo fuente e IP al cliente via GitLab institucional. El presupuesto tope de 1.650 UF impuestos incluidos resulta ajustado frente a la amplitud del alcance y al equipo minimo obligatorio muy acotado (Jefe de Proyecto, Lider Tecnico, 1 Full Stack Sr y 1 Junior).

## Compromiso de esfuerzo por modulo



| Modulo | Horas | Perfiles asignados |
|--------|-------|--------------------|
| Levantamiento funcional y tecnico | 140 | pm, fullstack-sr |
| Portal de Atencion Ciudadana | 204 | ux, frontend-sr, frontend-ssr, fullstack-ssr, qa |
| Catalogo de Tramites y Servicios | 124 | pm, ux, backend-ssr, frontend-ssr |
| Gestion de Requerimientos Ciudadanos | 232 | pm, ux, fullstack-sr, backend-sr, qa |
| Gestion SAIP (Ley 20.285) | 184 | pm, ux, backend-sr, backend-ssr, qa |
| Gestion de Oficios Parlamentarios | 140 | pm, ux, backend-sr, qa |
| Seguimiento Ciudadano, Notificaciones y Encuestas | 164 | backend-ssr, fullstack-ssr, qa |
| Gestion Documental, Bandejas y Parametrizacion de Flujos | 200 | backend-sr, backend-ssr, qa |
| Administracion de Usuarios, Seguridad y Auditoria | 172 | backend-sr, backend-ssr, qa |
| Reporteria, Interoperabilidad y Gestion de Conocimiento | 200 | frontend-ssr, backend-ssr, backend-sr, qa |
| QA, Pruebas Integrales y Puesta en Marcha | 224 | qa, fullstack-sr, devops |
| Documentacion, Capacitacion y Transferencia de Codigo Fuente | 135 | pm, backend-ssr, fullstack-sr |
| Soporte y Garantia Post-Produccion (6 meses) | 192 | backend-ssr, devops, pm |
| Infraestructura y DevOps | 104 | devops, backend-sr |
| PM y Coordinacion Transversal | 100 | pm |
| **Total** | **2515** | |

## Alcance por modulo


### Levantamiento funcional y tecnico

- Coordinacion inicial y definicion de mecanismos de trabajo con contraparte tecnica
- Levantamiento funcional de los 3 flujos (requerimientos ciudadanos, SAIP, oficios parlamentarios)
- Levantamiento tecnico y analisis de requerimientos no funcionales
- Elaboracion y validacion del Documento de Requerimientos de Software (Informe N1)


### Portal de Atencion Ciudadana

- Diseno UX/UI y arquitectura de informacion del portal
- Implementacion pagina principal, orientacion ciudadana, canales, horarios y FAQ
- Buscador, navegacion y accesibilidad web (DS N1/2015)
- Responsividad multi-dispositivo (1920x1080, 768x1024, 375x667)
- Gestion de contenidos del portal (banners, enlaces, FAQ, publicacion)
- Validacion funcional del portal (navegacion, responsividad, accesibilidad)


### Catalogo de Tramites y Servicios

- Levantamiento y definicion de categorias, criterios de clasificacion y filtros
- Diseno de fichas informativas y estructura del catalogo
- Implementacion CRUD de catalogo, fichas y redireccionamiento a sistemas asociados
- Busqueda, filtrado y categorizacion
- Administracion y permisos del catalogo para perfiles autorizados


### Gestion de Requerimientos Ciudadanos

- Levantamiento de flujo de consultas, reclamos, sugerencias y felicitaciones (Anexo 6)
- Diseno de formularios digitales, bandejas de gestion y roles UTAC/unidades
- Implementacion de formularios digitales con adjuntos (multi-archivo, hasta 20MB)
- Motor de clasificacion, derivacion, estados, plazos e identificador unico
- Elaboracion de respuestas + integracion con gestion de conocimiento
- Validacion funcional del flujo completo de requerimientos ciudadanos


### Gestion SAIP (Ley 20.285)

- Levantamiento de flujo SAIP y plazos legales (Anexo 7)
- Diseno de formulario con control de plazos y suspension para perfiles determinados
- Implementacion del modulo SAIP (recepcion, derivacion, respuesta, cierre)
- Control de plazos, alertas e identificador unico igual al N de solicitud
- Busqueda/reutilizacion de respuestas historicas y validacion ortografica
- Validacion funcional del modulo SAIP


### Gestion de Oficios Parlamentarios

- Levantamiento del flujo de oficios parlamentarios (Anexo 8)
- Diseno de formularios, bandejas y consolidacion de respuestas
- Implementacion del modulo (ingreso, derivacion, consolidacion, cierre)
- Control de plazos, criticidad y trazabilidad del oficio
- Validacion funcional del modulo de oficios parlamentarios


### Seguimiento Ciudadano, Notificaciones y Encuestas

- Seguimiento ciudadano (consulta de estado, historial, acuses de recibo)
- Notificaciones y alertas automaticas con plantillas configurables
- Registro multicanal de atenciones (presencial, telefonico, digital, Oficina de Partes)
- Encuestas de satisfaccion, mantenedor configurable y tablero de resultados
- Validacion funcional de seguimiento, notificaciones y encuestas


### Gestion Documental, Bandejas y Parametrizacion de Flujos

- Expediente electronico y repositorio documental por caso/solicitud/oficio
- Bandejas de trabajo, asignacion multiple y derivaciones internas
- Motor de parametrizacion de flujos (estados, formularios, reglas sin tocar codigo)
- Auditoria de cambios en configuraciones y parametros
- Validacion funcional de gestion documental y bandejas


### Administracion de Usuarios, Seguridad y Auditoria

- Gestion de usuarios, perfiles, roles y permisos
- Autenticacion e integracion con Clave Unica y AD/LDAP/Entra ID
- Auditoria y trazabilidad de acciones (usuario, fecha, modulo, accion)
- Seguridad de la informacion (encriptacion, SSL, timeout sesion, OWASP)
- Validacion funcional de seguridad, roles y auditoria


### Reporteria, Interoperabilidad y Gestion de Conocimiento

- Dashboards e indicadores operacionales (historico y tiempo real)
- Exportacion de reportes (CSV/XLSX/PDF)
- Interoperabilidad via APIs, AD/Entra ID, Clave Unica y correo institucional
- Arquitectura extensible para integracion futura de asistentes de IA via API
- Base de conocimiento (busqueda y reutilizacion de respuestas historicas)
- Validacion funcional de reporteria e interoperabilidad


### QA, Pruebas Integrales y Puesta en Marcha

- Pruebas funcionales e integracion entre todos los modulos de la plataforma
- Pruebas de seguridad y control de accesos
- Pruebas unitarias y de integracion automatizadas (cobertura minima 80%)
- Correcciones y ajustes derivados de observaciones/incidencias
- Validacion final y puesta en marcha en ambiente productivo


### Documentacion, Capacitacion y Transferencia de Codigo Fuente

- Documentacion funcional y tecnica (flujos, formularios, reglas de negocio)
- Manuales tecnicos y de usuario, guias de instalacion/despliegue/rollback
- Documentacion de APIs (Swagger/OpenAPI) y entrega de codigo fuente en GitLab institucional
- Capacitacion y sesiones de transferencia de conocimiento al equipo tecnico del cliente


### Soporte y Garantia Post-Produccion (6 meses)

- Soporte tecnico correctivo 10x5 (L-V 8:00-20:00) durante 6 meses de garantia
- Monitoreo, respaldo y mecanismos de continuidad operacional
- Gestion de incidencias, matriz de criticidad y SLA con la contraparte


### Infraestructura y DevOps

- Ambientes diferenciados dev/qa/prod, contenedores Docker y CI/CD
- Arquitectura de microservicios/APIs RESTful y estandares de despliegue
- Hardening de infraestructura (SSL, gestion de secretos, encriptacion en transito)


### PM y Coordinacion Transversal

- Gestion integral del proyecto, reuniones semanales, seguimiento de hitos y elaboracion de los 3 informes contractuales



## Supuestos

- El equipo minimo obligatorio incluye Jefe de Proyecto, Lider Tecnico, Desarrollador Full Stack (.NET/React) y Desarrollador Junior, sin reemplazos libres durante la vigencia del contrato.
- Stack tecnologico obligatorio: backend .NET (ultima LTS) en C#, frontend React 18+, base de datos SQL Server 2019+, arquitectura de microservicios/APIs REST y contenedores Docker.
- El pliego exige transferencia completa de codigo fuente y propiedad intelectual a la Subsecretaria al finalizar, con entrega progresiva en el repositorio institucional GitLab (gitlab.minenergia.cl), incluyendo guias de instalacion, despliegue y rollback -- esto incrementa las horas de documentacion tecnica y handover formal.
- Garantia minima de 6 meses posteriores a la puesta en produccion, con soporte correctivo 10x5 (lunes a viernes 8:00-20:00) sin costo adicional; su omision invalida la oferta.
- Se requiere integracion obligatoria con Clave Unica del Gobierno de Chile, y opcionalmente con Active Directory/Entra ID.
- Cobertura minima de pruebas automatizadas (unitarias + integracion) del 80% del codigo.
- Se exige accesibilidad web conforme al Decreto Supremo N1/2015 y diseno responsivo validado en 3 resoluciones (1920x1080, 768x1024, 375x667).
- Precio ofertado bajo Convenio Marco 2239-19-LR23 (Tramo 2, 500-1000 UTM), sujeto a descuento por tramo segun tabla vigente de Chilecompra.


## Riesgos

- El presupuesto maximo de 1.650 UF impuestos incluidos puede resultar ajustado frente a la amplitud del alcance (16 modulos funcionales, multiples integraciones, 80% de cobertura de tests) en un plazo de desarrollo de solo 120 dias corridos.
- El pliego admite un maximo de 4 iteraciones de correccion por informe; superado ese limite se considera incumplimiento grave, con exposicion a sanciones contractuales.
- Alta dependencia de que la Subsecretaria entregue oportunamente accesos al sistema actual, documentacion tecnica y estructura de base de datos para no atrasar el levantamiento (Objetivo Especifico N1).
- Los flujogramas de referencia (Anexos N6, N7 y N8) son referenciales y podrian ajustarse durante el levantamiento, generando retrabajo de diseno y desarrollo ya avanzado.
