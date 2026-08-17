# Estimacion interna KLG — senrsj-chile

**Fecha:** 2026-08-13
**Modelo comercial detectado:** proyecto
**Moneda original de la licitacion:** CLP
**Tipo de cambio usado:** 2026-08-11 (⚠ 2 dias de antiguedad)

> ⚠ **SANITY CHECK PRESUPUESTO FALLADO**
>
> Suma comprometida (49768429.39 CLP, 301.8%) supera el techo del pliego (16490000.00). La formula no cierra — KLG + impuestos + partner (a ratio configurado) excede lo disponible.

## Resumen ejecutivo

Implementacion de un Sistema de Monitoreo de Indicadores de Control de Gestion (CMI) para el Servicio Nacional de Reinsercion Social Juvenil de Chile, sobre Microsoft 365 / Power Platform / SharePoint. Incluye levantamiento, configuracion, carga inicial de 150 indicadores institucionales (PMG, CDC, ADP), gestion de compromisos y planes, medios de verificacion, reportes/dashboards, capacitacion (15-30 personas) y 6 meses de soporte y garantia. Contratacion via Convenio Marco 2239-19-LR23 (tramo 1), pagos por hitos 20/20/20/40 y sin subcontratacion permitida.

## Totales estimados por KLG

| Concepto | Bajo | Alto | Compromiso al partner |
|---|---|---|---|
| Horas hombre | 1390 | 2160 | 1390 |
| Horas con IA | 1001 | 1556 | — |
| USD KLG al partner | $27800.00 | $43200.00 | — |
| Costo interno estimado | $18070.00 | $28080.00 | — |
| Monto en CLP (a TC oficial 916) | 25473140.00 | 39584160.00 | — |



## Vigencia

- Meses de desarrollo: **4**
- Meses de garantia tecnica: **6**


## Ahorro por IA (tareas agilizables)

