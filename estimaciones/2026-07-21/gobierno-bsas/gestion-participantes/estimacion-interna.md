# Estimacion interna KLG — gobierno-bsas

**Fecha:** 2026-07-24
**Modelo comercial detectado:** bolsa-de-horas
**Moneda original de la licitacion:** ARS
**Tipo de cambio usado:** 2026-07-24

> ⚠ **SANITY CHECK PRESUPUESTO FALLADO**
>
> Suma comprometida (318345099.60 ARS, 100.5%) supera el techo del pliego (316800000.00). La formula no cierra — KLG + impuestos + partner (a ratio configurado) excede lo disponible.

## Resumen ejecutivo

Licitación del GCABA para un servicio de mantenimiento correctivo, preventivo, evolutivo y actualización tecnológica del Módulo de Gestión de Participantes (GP), bajo modalidad de bolsa de horas fija de 5.760 horas a lo largo de 12 meses, a un valor unitario de ARS 55.000/hora fijado por el pliego. El pliego exige un equipo mínimo obligatorio de dedicación exclusiva full-time (1 Desarrollador Sr, 1 Desarrollador Ssr, 1 Líder Técnico), lo que coincide matemáticamente con las 5.760 horas anuales (3 FTE x 160h/mes x 12 meses). No hay entregables discretos sino un servicio continuo de soporte con SLA estrictos (incidentes críticos 24x7x365, 30 minutos de respuesta) sobre un ecosistema .NET 8/Blazor/EF Core/MariaDB fuertemente integrado con SADE, TAD, EE, GEDO y sistemas externos (DO, SSIT, SIPSA).

## Totales estimados por KLG

| Concepto | Bajo | Alto | Compromiso al partner |
|---|---|---|---|
| Horas hombre | 4780 | 6810 | 5760 |
| Horas con IA | 3624 | 5170 | — |
| USD KLG al partner | $95600.00 | $136200.00 | — |
| Costo interno estimado | $62140.00 | $88530.00 | — |
| Monto en ARS a TC oficial (1510) | 144356000.00 | 205662000.00 | — |
| Monto en ARS a TC blue (1540) | 147224000.00 | 209748000.00 | — |
| Monto en ARS a TC mep (1526) | 145837800.00 | 207773100.00 | — |


## Comparacion con la bolsa del pliego

Bolsa fija definida por el pliego: **5760 h**.

| Escenario | Horas KLG | vs. bolsa | Status |
|---|---|---|---|
| Rango bajo | 4780 | -980 h | dentro |
| Rango alto | 6810 | +1050 h | excede |
| Compromiso propuesto | 5760 | +0 h | dentro |



## Ahorro por IA (tareas agilizables)

