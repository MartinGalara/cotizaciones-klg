# Estimacion interna KLG — corfo-chile

**Fecha:** 2026-08-17
**Modelo comercial detectado:** proyecto
**Moneda original de la licitacion:** UF
**Tipo de cambio usado:** 2026-08-17

## Resumen ejecutivo

Relicitacion CORFO para desarrollo e implementacion del SGP BackOffice — plataforma interna de gestion de proyectos beneficiados con subsidios. Alcance: 8 modulos funcionales (configuracion, cartera, revision informes, revision modificaciones, solicitudes, gestion financiera, mantenedores, gestion de cierre, reporteria) sobre stack .NET Core 8 C# / React 18 FluentUI 9 / SQL Server 2022 con integracion a Framework Corfo, API Corfo (archivos y firma electronica) y WS legados SOAP. Plazo 6 meses, 6 hitos de pago. La Gran Compra anterior fue declarada desierta.

## Totales estimados por KLG

| Concepto | Bajo | Alto | Compromiso al partner |
|---|---|---|---|
| Horas hombre | 3850 | 5654 | 3850 |
| Horas con IA | 2847 | 4169 | — |
| USD KLG al partner | $77000.00 | $113080.00 | — |
| Costo interno estimado | $50050.00 | $73502.00 | — |
| Monto en UF | 1721.01 | 2527.43 | — |


## Vigencia

- Meses de desarrollo: **6**


## Ahorro por IA (tareas agilizables)