- **Levantamiento de requerimientos y planificacion (Entregable 1) / Reunion de inicio, kickoff, definicion de contrapartes y metodologia**: 10.0% agilizable — Coordinacion humana; solo actas y minutas se aceleran con IA.
- **Levantamiento de requerimientos y planificacion (Entregable 1) / Diagnostico de la situacion actual (herramientas dispersas, procesos manuales)**: 25.0% agilizable — Sintesis de entrevistas y redaccion de informe se apoyan en IA.
- **Levantamiento de requerimientos y planificacion (Entregable 1) / Levantamiento y validacion de requerimientos funcionales y tecnicos (PMG, CDC, ADP)**: 20.0% agilizable — Entrevistas con Direccion Planificacion; IA acelera consolidacion y redaccion de historias.
- **Levantamiento de requerimientos y planificacion (Entregable 1) / Definicion de matriz inicial de 150 indicadores, instrumentos, compromisos y estructura de carga**: 30.0% agilizable — Templates de matriz y validacion de formatos; IA acelera transformacion CSV/Excel.
- **Levantamiento de requerimientos y planificacion (Entregable 1) / Identificacion de usuarios, perfiles y roles institucionales**: 20.0% agilizable — Matriz de roles; IA acelera documentacion.
- **Levantamiento de requerimientos y planificacion (Entregable 1) / Carta Gantt del proyecto, plan de implementacion y acta de validacion**: 30.0% agilizable — IA acelera generacion de cronograma y estructura de plan.
- **Arquitectura base y setup de plataforma (Power Platform / M365) / Setup entorno Power Platform / Dataverse / SharePoint (dev, qa, prod)**: 25.0% agilizable — Scripts de aprovisionamiento; IA acelera IaC y configuracion.
- **Arquitectura base y setup de plataforma (Power Platform / M365) / Diseño de modelo de datos (indicadores, instrumentos, compromisos, MV, historicos)**: 20.0% agilizable — Modelado conceptual y ERD, IA apoya en generacion de esquemas Dataverse.
- **Arquitectura base y setup de plataforma (Power Platform / M365) / Pipeline CI/CD para soluciones Power Platform (ALM)**: 40.0% agilizable — GitHub Actions / Azure DevOps para PP; boilerplate agilizable.
- **Gestion de usuarios, perfiles y control de accesos / Configuracion de perfiles admin/gestor/validador/visualizador (RBAC)**: 25.0% agilizable — Matrices de permisos y roles Dataverse; parcialmente agilizable.
- **Gestion de usuarios, perfiles y control de accesos / Segmentacion por unidad organizacional, region, centro (CAD), instrumento y nivel**: 15.0% agilizable — Reglas de acceso complejas; validacion humana requerida.
- **Gestion de usuarios, perfiles y control de accesos / Integracion con directorio institucional (Azure AD / Entra ID)**: 20.0% agilizable — SSO estandar; IA apoya en documentacion y troubleshooting.
- **Gestion de indicadores institucionales (PMG, CDC, ADP) / CRUD de instrumentos de gestion (PMG, CDC, ADP y otros)**: 40.0% agilizable — CRUD estandar sobre Dataverse/Power Apps; boilerplate agilizable.
- **Gestion de indicadores institucionales (PMG, CDC, ADP) / Definicion de indicadores: metas anuales/parciales, ponderaciones, formulas de calculo, periodicidades**: 20.0% agilizable — Motor de formulas parametrizable requiere logica de negocio; IA apoya en tests.
- **Gestion de indicadores institucionales (PMG, CDC, ADP) / Seguimiento periodico: corte, cierre, estados de avance, responsables**: 20.0% agilizable — Logica de negocio institucional; validacion humana.
- **Gestion de indicadores institucionales (PMG, CDC, ADP) / Semaforizacion automatica de resultados con parametros configurables**: 30.0% agilizable — Reglas configurables; IA apoya en generacion de casos.
- **Gestion de indicadores institucionales (PMG, CDC, ADP) / Carga de informacion historica de años anteriores (import + validacion)**: 40.0% agilizable — Transformaciones ETL; IA acelera scripts de mapeo y validacion.
- **Seguimiento de compromisos y planes de accion (central, regional, CAD) / CRUD de planes institucionales, compromisos, medidas, acciones e hitos**: 35.0% agilizable — CRUD con relaciones; parcialmente agilizable.
- **Seguimiento de compromisos y planes de accion (central, regional, CAD) / Segmentacion multinivel (central, regional, Centros de Administracion Directa)**: 20.0% agilizable — Reglas de visualizacion consolidada/desagregada.
- **Seguimiento de compromisos y planes de accion (central, regional, CAD) / Estados de avance, niveles de cumplimiento, observaciones y plan de mejora**: 25.0% agilizable — Workflow de estados; boilerplate parcialmente agilizable.
- **Medios de verificacion (gestion documental) / Almacenamiento documental en SharePoint con metadatos e integridad**: 35.0% agilizable — Bibliotecas SP con vistas y metadatos; boilerplate agilizable.
- **Medios de verificacion (gestion documental) / Consulta, carga y administracion por perfil autorizado**: 40.0% agilizable — APIs Graph / SharePoint estandar.
- **Trazabilidad, alertas, notificaciones y flujos de validacion / Bitacora / audit trail (usuario, fecha, estado, historial de cambios)**: 40.0% agilizable — Patron conocido; boilerplate agilizable.
- **Trazabilidad, alertas, notificaciones y flujos de validacion / Alertas y notificaciones configurables (email + in-app)**: 35.0% agilizable — Power Automate + reglas; parcialmente agilizable.
- **Trazabilidad, alertas, notificaciones y flujos de validacion / Flujos simples de revision y validacion (workflow con estados y comentarios)**: 25.0% agilizable — Workflow con reglas institucionales.
- **Reportabilidad y tableros de control / Dashboards ejecutivos en Power BI (indicadores clave, semaforizacion, cumplimiento)**: 25.0% agilizable — DAX y modelado; IA apoya en formulas y layouts.
- **Reportabilidad y tableros de control / Reportes operativos por indicador, unidad, periodo**: 35.0% agilizable — Reportes parametrizados; boilerplate agilizable.
- **Reportabilidad y tableros de control / Filtros combinados, comparacion historica, drill-down**: 30.0% agilizable — Slicers y bookmarks Power BI.
- **Reportabilidad y tableros de control / Exportacion a Excel y PDF**: 45.0% agilizable — Exports estandar; alta agilizacion con IA.
- **Configuracion y carga inicial de 150 indicadores (Entregable 2) / Carga inicial de 150 indicadores + instrumentos + compromisos conforme a matriz validada**: 45.0% agilizable — Scripts de import y transformacion; alta agilizacion.
- **Configuracion y carga inicial de 150 indicadores (Entregable 2) / Pruebas funcionales de carga, evidencia y nomina de registros**: 20.0% agilizable — Validacion manual + tests automatizados.
- **QA y pruebas integrales / Plan de pruebas y ejecucion de pruebas funcionales integrales**: 25.0% agilizable — IA apoya en generacion de casos y datos de prueba.
- **Puesta en marcha, documentacion y acompañamiento (Entregable 3) / Deploy a produccion + configuracion + rollout**: 25.0% agilizable — Deploy con ALM Power Platform.
- **Puesta en marcha, documentacion y acompañamiento (Entregable 3) / Acompañamiento durante periodo inicial de operacion**: 10.0% agilizable — Soporte hands-on al cliente.
- **Puesta en marcha, documentacion y acompañamiento (Entregable 3) / Manual de Usuario**: 55.0% agilizable — Alta agilizacion con IA para redaccion y capturas.
- **Puesta en marcha, documentacion y acompañamiento (Entregable 3) / Manual de Administracion de la plataforma**: 55.0% agilizable — IA acelera redaccion tecnica.
- **Puesta en marcha, documentacion y acompañamiento (Entregable 3) / Documentacion tecnica de la solucion (arquitectura, modelo de datos, config)**: 50.0% agilizable — Documentacion tecnica con soporte de IA.
- **Capacitacion a usuarios (15-30 personas) / Preparacion de material de capacitacion (videos, guias, ejercicios)**: 50.0% agilizable — IA acelera generacion de material didactico.
- **Cierre del proyecto e Informe Final (Entregable 4) / Informe Final de Implementacion (resumen, cumplimiento, incidencias, recomendaciones)**: 50.0% agilizable — IA acelera redaccion; validacion humana.
- **Cierre del proyecto e Informe Final (Entregable 4) / Version definitiva de documentacion + respaldo de configuraciones + acta recepcion conforme**: 35.0% agilizable — Consolidacion y empaque final.
- **Soporte tecnico y garantia 6 meses / Soporte reactivo L2/L3 (bolsa mensual estimada ~15-20 h/mes x 6 meses)**: 25.0% agilizable — IA apoya diagnostico y respuestas de tickets.
- **Soporte tecnico y garantia 6 meses / Ajustes menores de configuracion y parametrizacion durante garantia**: 30.0% agilizable — Cambios de configuracion Power Platform.
- **Soporte tecnico y garantia 6 meses / Gestion de canal de soporte (email/portal tickets) + reportes SLA**: 40.0% agilizable — IA acelera generacion de reportes de SLA.
- **PM, coordinacion y ceremonias / Direccion de proyecto (~15 semanas de desarrollo)**: 20.0% agilizable — IA acelera actas, reportes de avance, seguimiento.
- **PM, coordinacion y ceremonias / Reuniones de seguimiento con contraparte, demos y refinamientos**: 15.0% agilizable — Coordinacion humana.


