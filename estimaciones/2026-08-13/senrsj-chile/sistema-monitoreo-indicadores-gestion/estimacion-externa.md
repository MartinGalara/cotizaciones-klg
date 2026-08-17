# Estimacion — senrsj-chile

**Fecha:** 2026-08-13

## Resumen

Implementacion de un Sistema de Monitoreo de Indicadores de Control de Gestion (CMI) para el Servicio Nacional de Reinsercion Social Juvenil de Chile, sobre Microsoft 365 / Power Platform / SharePoint. Incluye levantamiento, configuracion, carga inicial de 150 indicadores institucionales (PMG, CDC, ADP), gestion de compromisos y planes, medios de verificacion, reportes/dashboards, capacitacion (15-30 personas) y 6 meses de soporte y garantia. Contratacion via Convenio Marco 2239-19-LR23 (tramo 1), pagos por hitos 20/20/20/40 y sin subcontratacion permitida.

## Compromiso de esfuerzo por modulo



| Modulo | Horas | Perfiles asignados |
|--------|-------|--------------------|
| Levantamiento de requerimientos y planificacion (Entregable 1) | 176 | pm, fullstack-sr, fullstack-ssr, backend-sr |
| Arquitectura base y setup de plataforma (Power Platform / M365) | 112 | devops, backend-sr |
| Gestion de usuarios, perfiles y control de accesos | 88 | backend-sr |
| Gestion de indicadores institucionales (PMG, CDC, ADP) | 224 | backend-sr, backend-ssr |
| Seguimiento de compromisos y planes de accion (central, regional, CAD) | 124 | backend-sr |
| Medios de verificacion (gestion documental) | 52 | fullstack-ssr, backend-ssr |
| Trazabilidad, alertas, notificaciones y flujos de validacion | 104 | backend-sr, backend-ssr |
| Reportabilidad y tableros de control | 166 | frontend-sr, frontend-ssr, backend-ssr |
| Configuracion y carga inicial de 150 indicadores (Entregable 2) | 72 | fullstack-ssr, qa |
| QA y pruebas integrales | 82 | qa |
| Puesta en marcha, documentacion y acompañamiento (Entregable 3) | 144 | devops, fullstack-sr, fullstack-ssr, backend-sr |
| Capacitacion a usuarios (15-30 personas) | 64 | fullstack-ssr, fullstack-sr |
| Cierre del proyecto e Informe Final (Entregable 4) | 52 | pm, fullstack-sr |
| Soporte tecnico y garantia 6 meses | 175 | backend-sr, fullstack-ssr, pm |
| PM, coordinacion y ceremonias | 140 | pm |
| **Total** | **1775** | |

## Alcance por modulo


### Levantamiento de requerimientos y planificacion (Entregable 1)

- Reunion de inicio, kickoff, definicion de contrapartes y metodologia
- Diagnostico de la situacion actual (herramientas dispersas, procesos manuales)
- Levantamiento y validacion de requerimientos funcionales y tecnicos (PMG, CDC, ADP)
- Definicion de matriz inicial de 150 indicadores, instrumentos, compromisos y estructura de carga
- Identificacion de usuarios, perfiles y roles institucionales
- Carta Gantt del proyecto, plan de implementacion y acta de validacion


### Arquitectura base y setup de plataforma (Power Platform / M365)

- Setup entorno Power Platform / Dataverse / SharePoint (dev, qa, prod)
- Diseño de modelo de datos (indicadores, instrumentos, compromisos, MV, historicos)
- Pipeline CI/CD para soluciones Power Platform (ALM)


### Gestion de usuarios, perfiles y control de accesos

- Configuracion de perfiles admin/gestor/validador/visualizador (RBAC)
- Segmentacion por unidad organizacional, region, centro (CAD), instrumento y nivel
- Integracion con directorio institucional (Azure AD / Entra ID)


### Gestion de indicadores institucionales (PMG, CDC, ADP)

- CRUD de instrumentos de gestion (PMG, CDC, ADP y otros)
- Definicion de indicadores: metas anuales/parciales, ponderaciones, formulas de calculo, periodicidades
- Seguimiento periodico: corte, cierre, estados de avance, responsables
- Semaforizacion automatica de resultados con parametros configurables
- Carga de informacion historica de años anteriores (import + validacion)


### Seguimiento de compromisos y planes de accion (central, regional, CAD)