- **Setup, arquitectura y DevOps / Setup inicial del proyecto, integracion con Framework Corfo, estructura de repos y base solucion .NET 8 + React 18 FluentUI 9**: 30.0% agilizable — Scaffolding y bootstrapping de solucion agilizables con IA.
- **Setup, arquitectura y DevOps / Diseno arquitectonico end-to-end + documentacion en Enterprise Architect (plantilla Corfo)**: 25.0% agilizable — Templates arquitectonicos apoyados por IA; decisiones humanas.
- **Setup, arquitectura y DevOps / CI/CD con Azure DevOps + servicios contenerizados Docker + cobertura Coverlet Collector**: 35.0% agilizable — Pipelines YAML y Dockerfiles generables con IA.
- **Setup, arquitectura y DevOps / Modelo de datos SQL Server 2022 + diccionario de datos + scripts de migracion**: 30.0% agilizable — DDL y diccionario aceleran con IA sobre entidades definidas.
- **Modulo Configuracion (RBAC, perfiles, permisos) / Backend RBAC granular por funcionalidad (crear/editar/leer/eliminar) + perfiles configurables**: 30.0% agilizable — Patrones RBAC estandar con asistencia IA.
- **Modulo Configuracion (RBAC, perfiles, permisos) / Frontend administracion de perfiles, permisos y usuarios (FluentUI 9)**: 35.0% agilizable — Formularios y tablas admin bien tipados.
- **Modulo Configuracion (RBAC, perfiles, permisos) / CRUD de configuraciones parametricas del sistema**: 45.0% agilizable — CRUD estandar sobre patrones conocidos.
- **Modulo Configuracion (RBAC, perfiles, permisos) / Tests unitarios BE+FE + integracion (cobertura Coverlet)**: 45.0% agilizable — Tests derivados de contratos.
- **Modulo Gestion Cartera de Proyectos / Backend gestion cartera: estados, transiciones, asignacion, datos claves del proyecto**: 20.0% agilizable — Logica de negocio compleja del ciclo de vida del beneficio.
- **Modulo Gestion Cartera de Proyectos / Frontend cartera + busqueda avanzada + filtros combinados + detalle proyecto**: 25.0% agilizable — UX especifica sobre patron de tablas maestras.
- **Modulo Gestion Cartera de Proyectos / CRUD y auditoria completa de cambios sobre proyectos (audit trail)**: 35.0% agilizable — Audit trail patronizable.
- **Modulo Gestion Cartera de Proyectos / Tests unitarios e integracion del modulo cartera**: 45.0% agilizable — Casos de prueba derivados de spec.
- **Modulo Revision de Informes / Backend workflow de revision de informes tecnicos y financieros con estados y observaciones**: 20.0% agilizable — Workflow con logica de negocio propia.
- **Modulo Revision de Informes / Frontend visor de informes + comentarios + trazabilidad revision**: 25.0% agilizable — UX custom con FluentUI.
- **Modulo Revision de Informes / Integracion con API Corfo de firma electronica (simple y avanzada) sobre cartas de resultados**: 10.0% agilizable — Integracion legacy con documentacion propietaria; trial-and-error.
- **Modulo Revision de Informes / Generacion de cartas de resultados con templates**: 30.0% agilizable — Templates de documentos agilizables.
- **Modulo Revision de Informes / Tests unitarios e integracion revision informes**: 45.0% agilizable — Casos derivados de RN.
- **Modulo Revision de Modificaciones / Backend workflow de revision de modificaciones a proyectos (planificacion, beneficiario, participantes)**: 20.0% agilizable — Reglas de negocio propias de CORFO.
- **Modulo Revision de Modificaciones / Frontend workflow modificaciones + historial + comparador**: 30.0% agilizable — Vistas de diff comunes con IA.
- **Modulo Revision de Modificaciones / CRUD con audit trail sobre modificaciones**: 40.0% agilizable — Patron CRUD conocido.
- **Modulo Revision de Modificaciones / Tests unitarios e integracion**: 45.0% agilizable — Tests derivados de spec.
- **Modulo Solicitudes (comunicacion bidireccional beneficiario-Corfo) / Backend gestion de solicitudes: estados, tipos, ruteo por area de negocio, SLA**: 20.0% agilizable — Reglas de ruteo custom.
- **Modulo Solicitudes (comunicacion bidireccional beneficiario-Corfo) / Frontend bandeja de solicitudes + threads + adjuntos**: 25.0% agilizable — UX propia con FluentUI 9.
- **Modulo Solicitudes (comunicacion bidireccional beneficiario-Corfo) / Notificaciones por email transaccional (integracion mail Corfo)**: 40.0% agilizable — Templates de email agilizables.
- **Modulo Solicitudes (comunicacion bidireccional beneficiario-Corfo) / CRUD, adjuntos y auditoria de solicitudes**: 40.0% agilizable — Patron conocido.
- **Modulo Solicitudes (comunicacion bidireccional beneficiario-Corfo) / Tests unitarios e integracion modulo solicitudes**: 45.0% agilizable — Casos desde spec.
- **Modulo Gestion Financiera (rendiciones y pagos) / Backend rendiciones financieras: validaciones, calculos, reglas contables, motor de reglas MS Rules Engine**: 15.0% agilizable — Logica contable y compliance custom; poca aceleracion con IA.
- **Modulo Gestion Financiera (rendiciones y pagos) / Frontend rendiciones + carga masiva de documentos + validaciones en vivo**: 25.0% agilizable — Formularios financieros complejos.
- **Modulo Gestion Financiera (rendiciones y pagos) / Motor de gestion de pagos + integraciones a cuentas bancarias (WS legado SOAP)**: 15.0% agilizable — Integracion critica con sistemas legacy.
- **Modulo Gestion Financiera (rendiciones y pagos) / Reportes financieros basicos del modulo (para gestion interna)**: 30.0% agilizable — Reportes patronizables.
- **Modulo Gestion Financiera (rendiciones y pagos) / Tests unitarios e integracion modulo financiero (foco alto por criticidad)**: 40.0% agilizable — Casos desde reglas contables.
- **Modulo Mantenedores / Backend CRUD de multiples tablas maestras (areas, tipos, categorias, regiones, etc)**: 50.0% agilizable — Multiples CRUDs identicos; boilerplate ideal para IA.
- **Modulo Mantenedores / Frontend administracion de mantenedores (grillas + formularios generalizados)**: 45.0% agilizable — Componente generico reusado.
- **Modulo Mantenedores / Tests unitarios modulo mantenedores**: 50.0% agilizable — Tests repetitivos ideales para IA.
- **Modulo Gestion de Cierre / Backend proceso de cierre de proyectos: validaciones finales, generacion resolutivo**: 20.0% agilizable — Reglas de cierre CORFO custom.
- **Modulo Gestion de Cierre / Frontend workflow de cierre + checklist + confirmaciones**: 30.0% agilizable — UX propia con FluentUI.
- **Modulo Gestion de Cierre / Generacion cartas de cierre + integracion firma electronica**: 15.0% agilizable — Integracion API Corfo firma.
- **Modulo Gestion de Cierre / Tests unitarios e integracion cierre**: 45.0% agilizable — Tests desde spec.
- **Modulo Reporteria / Diseno de reportes + templates + parametrizacion (con Areas de Negocio Corfo)**: 30.0% agilizable — Templates de reporte agilizables.
- **Modulo Reporteria / Backend reporteria + exports (CSV/XLSX/PDF)**: 35.0% agilizable — Exports estandar con IA.
- **Modulo Reporteria / Frontend dashboards + filtros + graficos institucionales**: 30.0% agilizable — Widgets patronizados.
- **Modulo Reporteria / Tests unitarios e integracion reporteria**: 45.0% agilizable — Tests desde spec.
- **Integraciones transversales (Framework Corfo, APIs, SOAP legado, Motor de Reglas) / Integracion Framework Corfo + WebAPI Corfo (manejo de archivos)**: 10.0% agilizable — Framework propietario sin documentacion publica.
- **Integraciones transversales (Framework Corfo, APIs, SOAP legado, Motor de Reglas) / Integracion WS SOAP legado (ej: PX000020_CuentasBancarias y otros)**: 15.0% agilizable — SOAP + descubrimiento manual de contratos.
- **Integraciones transversales (Framework Corfo, APIs, SOAP legado, Motor de Reglas) / Configuracion y uso de Microsoft Rules Engine (motor de reglas transversal)**: 20.0% agilizable — Configuracion custom sobre motor MS.
- **QA formal, E2E y aceptacion con cliente / E2E de flujos criticos (rendiciones, cierre, firma electronica, solicitudes)**: 30.0% agilizable — Scripts base agilizables; escenarios humanos.
- **QA formal, E2E y aceptacion con cliente / Setup fixtures + seed data + cobertura Coverlet Collector**: 45.0% agilizable — Seed y fixtures agilizables.
- **QA formal, E2E y aceptacion con cliente / Iteraciones formales de QA con equipo del cliente (correcciones hito a hito)**: 5.0% agilizable — Depende del equipo QA de Corfo.
- **Gestion de proyecto y analisis funcional / Jefe de proyecto: coordinacion, reuniones ejecutivas mensuales, tacticas quincenales, operativas diarias (6 meses)**: 10.0% agilizable — IA asiste en minutas e informes.
- **Gestion de proyecto y analisis funcional / Analista funcional: levantamiento fino, refinamiento de historias, validacion con areas de negocio**: 15.0% agilizable — Mejor estructura con IA; entrevistas humanas.
- **Gestion de proyecto y analisis funcional / Coordinacion de entregables e informes por hito (6 hitos) + gestion de riesgos**: 15.0% agilizable — Templates de informes agilizables.
- **Documentacion, handover y capacitacion / Documentacion tecnica en Enterprise Architect (plantilla institucional Corfo) — incluye impacto por transferencia de codigo fuente**: 40.0% agilizable — Documentacion tecnica agilizable con IA.
- **Documentacion, handover y capacitacion / Documentacion funcional y manuales en Wiki Azure DevOps**: 45.0% agilizable — Docs funcionales agilizables.
- **Documentacion, handover y capacitacion / Capacitacion a funcionarios y equipo tecnico de Corfo (incluye handover formal por transferencia)**: 15.0% agilizable — Materiales agilizables; sesiones humanas.
- **Documentacion, handover y capacitacion / Puesta en produccion, migracion, coordinacion con infra Corfo y estabilizacion**: 15.0% agilizable — Coordinacion humana con equipos internos.