Reduccion total estimada: **389h** (bajo) / **604h** (alto).

## Sugerencias de precio al partner

Rangos en USD sobre el precio base KLG:

| Margen | USD bajo | USD alto |
|---|---|---|
| +15% | $31970.00 | $49680.00 |
| +20% | $33360.00 | $51840.00 |
| +25% | $34750.00 | $54000.00 |


## Analisis competitivo del precio del pliego

**Modelo:** aplicamos la formula del partner (ratio fijo sobre lo que le paga a KLG). Del techo del pliego se descuentan KLG (horas promedio × rate × TC), impuestos e importe del partner. Lo que sobra es el **margen competitivo** — cuanto podemos bajar el precio de la oferta y seguir cerrando los numeros con la formula pactada.

**Horas KLG (promedio):** 1775 h ≡ **32528650.00 CLP** al rate KLG × TC vigente.

| Concepto | Valor (CLP) | % del total |
|---|---:|---:|
| Total de la licitacion | 16490000.00 | 100.0% |
| — KLG (horas promedio × rate) | 32528650.00 | 197.3% |
| — Impuestos (20% del total) | 3298000.00 | 20.0% |
| — Partner (42.9% de KLG) | 13941779.39 | 84.5% |
| = **Suma comprometida** | **49768429.39** | **301.8%** |
| = **Margen competitivo** | **-33278429.39** | **-201.8%** |

Sin margen competitivo: la suma KLG + impuestos + partner (301.8%) supera el 100% del techo del pliego. Descartar u obtener descuento del partner.

_TC USD → CLP: 916.3000._



## Viabilidad

- **Numerica (rate vs costo):** viable
- **Cualitativa (subagent):** no-viable
  - Razones: El alcance tecnico es amplio y real (CMI institucional completo con PMG/CDC/ADP, 150 indicadores, gestion documental, workflows, dashboards, capacitacion y 6 meses de garantia) y demanda entre ~1370 h (bajo) y ~2100 h (alto). El monto disponible de $16.490.000 CLP (~USD 18.000 al FX vigente, con IVA incluido) implica un rate implicito por debajo del costo interno KLG y sin margen para el partner ni para el descuento de tramo 1 del Convenio Marco. Adicionalmente el pliego prohibe subcontratacion, lo que fuerza al partner a asumir formalmente la ejecucion integral y agrega riesgo legal.
  - Sugerencias: Opciones: (a) declinar formalmente participacion; (b) negociar con el partner que absorba total o parcialmente la brecha si tiene interes estrategico en este Servicio; (c) proponer un alcance reducido MVP (por ejemplo solo PMG + dashboards + 50 indicadores + 3 meses garantia) alineado al presupuesto real, sacrificando CDC/ADP y algunos modulos secundarios; (d) verificar si algun oferente puede quedar dentro del monto ofertando cerca del techo del CM con descuentos de tramo 1 significativos.
  