- **Mantenimiento Correctivo (incidencias y consultas) / Atención y resolución de incidentes críticos bajo SLA 24x7x365 (respuesta 30 min, resolución 8h hábiles)**: 5.0% agilizable — Diagnóstico y resolución en producción requiere criterio humano inmediato; IA solo asiste en búsqueda de logs/errores conocidos.
- **Mantenimiento Correctivo (incidencias y consultas) / Atención y resolución de incidentes no críticos y consultas técnicas vía mesa de tickets**: 25.0% agilizable — Triage, clasificación y borradores de respuesta a consultas recurrentes son agilizables con IA; la corrección de código sigue siendo manual.
- **Mantenimiento Correctivo (incidencias y consultas) / Diagnóstico de performance, análisis de causa raíz y revisión de logs**: 15.0% agilizable — IA puede ayudar a correlacionar logs y sugerir hipótesis, pero la validación de causa raíz requiere conocimiento del dominio SADE.
- **Mantenimiento Preventivo / Monitoreo continuo del estado del Módulo GP y detección proactiva de degradaciones**: 30.0% agilizable — Configuración de dashboards y alertas es parcialmente scaffoldeable; el análisis de tendencias requiere criterio humano.
- **Mantenimiento Preventivo / Actualizaciones periódicas de componentes conforme estándares ASI para prevenir incidencias futuras**: 25.0% agilizable — Aplicación de parches y checklist de cumplimiento son parcialmente automatizables; el testeo de impacto es manual.
- **Mantenimiento Evolutivo / Relevamiento y análisis funcional/técnico de requerimientos evolutivos (nuevas funcionalidades, integraciones)**: 20.0% agilizable — Redacción de especificaciones asistida por IA; el relevamiento con stakeholders del GCABA es presencial/manual.
- **Mantenimiento Evolutivo / Desarrollo de mejoras y nuevas funcionalidades sobre .NET 8/Blazor/EF Core (GP Web, GP Administración)**: 35.0% agilizable — Boilerplate de componentes Blazor, formularios CRUD y validaciones son agilizables; lógica de negocio de tratas/perfiles/reglas es custom.
- **Mantenimiento Evolutivo / Diseño e implementación de integraciones con ecosistema SADE (TAD, EE, GEDO) y sistemas externos (DO, SSIT, SIPSA) vía Pasarela/ESB**: 10.0% agilizable — Integraciones custom sobre ESB con esquema de reintentos propio; baja documentación pública, requiere trabajo manual y validación con el organismo.
- **Mantenimiento Evolutivo / Pruebas de aceptación, testing de integración y QA de funcionalidades evolutivas**: 15.0% agilizable — Generación de casos de prueba asistida por IA; ejecución y validación funcional con el organismo contratante es manual.
- **Actualización Tecnológica / Planificación y ejecución de migraciones/upgrades de frameworks y librerías (.NET, Blazor, EF Core, MariaDB)**: 20.0% agilizable — IA acelera detección de breaking changes y sugerencias de migración; validación de compatibilidad es manual.
- **Actualización Tecnológica / Pruebas de regresión y validación técnica/funcional posteriores a cada actualización**: 40.0% agilizable — Generación de suites de regresión automatizadas es altamente agilizable con IA.
- **Actualización Tecnológica / Monitoreo de vulnerabilidades y gestión de obsolescencia tecnológica**: 30.0% agilizable — Escaneo de dependencias y reportes de vulnerabilidades son automatizables; la remediación puede requerir criterio manual.
- **Gestión, Documentación y Transferencia de Conocimiento / Coordinación de proyecto, reuniones de seguimiento, informes mensuales de avance y consumo de horas**: 35.0% agilizable — Generación de borradores de informes mensuales y minutas es agilizable con IA; la coordinación humana con el organismo no lo es.
- **Gestión, Documentación y Transferencia de Conocimiento / Documentación técnica y funcional continua (arquitectura, casos de uso, manuales de usuario/mantenedor, diagramas ER)**: 50.0% agilizable — Documentación técnica estructurada a partir de código y specs es altamente agilizable con IA.
- **Gestión, Documentación y Transferencia de Conocimiento / Capacitación técnica y transferencia de conocimiento continua al equipo del GCABA (código, despliegue, configuración, resolución de incidencias)**: 10.0% agilizable — Material de capacitación puede prepararse con asistencia de IA, pero el dictado y validación de competencias es presencial/manual.
- **Liderazgo Técnico y Arquitectura / Definición de lineamientos de arquitectura, revisión de código y buenas prácticas de desarrollo**: 15.0% agilizable — IA puede asistir en linters y sugerencias de refactor; las decisiones arquitecturales requieren criterio senior.
- **Liderazgo Técnico y Arquitectura / Supervisión de tareas de mantenimiento, planificación de plan de trabajo (mantenimiento y evolutivos) y priorización Kanban**: 20.0% agilizable — Priorización y tableros pueden asistirse con IA; la decisión final de priorización es del líder técnico.


Reduccion total estimada: **1156h** (bajo) / **1640h** (alto).

## Gap para el partner (pliego con precio fijo)

Como el pliego fija monto total y el partner cobra ese monto al cliente, el "margen" del partner es la diferencia entre lo que factura al cliente y lo que le paga a KLG.

USD que KLG cobra al partner (rango): **$95600.00 – $136200.00**.

Compromiso KLG (unico numero para el partner): **5760 h × USD 20/h = $115200.00**.

_Nota: El monto que el partner factura al cliente (segun pliego) hay que compararlo manualmente contra estos numeros — depende de la bolsa (5760 h) por el valor unitario fijado en el pliego._


## Analisis competitivo del precio del pliego

**Modelo:** aplicamos la formula del partner (ratio fijo sobre lo que le paga a KLG). Del techo del pliego se descuentan KLG (horas promedio × rate × TC), impuestos e importe del partner. Lo que sobra es el **margen competitivo** — cuanto podemos bajar el precio de la oferta y seguir cerrando los numeros con la formula pactada.

**Horas KLG (promedio):** 5795 h ≡ **178486000.00 ARS** al rate KLG × TC vigente.

| Concepto | Valor (ARS) | % del total |
|---|---:|---:|
| Total de la licitacion | 316800000.00 | 100.0% |
| — KLG (horas promedio × rate) | 178486000.00 | 56.3% |
| — Impuestos (20% del total) | 63360000.00 | 20.0% |
| — Partner (42.9% de KLG) | 76499099.60 | 24.1% |
| = **Suma comprometida** | **318345099.60** | **100.5%** |
| = **Margen competitivo** | **-1545099.60** | **-0.5%** |