Reduccion total estimada: **1003h** (bajo) / **1485h** (alto).

## Sugerencias de precio al partner

Rangos en USD sobre el precio base KLG:

| Margen | USD bajo | USD alto |
|---|---|---|
| +15% | $88550.00 | $130042.00 |
| +20% | $92400.00 | $135696.00 |
| +25% | $96250.00 | $141350.00 |


## Analisis competitivo del precio del pliego

**Modelo:** aplicamos la formula del partner (ratio fijo sobre lo que le paga a KLG). Del techo del pliego se descuentan KLG (horas promedio × rate × TC), impuestos e importe del partner. Lo que sobra es el **margen competitivo** — cuanto podemos bajar el precio de la oferta y seguir cerrando los numeros con la formula pactada.

**Horas KLG (promedio):** 4752 h ≡ **2124.22 UF** al rate KLG × TC vigente.

| Concepto | Valor (UF) | % del total |
|---|---:|---:|
| Total de la licitacion | 9230.78 | 100.0% |
| — KLG (horas promedio × rate) | 2124.22 | 23.0% |
| — Impuestos (20% del total) | 1846.16 | 20.0% |
| — Partner (42.9% de KLG) | 910.44 | 9.9% |
| = **Suma comprometida** | **4880.82** | **52.9%** |
| = **Margen competitivo** | **4349.96** | **47.1%** |

