# Estimacion — corfo-chile

**Fecha:** 2026-08-17

## Resumen

Relicitacion CORFO para desarrollo e implementacion del SGP BackOffice — plataforma interna de gestion de proyectos beneficiados con subsidios. Alcance: 8 modulos funcionales (configuracion, cartera, revision informes, revision modificaciones, solicitudes, gestion financiera, mantenedores, gestion de cierre, reporteria) sobre stack .NET Core 8 C# / React 18 FluentUI 9 / SQL Server 2022 con integracion a Framework Corfo, API Corfo (archivos y firma electronica) y WS legados SOAP. Plazo 6 meses, 6 hitos de pago. La Gran Compra anterior fue declarada desierta.

## Compromiso de esfuerzo por modulo



| Modulo | Horas | Perfiles asignados |
|--------|-------|--------------------|
| Setup, arquitectura y DevOps | 268 | fullstack-sr, backend-sr, devops |
| Modulo Configuracion (RBAC, perfiles, permisos) | 290 | backend-sr, frontend-ssr, backend-ssr, qa |
| Modulo Gestion Cartera de Proyectos | 395 | backend-sr, frontend-sr, backend-ssr, qa |
| Modulo Revision de Informes | 410 | backend-sr, frontend-sr, qa |
| Modulo Revision de Modificaciones | 260 | backend-sr, frontend-ssr, backend-ssr, qa |
| Modulo Solicitudes (comunicacion bidireccional beneficiario-Corfo) | 370 | backend-sr, frontend-sr, backend-ssr, qa |
| Modulo Gestion Financiera (rendiciones y pagos) | 545 | backend-sr, frontend-sr, qa |
| Modulo Mantenedores | 210 | backend-ssr, frontend-ssr, qa |
| Modulo Gestion de Cierre | 290 | backend-sr, frontend-ssr, qa |
| Modulo Reporteria | 320 | backend-sr, frontend-ssr, qa |
| Integraciones transversales (Framework Corfo, APIs, SOAP legado, Motor de Reglas) | 260 | backend-sr |
| QA formal, E2E y aceptacion con cliente | 250 | qa |
| Gestion de proyecto y analisis funcional | 610 | pm |
| Documentacion, handover y capacitacion | 274 | backend-sr, backend-ssr, fullstack-sr, devops |
| **Total** | **4752** | |

## Alcance por modulo


### Setup, arquitectura y DevOps

- Setup inicial del proyecto, integracion con Framework Corfo, estructura de repos y base solucion .NET 8 + React 18 FluentUI 9
- Diseno arquitectonico end-to-end + documentacion en Enterprise Architect (plantilla Corfo)
- CI/CD con Azure DevOps + servicios contenerizados Docker + cobertura Coverlet Collector
- Modelo de datos SQL Server 2022 + diccionario de datos + scripts de migracion


### Modulo Configuracion (RBAC, perfiles, permisos)

- Backend RBAC granular por funcionalidad (crear/editar/leer/eliminar) + perfiles configurables
- Frontend administracion de perfiles, permisos y usuarios (FluentUI 9)
- CRUD de configuraciones parametricas del sistema
- Tests unitarios BE+FE + integracion (cobertura Coverlet)


### Modulo Gestion Cartera de Proyectos

- Backend gestion cartera: estados, transiciones, asignacion, datos claves del proyecto
- Frontend cartera + busqueda avanzada + filtros combinados + detalle proyecto
- CRUD y auditoria completa de cambios sobre proyectos (audit trail)
- Tests unitarios e integracion del modulo cartera


### Modulo Revision de Informes

- Backend workflow de revision de informes tecnicos y financieros con estados y observaciones
- Frontend visor de informes + comentarios + trazabilidad revision
- Integracion con API Corfo de firma electronica (simple y avanzada) sobre cartas de resultados
- Generacion de cartas de resultados con templates
- Tests unitarios e integracion revision informes


### Modulo Revision de Modificaciones

- Backend workflow de revision de modificaciones a proyectos (planificacion, beneficiario, participantes)
- Frontend workflow modificaciones + historial + comparador
- CRUD con audit trail sobre modificaciones
- Tests unitarios e integracion


### Modulo Solicitudes (comunicacion bidireccional beneficiario-Corfo)

- Backend gestion de solicitudes: estados, tipos, ruteo por area de negocio, SLA
- Frontend bandeja de solicitudes + threads + adjuntos
- Notificaciones por email transaccional (integracion mail Corfo)
- CRUD, adjuntos y auditoria de solicitudes
- Tests unitarios e integracion modulo solicitudes


