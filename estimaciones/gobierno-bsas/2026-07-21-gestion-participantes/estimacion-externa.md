# Estimacion — gobierno-bsas

**Fecha:** 2026-07-22

## Resumen

Licitación del GCABA para un servicio de mantenimiento correctivo, preventivo, evolutivo y actualización tecnológica del Módulo de Gestión de Participantes (GP), bajo modalidad de bolsa de horas fija de 5.760 horas a lo largo de 12 meses, a un valor unitario de ARS 55.000/hora fijado por el pliego. El pliego exige un equipo mínimo obligatorio de dedicación exclusiva full-time (1 Desarrollador Sr, 1 Desarrollador Ssr, 1 Líder Técnico), lo que coincide matemáticamente con las 5.760 horas anuales (3 FTE x 160h/mes x 12 meses). No hay entregables discretos sino un servicio continuo de soporte con SLA estrictos (incidentes críticos 24x7x365, 30 minutos de respuesta) sobre un ecosistema .NET 8/Blazor/EF Core/MariaDB fuertemente integrado con SADE, TAD, EE, GEDO y sistemas externos (DO, SSIT, SIPSA).

## Compromiso de esfuerzo por modulo

_Distribucion propuesta sobre la bolsa fija de **5760 h** definida por el pliego._

| Modulo | Horas | Perfiles asignados |
|--------|-------|--------------------|
| Mantenimiento Correctivo (incidencias y consultas) | 1466 | backend-sr, backend-ssr |
| Mantenimiento Preventivo | 497 | devops, backend-sr |
| Mantenimiento Evolutivo | 1913 | fullstack-sr, fullstack-ssr, backend-sr, qa |
| Actualización Tecnológica | 552 | backend-sr, qa, devops |
| Gestión, Documentación y Transferencia de Conocimiento | 736 | pm, backend-ssr, backend-sr |
| Liderazgo Técnico y Arquitectura | 596 | backend-sr |
| **Total** | **5760** | |

## Alcance por modulo


### Mantenimiento Correctivo (incidencias y consultas)

- Atención y resolución de incidentes críticos bajo SLA 24x7x365 (respuesta 30 min, resolución 8h hábiles)
- Atención y resolución de incidentes no críticos y consultas técnicas vía mesa de tickets
- Diagnóstico de performance, análisis de causa raíz y revisión de logs


### Mantenimiento Preventivo

- Monitoreo continuo del estado del Módulo GP y detección proactiva de degradaciones
- Actualizaciones periódicas de componentes conforme estándares ASI para prevenir incidencias futuras


### Mantenimiento Evolutivo

- Relevamiento y análisis funcional/técnico de requerimientos evolutivos (nuevas funcionalidades, integraciones)
- Desarrollo de mejoras y nuevas funcionalidades sobre .NET 8/Blazor/EF Core (GP Web, GP Administración)
- Diseño e implementación de integraciones con ecosistema SADE (TAD, EE, GEDO) y sistemas externos (DO, SSIT, SIPSA) vía Pasarela/ESB
- Pruebas de aceptación, testing de integración y QA de funcionalidades evolutivas


### Actualización Tecnológica

- Planificación y ejecución de migraciones/upgrades de frameworks y librerías (.NET, Blazor, EF Core, MariaDB)
- Pruebas de regresión y validación técnica/funcional posteriores a cada actualización
- Monitoreo de vulnerabilidades y gestión de obsolescencia tecnológica


### Gestión, Documentación y Transferencia de Conocimiento

- Coordinación de proyecto, reuniones de seguimiento, informes mensuales de avance y consumo de horas
- Documentación técnica y funcional continua (arquitectura, casos de uso, manuales de usuario/mantenedor, diagramas ER)
- Capacitación técnica y transferencia de conocimiento continua al equipo del GCABA (código, despliegue, configuración, resolución de incidencias)


### Liderazgo Técnico y Arquitectura

- Definición de lineamientos de arquitectura, revisión de código y buenas prácticas de desarrollo
- Supervisión de tareas de mantenimiento, planificación de plan de trabajo (mantenimiento y evolutivos) y priorización Kanban



## Supuestos

- Se asume un equipo mínimo obligatorio de dedicación exclusiva full-time (1 Desarrollador Sr, 1 Desarrollador Ssr, 1 Líder Técnico) durante los 12 meses, conforme lo exige el pliego.
- Se asume prestación 100% remota/virtual, habilitada por el pliego, sin costos de traslado ni presencialidad obligatoria sostenida en oficinas del organismo contratante.
- Se asume que el equipo asignado ya cuenta con expertise consolidado en .NET 8, Blazor WebAssembly/Server, EF Core y MariaDB, sin curva de aprendizaje adicional relevante en el stack base.
- No se incluye en esta estimación el costo de licencias de software, infraestructura ni conectividad, que según el pliego corren por cuenta exclusiva del adjudicatario.
- El valor unitario por hora y el monto total del contrato están fijados por el propio pliego y no son negociables por el oferente; no se contemplan ajustes por inflación durante los 12 meses de vigencia.


## Riesgos

- Los SLA son muy estrictos (respuesta en 30 minutos a incidentes críticos, disponibilidad 24x7x365), lo que exige guardia permanente y deja poco margen ante picos de demanda.
- Las integraciones con el ecosistema SADE (TAD, EE, GEDO, Pasarela/ESB) y sistemas externos tienen baja documentación pública disponible, lo que incrementa el riesgo de esfuerzo no previsto en desarrollos evolutivos que las involucren.
- El pliego exige transferencia de conocimiento continua y activa hacia el personal del organismo contratante, orientada a lograr su independencia técnica, lo que podría reducir la probabilidad de renovación del contrato a mediano plazo.
- Existen penalidades contractuales bajo la Ley 2.095 y su decreto reglamentario por incumplimiento de SLA o de la transferencia de conocimiento, con posibilidad de no certificación de horas o tickets no conformes.
- El pliego no fija consumo mínimo ni máximo mensual de horas, lo que puede generar picos de demanda no lineales durante el año y complicar la planificación de capacidad del equipo.