Margen competitivo saludable (47.1%). Podes bajar el precio del pliego para ser mas competitivo, o negociar mejor pago a KLG con el partner.

_TC USD → UF: 0.0224._



## Analisis competitivo — Escenario SDD (Specification-Driven Development)

**Metodo:** aplicamos el metodo SDD KLG (ver `catalogo/sdd-klg.md`): SDDs formales por dominio → codigo generado + verificado desde spec → docs son los SDDs mismos. La reduccion se aplica **tarea por tarea** en base al campo `sdd_reduccion_pct` que el estimador asigna, condicionado por bloqueantes del pliego.

**Estado de viabilidad SDD:** `restringido` (factor de ahorro aplicable: **90%**)

**Bloqueantes detectados en el pliego:**
- B4: metodologia agil obligatoria con salidas por modulos y esquema de reuniones ejecutivas/tacticas/operativas (fuente: art. 33.D 'Alcance general' y art. 33.B 'Seguimiento')
- B3: documentacion obligatoria en Enterprise Architect y Wiki Azure DevOps con plantillas institucionales Corfo (fuente: art. 31 puntos 5 y 6)
- B3: uso obligatorio de Framework Corfo como marco de trabajo institucional (fuente: art. 31 punto b)


### Comparativa Tradicional vs SDD

| Concepto | Tradicional | SDD | Ahorro |
|---|---:|---:|---:|
| Horas KLG (promedio) | 4752 h | 3319 h | **-1433 h (30.2%)** |
| KLG en UF | 2124.22 | 1483.52 | -640.71 |
| Suma comprometida | 4880.82 (52.9%) | 3965.51 (43.0%) | — |
| **Margen competitivo** | **4349.96 (47.1%)** | **5265.27 (57.0%)** | — |

### Descomposicion del escenario SDD

| Concepto | Valor (UF) | % del total |
|---|---:|---:|
| Total de la licitacion | 9230.78 | 100.0% |
| — KLG SDD (horas reducidas × rate) | 1483.52 | 16.1% |
| — Impuestos (20% del total) | 1846.16 | 20.0% |
| — Partner (42.9% de KLG SDD) | 635.83 | 6.9% |
| = **Suma comprometida SDD** | **3965.51** | **43.0%** |
| = **Margen competitivo SDD** | **5265.27** | **57.0%** |

Escenario SDD con margen saludable (57.0%). El metodo SDD abre espacio real para bajar el precio o negociar mejor con el partner.

### Semaforo doble

- **Tradicional:** 47.1% margen — saludable
- **SDD:** 57.0% margen — saludable

_Nota del estimador sobre SDD:_ SDD aplica con restricciones: los SDDs sirven como borradores de trabajo y se re-formatean al final a las plantillas Enterprise Architect y Wiki Azure DevOps requeridas por Corfo. La metodologia agil declarada encaja como contenedor de los artefactos SDD; ahorro esperado se conserva ~90%. Palancas SDD mas fuertes en este pliego: modulo mantenedores (multiples CRUDs identicos), configuracion (RBAC patronizable), reporteria (templates), y documentacion tecnica. Palancas debiles: integraciones legacy (Framework Corfo, WS SOAP, Motor de Reglas MS) y firma electronica API Corfo.



## Viabilidad