### Modulo Gestion Financiera (rendiciones y pagos)

- Backend rendiciones financieras: validaciones, calculos, reglas contables, motor de reglas MS Rules Engine
- Frontend rendiciones + carga masiva de documentos + validaciones en vivo
- Motor de gestion de pagos + integraciones a cuentas bancarias (WS legado SOAP)
- Reportes financieros basicos del modulo (para gestion interna)
- Tests unitarios e integracion modulo financiero (foco alto por criticidad)


### Modulo Mantenedores

- Backend CRUD de multiples tablas maestras (areas, tipos, categorias, regiones, etc)
- Frontend administracion de mantenedores (grillas + formularios generalizados)
- Tests unitarios modulo mantenedores


### Modulo Gestion de Cierre

- Backend proceso de cierre de proyectos: validaciones finales, generacion resolutivo
- Frontend workflow de cierre + checklist + confirmaciones
- Generacion cartas de cierre + integracion firma electronica
- Tests unitarios e integracion cierre


### Modulo Reporteria

- Diseno de reportes + templates + parametrizacion (con Areas de Negocio Corfo)
- Backend reporteria + exports (CSV/XLSX/PDF)
- Frontend dashboards + filtros + graficos institucionales
- Tests unitarios e integracion reporteria


### Integraciones transversales (Framework Corfo, APIs, SOAP legado, Motor de Reglas)

- Integracion Framework Corfo + WebAPI Corfo (manejo de archivos)
- Integracion WS SOAP legado (ej: PX000020_CuentasBancarias y otros)
- Configuracion y uso de Microsoft Rules Engine (motor de reglas transversal)


### QA formal, E2E y aceptacion con cliente

- E2E de flujos criticos (rendiciones, cierre, firma electronica, solicitudes)
- Setup fixtures + seed data + cobertura Coverlet Collector
- Iteraciones formales de QA con equipo del cliente (correcciones hito a hito)


### Gestion de proyecto y analisis funcional

- Jefe de proyecto: coordinacion, reuniones ejecutivas mensuales, tacticas quincenales, operativas diarias (6 meses)
- Analista funcional: levantamiento fino, refinamiento de historias, validacion con areas de negocio
- Coordinacion de entregables e informes por hito (6 hitos) + gestion de riesgos


### Documentacion, handover y capacitacion

- Documentacion tecnica en Enterprise Architect (plantilla institucional Corfo) — incluye impacto por transferencia de codigo fuente
- Documentacion funcional y manuales en Wiki Azure DevOps
- Capacitacion a funcionarios y equipo tecnico de Corfo (incluye handover formal por transferencia)
- Puesta en produccion, migracion, coordinacion con infra Corfo y estabilizacion



## Supuestos

- Stack .NET Core 8 C# + React 18 + FluentUI 9 + SQL Server 2022 + Docker segun art. 31 de la Intencion de Compra.
- Metodologia agil con salidas por modulos y 6 hitos de pago segun art. 32.
- Documentacion en Enterprise Architect y Wiki Azure DevOps con plantillas Corfo.
- Uso obligatorio de Framework Corfo, API Corfo (archivos + firma electronica) y Motor de Reglas Microsoft.
- Transferencia de codigo fuente y propiedad intelectual a Corfo al finalizar el contrato — impacto ~10-15% sobre horas de documentacion, handover y capacitacion.
- Cobertura de codigo obligatoria (Coverlet Collector) en BE y FE para toda clase creada.
- Requerimientos funcionales estan completos y aprobados por Corfo (art. 33.C).
- 6 meses de ejecucion con hitos por modulo. Reuniones ejecutivas mensuales, tacticas quincenales y operativas diarias.


## Riesgos

- Integraciones con WS legado SOAP (ej: cuentas bancarias) y APIs Corfo propietarias — riesgo tipico de trial-and-error contra sistemas reales.
- Motor de Reglas Microsoft es tecnologia especifica que puede requerir curva de aprendizaje.
- Firma electronica simple y avanzada tiene sensibilidad legal (Ley 19.799) — validacion humana intensiva.
- 6 meses son ajustados para 8 modulos + integraciones + capacitacion. Cronograma de la Gran Compra anterior fue causal de descarte de 6 de 7 oferentes.
- Umbral de puntaje tecnico de corte fue 85 puntos en el proceso previo; propuesta tecnica debe ser muy detallada (SOAINT obtuvo solo 37).
- Sanciones por incumplimiento de hitos pueden alcanzar hasta 30% del monto total.