## Supuestos (visibles al partner)

- La solucion se implementa sobre Microsoft 365 / Power Platform / SharePoint / Power BI (conforme preferencia del pliego), reutilizando licencias corporativas del Servicio.
- El Servicio provee acceso a Azure AD/Entra ID para SSO y a las bibliotecas SharePoint necesarias.
- El Servicio entrega la matriz de 150 indicadores con estructura, formulas y responsables validada al inicio del Entregable 2.
- La carga historica de años anteriores se realiza a partir de archivos estructurados (Excel/CSV) provistos por el Servicio.
- Capacitacion de 15-30 personas en modalidad remota (Teams), en 2 grupos: administradores y usuarios finales.
- Soporte y garantia 6 meses en horario habil L-V 9:00-18:00 via email + portal de tickets, con SLA acordado al inicio del proyecto.
- El equipo trabaja de forma remota; sin viajes a Santiago salvo excepciones puntuales.
- La contraparte tecnica del Servicio esta disponible para revisiones y validaciones dentro de los plazos definidos en el pliego.


## Supuestos internos KLG (no compartidos)

- KLG participa como subcontratista tecnico oculto a traves de un partner chileno que figura como oferente adjudicado (el pliego prohibe subcontratacion, por lo que el partner debe asumir formalmente la ejecucion integral).
- La suma de horas_bajo (~1370 h) representa el compromiso conservador al partner; horas_alto (~2100 h) es el techo defensivo si el alcance real de los 150 indicadores es mas heterogeneo.
- El monto disponible de $16.490.000 CLP (con IVA, aprox USD 18.000) esta muy por debajo del costo interno KLG a 13 USD/h para el rango bajo estimado — no es viable economicamente al rate KLG estandar salvo que el partner absorba diferencia o KLG opere a costo.
- El techo de 25.000 UTM del Convenio Marco es solo referencia normativa: el monto real efectivo es $16.490.000 CLP.
- Soporte y garantia (6 meses, ~146 h bajo) esta dimensionado como bolsa reactiva conservadora; hay riesgo de sobreconsumo si el modelo de datos de indicadores queda con deuda tecnica.


## Riesgos (visibles al partner)

- Volumetria de 150 indicadores con formulas heterogeneas (PMG, CDC, ADP): mayor complejidad de la esperada puede impactar el modulo de gestion de indicadores.
- Plazos ajustados: 40 dias habiles para el Entregable 2 requieren disponibilidad continua de la contraparte para validaciones.
- Integracion con directorio institucional depende de que el Servicio provea permisos administrativos oportunos en Entra ID.
- Correcciones/aclaraciones a los entregables deben responderse en 3 dias habiles; retrasos generan aplicacion de multas.
- Dependencia de licencias Microsoft 365 / Power Platform del Servicio: si faltan licencias premium (Dataverse, Power BI Pro), afecta funcionalidades.


## Riesgos internos KLG (no compartidos)

- Prohibicion de subcontratacion: el partner debe figurar como ejecutor integral. Riesgo legal/reputacional si el Servicio detecta la subcontratacion oculta hacia KLG.
- Monto insuficiente para cubrir el alcance real: el rango bajo estimado excede el presupuesto disponible incluso al rate KLG. Alto riesgo de sobrecosto o de recortar alcance mid-project.
- Convenio Marco tramo 1 aplica descuento adicional sobre el valor base ofertado — reduce aun mas el margen.
- Cliente publico chileno con procesos de recepcion conforme rigurosos: alto riesgo de retrabajo en documentacion (manuales, informe final) que impacta el 40% del pago (Entregable 4).
- Pago del 40% concentrado al final (Entregable 4) genera exposicion de flujo de caja para el partner y para KLG.
- El pliego exige 2 experiencias acreditadas en CMI/monitoreo de indicadores desde 2021: si el partner no acredita, la oferta es inadmisible — riesgo comercial fuera de control de KLG.
- No hay mencion explicita de transferencia de codigo fuente / IP: si el Servicio la solicita durante ejecucion, aumenta la carga documental sin ajuste de precio.