- CRUD de planes institucionales, compromisos, medidas, acciones e hitos
- Segmentacion multinivel (central, regional, Centros de Administracion Directa)
- Estados de avance, niveles de cumplimiento, observaciones y plan de mejora


### Medios de verificacion (gestion documental)

- Almacenamiento documental en SharePoint con metadatos e integridad
- Consulta, carga y administracion por perfil autorizado


### Trazabilidad, alertas, notificaciones y flujos de validacion

- Bitacora / audit trail (usuario, fecha, estado, historial de cambios)
- Alertas y notificaciones configurables (email + in-app)
- Flujos simples de revision y validacion (workflow con estados y comentarios)


### Reportabilidad y tableros de control

- Dashboards ejecutivos en Power BI (indicadores clave, semaforizacion, cumplimiento)
- Reportes operativos por indicador, unidad, periodo
- Filtros combinados, comparacion historica, drill-down
- Exportacion a Excel y PDF


### Configuracion y carga inicial de 150 indicadores (Entregable 2)

- Carga inicial de 150 indicadores + instrumentos + compromisos conforme a matriz validada
- Pruebas funcionales de carga, evidencia y nomina de registros


### QA y pruebas integrales

- Plan de pruebas y ejecucion de pruebas funcionales integrales
- Pruebas con contraparte tecnica del Servicio (UAT) y correccion de observaciones


### Puesta en marcha, documentacion y acompañamiento (Entregable 3)

- Deploy a produccion + configuracion + rollout
- Acompañamiento durante periodo inicial de operacion
- Manual de Usuario
- Manual de Administracion de la plataforma
- Documentacion tecnica de la solucion (arquitectura, modelo de datos, config)


### Capacitacion a usuarios (15-30 personas)

- Preparacion de material de capacitacion (videos, guias, ejercicios)
- Sesiones remotas de capacitacion (admin + usuarios finales)


### Cierre del proyecto e Informe Final (Entregable 4)

- Informe Final de Implementacion (resumen, cumplimiento, incidencias, recomendaciones)
- Version definitiva de documentacion + respaldo de configuraciones + acta recepcion conforme


### Soporte tecnico y garantia 6 meses

- Soporte reactivo L2/L3 (bolsa mensual estimada ~15-20 h/mes x 6 meses)
- Ajustes menores de configuracion y parametrizacion durante garantia
- Gestion de canal de soporte (email/portal tickets) + reportes SLA


### PM, coordinacion y ceremonias

- Direccion de proyecto (~15 semanas de desarrollo)
- Reuniones de seguimiento con contraparte, demos y refinamientos



## Supuestos

- La solucion se implementa sobre Microsoft 365 / Power Platform / SharePoint / Power BI (conforme preferencia del pliego), reutilizando licencias corporativas del Servicio.
- El Servicio provee acceso a Azure AD/Entra ID para SSO y a las bibliotecas SharePoint necesarias.
- El Servicio entrega la matriz de 150 indicadores con estructura, formulas y responsables validada al inicio del Entregable 2.
- La carga historica de años anteriores se realiza a partir de archivos estructurados (Excel/CSV) provistos por el Servicio.
- Capacitacion de 15-30 personas en modalidad remota (Teams), en 2 grupos: administradores y usuarios finales.
- Soporte y garantia 6 meses en horario habil L-V 9:00-18:00 via email + portal de tickets, con SLA acordado al inicio del proyecto.
- El equipo trabaja de forma remota; sin viajes a Santiago salvo excepciones puntuales.
- La contraparte tecnica del Servicio esta disponible para revisiones y validaciones dentro de los plazos definidos en el pliego.


## Riesgos

- Volumetria de 150 indicadores con formulas heterogeneas (PMG, CDC, ADP): mayor complejidad de la esperada puede impactar el modulo de gestion de indicadores.
- Plazos ajustados: 40 dias habiles para el Entregable 2 requieren disponibilidad continua de la contraparte para validaciones.
- Integracion con directorio institucional depende de que el Servicio provea permisos administrativos oportunos en Entra ID.
- Correcciones/aclaraciones a los entregables deben responderse en 3 dias habiles; retrasos generan aplicacion de multas.
- Dependencia de licencias Microsoft 365 / Power Platform del Servicio: si faltan licencias premium (Dataverse, Power BI Pro), afecta funcionalidades.