- **Numerica (rate vs costo):** viable
- **Cualitativa (subagent):** no-viable
  - Razones: PRESENCIALIDAD (razon principal): Art. 33.A.a del pliego autoriza a Corfo a solicitar reuniones presenciales en sus dependencias (Moneda 921, piso 5, Santiago Centro) y art. 33.A.b obliga al Contratista a llevar notebooks fisicos a las oficinas de Corfo para ser configurados en el dominio antes de la llegada del equipo. Ambas clausulas son incompatibles con la operativa 100% remota de KLG desde Argentina y gatillan el descarte automatico por la regla dura de presencialidad. La estimacion de horas/modulos/perfiles se realiza igual para negociacion eventual con partner si Corfo autorizara excepcion 100% remoto.
  - Sugerencias: Solo pursuit si el partner puede negociar excepcion 100% remoto (Teams para todas las reuniones y provision virtual de equipamiento) o si el partner asume la parte presencial con recursos locales en Chile y KLG opera como subcontratista offshore de la parte de desarrollo.
  

## Supuestos (visibles al partner)

- Stack .NET Core 8 C# + React 18 + FluentUI 9 + SQL Server 2022 + Docker segun art. 31 de la Intencion de Compra.
- Metodologia agil con salidas por modulos y 6 hitos de pago segun art. 32.
- Documentacion en Enterprise Architect y Wiki Azure DevOps con plantillas Corfo.
- Uso obligatorio de Framework Corfo, API Corfo (archivos + firma electronica) y Motor de Reglas Microsoft.
- Transferencia de codigo fuente y propiedad intelectual a Corfo al finalizar el contrato — impacto ~10-15% sobre horas de documentacion, handover y capacitacion.
- Cobertura de codigo obligatoria (Coverlet Collector) en BE y FE para toda clase creada.
- Requerimientos funcionales estan completos y aprobados por Corfo (art. 33.C).
- 6 meses de ejecucion con hitos por modulo. Reuniones ejecutivas mensuales, tacticas quincenales y operativas diarias.


## Supuestos internos KLG (no compartidos)

- Contrato bajo Convenio Marco 2239-19-LR23 requiere aplicar descuento por tramo UTM antes de calcular reservas.
- Presupuesto CLP 365M (~UF 9230) es un techo — la oferta puede ir por debajo. Analizar sensibilidad de precio contra margen minimo 25%.
- Modelo comercial 'proyecto' con pagos por hito (10% + 30% + intermedios). Riesgo de flujo de caja hasta hito 2.


## Riesgos (visibles al partner)

- Integraciones con WS legado SOAP (ej: cuentas bancarias) y APIs Corfo propietarias — riesgo tipico de trial-and-error contra sistemas reales.
- Motor de Reglas Microsoft es tecnologia especifica que puede requerir curva de aprendizaje.
- Firma electronica simple y avanzada tiene sensibilidad legal (Ley 19.799) — validacion humana intensiva.
- 6 meses son ajustados para 8 modulos + integraciones + capacitacion. Cronograma de la Gran Compra anterior fue causal de descarte de 6 de 7 oferentes.
- Umbral de puntaje tecnico de corte fue 85 puntos en el proceso previo; propuesta tecnica debe ser muy detallada (SOAINT obtuvo solo 37).
- Sanciones por incumplimiento de hitos pueden alcanzar hasta 30% del monto total.


## Riesgos internos KLG (no compartidos)

- requerimiento de presencialidad no compatible con KLG (equipo remoto en Argentina) — referencia: pliego art. 33.A.a (Corfo puede solicitar reuniones/asistencia en dependencias en Moneda 921, piso 5, Santiago Centro) y art. 33.A.b (obligacion de llevar notebooks a las oficinas de Corfo para ser validados y subidos al dominio antes de la llegada del equipo).
- SOAINT (unico admisible del proceso anterior) obtuvo solo 37 puntos vs. umbral 85 — barrera tecnica de evaluacion alta.
- Como partner podriamos ser subcontratistas de un proveedor del Convenio Marco: revisar mecanica y margen efectivo.
- Alto ratio de rechazo en el proceso anterior (6 de 7 propuestas inadmisibles por incumplir cronograma) — presentacion tecnica debe ser milimetrica.
- Framework Corfo y APIs propietarias sin documentacion publica: riesgo de descubrimiento durante ejecucion no estimado con precision.


## Transferencia de codigo fuente / IP

> El contrato exige transferencia de código fuente y propiedad intelectual al cliente al finalizar.
>
> **Impacto en estimacion:** mayor esfuerzo de documentacion tecnica, handover formal y capacitacion (~+10-15% en modulos de documentacion y capacitacion).