Sin margen competitivo: la suma KLG + impuestos + partner (100.5%) supera el 100% del techo del pliego. Descartar u obtener descuento del partner.

_TC USD → ARS: 1540.0000._



## Viabilidad

- **Numerica (rate vs costo):** viable
- **Cualitativa (subagent):** ajustado
  - Razones: El valor unitario definido por el pliego equivale, a tipo de cambio vigente, a un rate sensiblemente por encima del rate estándar de KLG al partner y del costo interno, lo que en principio deja margen atractivo. Sin embargo, la naturaleza de bolsa de horas fija con dedicación exclusiva full-time, los SLA 24x7x365 para incidentes críticos, y la exigencia de integraciones complejas y poco documentadas contra el ecosistema SADE introducen riesgo operativo real de sobreconsumo de horas no cubierto por el precio fijo del pliego. La viabilidad depende fuertemente de la estructura comercial con el partner que presenta la oferta y de la disciplina en la gestión de guardias/SLA.
  - Sugerencias: Validar con el partner la estructura de reparto de margen antes de confirmar participación; negociar internamente un colchón de horas de guardia fuera de la bolsa fija o un esquema de rotación que minimice el costo de disponibilidad 24x7; profundizar el relevamiento técnico de las integraciones SADE/ESB durante la etapa de oferta para reducir el riesgo de subestimación en evolutivos.
  

## Supuestos (visibles al partner)

- Se asume un equipo mínimo obligatorio de dedicación exclusiva full-time (1 Desarrollador Sr, 1 Desarrollador Ssr, 1 Líder Técnico) durante los 12 meses, conforme lo exige el pliego.
- Se asume prestación 100% remota/virtual, habilitada por el pliego, sin costos de traslado ni presencialidad obligatoria sostenida en oficinas del organismo contratante.
- Se asume que el equipo asignado ya cuenta con expertise consolidado en .NET 8, Blazor WebAssembly/Server, EF Core y MariaDB, sin curva de aprendizaje adicional relevante en el stack base.
- No se incluye en esta estimación el costo de licencias de software, infraestructura ni conectividad, que según el pliego corren por cuenta exclusiva del adjudicatario.
- El valor unitario por hora y el monto total del contrato están fijados por el propio pliego y no son negociables por el oferente; no se contemplan ajustes por inflación durante los 12 meses de vigencia.


## Supuestos internos KLG (no compartidos)

- Se asume distribución aproximada del esfuerzo entre correctivo (~30%), preventivo (~10%), evolutivo (~35%), actualización tecnológica (~10%) y gestión/documentación/liderazgo (~15%), ya que el pliego no detalla proporciones exactas entre tipos de mantenimiento.
- Se asume que KLG participa como subcontratista/partner técnico de un oferente/adjudicatario que presenta la oferta económica formal ante el organismo contratante, y no como oferente directo.
- Se asume que la disponibilidad 24x7x365 para incidentes críticos se cubre mediante un esquema de guardias rotativas dentro del mismo equipo de 3 personas, sin recursos adicionales de guardia contemplados aparte de la bolsa de horas fija.


## Riesgos (visibles al partner)

- Los SLA son muy estrictos (respuesta en 30 minutos a incidentes críticos, disponibilidad 24x7x365), lo que exige guardia permanente y deja poco margen ante picos de demanda.
- Las integraciones con el ecosistema SADE (TAD, EE, GEDO, Pasarela/ESB) y sistemas externos tienen baja documentación pública disponible, lo que incrementa el riesgo de esfuerzo no previsto en desarrollos evolutivos que las involucren.
- El pliego exige transferencia de conocimiento continua y activa hacia el personal del organismo contratante, orientada a lograr su independencia técnica, lo que podría reducir la probabilidad de renovación del contrato a mediano plazo.
- Existen penalidades contractuales bajo la Ley 2.095 y su decreto reglamentario por incumplimiento de SLA o de la transferencia de conocimiento, con posibilidad de no certificación de horas o tickets no conformes.
- El pliego no fija consumo mínimo ni máximo mensual de horas, lo que puede generar picos de demanda no lineales durante el año y complicar la planificación de capacidad del equipo.


## Riesgos internos KLG (no compartidos)

- La dedicación exclusiva y full-time del equipo asignado durante 12 meses limita la flexibilidad de KLG para reasignar esos recursos a otros proyectos, generando un costo de oportunidad relevante a nivel de portfolio.
- El contrato está denominado en pesos argentinos a precio fijo por 12 meses sin cláusula de ajuste explícita identificada; esto expone a KLG a riesgo cambiario e inflacionario sobre todo el período de ejecución.


