# Estimacion interna KLG — aduanas-chile

**Fecha:** 2026-07-24
**Modelo comercial detectado:** proyecto
**Moneda original de la licitacion:** UF
**Tipo de cambio usado:** 2026-07-24

## Resumen ejecutivo

El Servicio Nacional de Aduanas (Chile) licita, bajo el Convenio Marco 2239-19-LR23 (Chilecompra), el desarrollo de un nuevo Sistema de Control de Sellos de seguridad aduaneros (gestion de compra, stock, distribucion, precintado y trazabilidad), reemplazando el sistema actual y con integracion a sistemas legados (Java 1.6-11, Oracle 11g, JBoss EAP). El proyecto exige metodologia agil formal, MVP desplegado productivamente en AWS provisto por Aduana, equipo minimo dedicado (PM 25%, Arquitecto 25%, 2 Analistas Programadores 100%, QA 50%) y transferencia total de codigo fuente y documentacion. Presupuesto maximo 4.752 UF (impuestos incluidos), vigencia de 15 meses (10 desarrollo + 5 garantia tecnica), pago contra 3 etapas fijas (20%/40%/40%).

## Totales estimados por KLG

| Concepto | Bajo | Alto | Compromiso al partner |
|---|---|---|---|
| Horas hombre | 3112 | 4104 | 3390 |
| Horas con IA | 2472 | 3246 | — |
| USD KLG al partner | $62240.00 | $82080.00 | — |
| Costo interno estimado | $40456.00 | $53352.00 | — |
| Monto en UF | 1441.90 | 1901.52 | — |


## Vigencia

- Meses de desarrollo: **10**
- Meses de garantia tecnica: **5**


## Ahorro por IA (tareas agilizables)

- **Gestion del Proyecto y Coordinacion / Plan de gestion, cronograma y propuesta metodologica agil (Etapa 1)**: 25.0% agilizable — Templates de plan de proyecto y cronograma son agilizables con IA
- **Gestion del Proyecto y Coordinacion / Backlog general del proyecto y roadmap de sprints**: 30.0% agilizable — Generacion asistida de historias de usuario y estimacion inicial
- **Gestion del Proyecto y Coordinacion / Coordinacion institucional: actas, minutas, validaciones con contraparte**: 10.0% agilizable — Trabajo humano de coordinacion, poco agilizable
- **Gestion del Proyecto y Coordinacion / Retrospectivas y mejora continua metodologica (3 etapas)**: 20.0% agilizable — Sintesis de informes agilizable, la facilitacion no
- **Gestion del Proyecto y Coordinacion / Seguimiento de avance, reportes de gestion y riesgos**: 10.0% agilizable — Reportes recurrentes con datos reales de avance
- **Gestion del Proyecto y Coordinacion / Capacitacion e induccion a usuarios clave**: 15.0% agilizable — Material de induccion generable con IA, dictado humano
- **Gestion del Proyecto y Coordinacion / Buffer de coordinacion transversal PM (10 meses)**: 10.0% agilizable — Overhead de gestion continua
- **Arquitectura de Solucion y Diseno Tecnico / Arquitectura AWS: diagrama de componentes e integraciones**: 15.0% agilizable — Decisiones arquitecturales requieren criterio senior
- **Arquitectura de Solucion y Diseno Tecnico / Modelo de datos logico y fisico**: 20.0% agilizable — Boilerplate de modelado asistido, validacion humana
- **Arquitectura de Solucion y Diseno Tecnico / Matriz de integracion con sistemas legados/externos de Aduanas**: 10.0% agilizable — Analisis de sistemas legados sin documentacion clara
- **Arquitectura de Solucion y Diseno Tecnico / Politicas de seguridad, respaldo y monitoreo**: 20.0% agilizable — Redaccion de politicas basada en estandares conocidos
- **Arquitectura de Solucion y Diseno Tecnico / Estimacion de costos AWS y validacion de arquitectura**: 25.0% agilizable — Calculadoras de costo AWS agilizables
- **Arquitectura de Solucion y Diseno Tecnico / Acompanamiento tecnico continuo a desarrollo (10 meses)**: 5.0% agilizable — Revision de decisiones tecnicas, poco agilizable
- **Arquitectura de Solucion y Diseno Tecnico / PoC / validacion de integraciones criticas con AWS**: 15.0% agilizable — Scaffolding de PoC agilizable, validacion manual
- **Administracion de Sellos / Modelo de datos y CRUD de sellos (alta, stock, compra)**: 45.0% agilizable — CRUD estandar sobre patrones conocidos
- **Administracion de Sellos / Gestion de ciclo de vida y distribucion de sellos a puntos de control**: 20.0% agilizable — Logica de negocio especifica del dominio aduanero
- **Administracion de Sellos / Control de stock y trazabilidad de inventario**: 20.0% agilizable — Reglas de negocio de inventario con validaciones
- **Administracion de Sellos / Frontend: pantallas de administracion de sellos**: 40.0% agilizable — Formularios y listados generables con IA sobre design system
- **Administracion de Sellos / Reportes y exportes de stock/movimientos**: 35.0% agilizable — Export CSV/XLSX es patron conocido
- **Administracion de Sellos / Validaciones de negocio y reglas de asignacion/estados**: 15.0% agilizable — Reglas de negocio especificas requieren validacion con Aduana
- **Administracion de Sellos / Import/export masivo (bulk, CSV) de sellos**: 40.0% agilizable — Bulk operations es patron estandar
- **Administracion de Sellos / Unit tests del modulo**: 50.0% agilizable — Tests unitarios repetitivos altamente agilizables
- **Consultar y Precintar / Diseno y modelo de flujo de precintado**: 15.0% agilizable — Flujo transaccional critico del negocio
- **Consultar y Precintar / Backend: registro de precintado y consulta en terreno**: 15.0% agilizable — Logica transaccional critica requiere revision senior
- **Consultar y Precintar / Frontend: pantalla de consulta y precintado para operadores**: 35.0% agilizable — UI operativa sobre patrones conocidos
- **Consultar y Precintar / Validacion de identidad unica del sello y control de estado**: 15.0% agilizable — Regla de seguridad critica del sistema
- **Consultar y Precintar / Soporte de escaneo/lectura de identificador de sello**: 10.0% agilizable — Integracion con hardware/lectores, poco documentada
- **Consultar y Precintar / Historial de precintado y consultas**: 35.0% agilizable — Listados historicos con filtros, patron conocido
- **Consultar y Precintar / Unit e integration tests del modulo**: 45.0% agilizable — Tests de integracion parcialmente agilizables
- **Auditoria de Acciones / Diseno de modelo de auditoria (eventos, trazabilidad)**: 20.0% agilizable — Diseno de modelo requiere criterio, boilerplate agilizable
- **Auditoria de Acciones / Implementacion de logging/audit trail transversal**: 25.0% agilizable — Patron de audit trail conocido, agilizable en parte
- **Auditoria de Acciones / Consulta y visualizacion de auditoria (frontend)**: 35.0% agilizable — Tabla con filtros, patron conocido
- **Auditoria de Acciones / Reportes de auditoria exportables**: 40.0% agilizable — Export estandar
- **Auditoria de Acciones / Tests de auditoria**: 10.0% agilizable — Validacion humana de trazabilidad
- **Notificaciones y Alertas por Correo / Diseno de reglas de alertas (stock bajo, vencimientos, anomalias)**: 30.0% agilizable — Reglas de negocio simples, parcialmente agilizables
- **Notificaciones y Alertas por Correo / Integracion de envio de correo transaccional institucional**: 40.0% agilizable — Integracion SMTP/SES es patron conocido
- **Notificaciones y Alertas por Correo / Configuracion de plantillas y destinatarios**: 45.0% agilizable — Plantillas de email generables con IA
- **Notificaciones y Alertas por Correo / Tests de notificaciones**: 10.0% agilizable — Validacion de entrega y contenido
- **Integracion con Sistemas Legados de Aduanas / Analisis de interfaces legadas (Java 1.6-11, Oracle 11g, JBoss EAP 6.4/7, PL/SQL)**: 10.0% agilizable — Documentacion probablemente pobre, requiere ingenieria inversa
- **Integracion con Sistemas Legados de Aduanas / Desarrollo de conectores hacia sistemas de negocio aduanero**: 10.0% agilizable — Integracion custom con sistema legado sin documentacion clara
- **Integracion con Sistemas Legados de Aduanas / Desarrollo de conectores hacia sistemas administrativos**: 10.0% agilizable — Integracion custom similar a la anterior
- **Integracion con Sistemas Legados de Aduanas / Pruebas de integracion end-to-end con sistemas legados**: 10.0% agilizable — Requiere ambiente y datos reales de sistemas legados
- **Integracion con Sistemas Legados de Aduanas / Manejo de errores, reintentos y resiliencia en integraciones**: 15.0% agilizable — Patron de resiliencia parcialmente estandarizable
- **Integracion con Sistemas Legados de Aduanas / Documentacion de matriz de integracion operativa**: 40.0% agilizable — Documentacion tecnica agilizable con IA
- **Gestion de Usuarios y Seguridad / Autenticacion y gestion de usuarios (login, roles)**: 30.0% agilizable — Patron de auth conocido
- **Gestion de Usuarios y Seguridad / RBAC: roles y permisos por perfil (aduanero, admin, punto de control)**: 25.0% agilizable — RBAC es patron conocido, modelado de roles requiere negocio
- **Gestion de Usuarios y Seguridad / Frontend gestion de usuarios**: 35.0% agilizable — CRUD de usuarios estandar
- **Gestion de Usuarios y Seguridad / Integracion con mecanismo de autenticacion institucional (SSO/AD si aplica)**: 15.0% agilizable — Integracion con IdP institucional puede tener documentacion limitada
- **Gestion de Usuarios y Seguridad / Tests de seguridad de autenticacion/autorizacion**: 10.0% agilizable — Validacion humana de seguridad
- **QA, Testing y Aseguramiento de Calidad / Plan de pruebas y diseno de casos**: 20.0% agilizable — Casos de prueba base generables con IA
- **QA, Testing y Aseguramiento de Calidad / Pruebas funcionales de regresion - etapa 1 (sprints iniciales)**: 10.0% agilizable — Ejecucion manual predominante
- **QA, Testing y Aseguramiento de Calidad / Pruebas funcionales de regresion - etapa 2 (sprints intermedios)**: 10.0% agilizable — Ejecucion manual predominante
- **QA, Testing y Aseguramiento de Calidad / Pruebas funcionales de regresion - etapa 3 (cierre/MVP)**: 10.0% agilizable — Ejecucion manual predominante
- **QA, Testing y Aseguramiento de Calidad / Pruebas de seguridad (hardening basico)**: 10.0% agilizable — Exige validacion humana especializada
- **QA, Testing y Aseguramiento de Calidad / Pruebas de rendimiento y carga**: 15.0% agilizable — Scripts de carga agilizables, analisis manual
- **QA, Testing y Aseguramiento de Calidad / Pruebas de usabilidad con usuarios clave**: 10.0% agilizable — Requiere sesiones con usuarios reales
- **QA, Testing y Aseguramiento de Calidad / Setup de fixtures, datos de prueba y ambientes de test**: 30.0% agilizable — Seed data generable con IA
- **QA, Testing y Aseguramiento de Calidad / Gestion y seguimiento de defectos (bugs)**: 15.0% agilizable — Triage y seguimiento con apoyo de IA para reportes
- **QA, Testing y Aseguramiento de Calidad / Automatizacion de pruebas E2E de flujos criticos**: 25.0% agilizable — Scaffolding de tests E2E agilizable con IA
- **Documentacion Tecnica, Transferencia de Codigo y Handover / Manual tecnico detallado y manual de administracion**: 45.0% agilizable — Documentacion tecnica agilizable con IA; incrementado por exigencia de transferencia de codigo fuente
- **Documentacion Tecnica, Transferencia de Codigo y Handover / Documentacion de APIs y flujos funcionales**: 45.0% agilizable — Generacion de docs de API a partir de codigo, agilizable con IA
- **Documentacion Tecnica, Transferencia de Codigo y Handover / Preparacion y versionado de repositorio institucional (GitLab) con codigo fuente completo**: 30.0% agilizable — Scripts de empaquetado y versionado agilizables
- **Documentacion Tecnica, Transferencia de Codigo y Handover / Sesiones formales de handover y capacitacion tecnica al equipo cliente**: 5.0% agilizable — Handover formal exigido por transferencia de codigo e IP, requiere presencia humana
- **Garantia Tecnica Post-Produccion / Soporte correctivo y resolucion de incidencias durante garantia (5 meses)**: 10.0% agilizable — Bugfixing reactivo, agilizable parcialmente en diagnostico
- **Garantia Tecnica Post-Produccion / Monitoreo, ajustes menores y seguimiento post go-live**: 15.0% agilizable — Monitoreo con alertas automatizadas
- **Garantia Tecnica Post-Produccion / Cierre de garantia: acta y validacion final institucional**: 10.0% agilizable — Acto formal de cierre


Reduccion total estimada: **640h** (bajo) / **858h** (alto).

## Sugerencias de precio al partner

Rangos en USD sobre el precio base KLG:

| Margen | USD bajo | USD alto |
|---|---|---|
| +15% | $71576.00 | $94392.00 |
| +20% | $74688.00 | $98496.00 |
| +25% | $77800.00 | $102600.00 |


## Descomposicion residual del precio del pliego

Modelo: el partner NO reserva un % fijo. Su margen es residual = precio del pliego − impuestos − costo de KLG al rate acordado. Si el residual queda muy alto, la competencia probablemente baje el precio y KLG pierde la licitacion. Si queda muy bajo, el partner no acepta.

**Estimacion de desarrollo KLG:** 3112 h – 4104 h equivalente a **1441.90 – 1901.52 UF** al rate KLG × TC vigente. Compromiso propuesto: **3390 h ≡ 1570.70 UF**.

| Concepto | Valor (UF) | % del total |
|---|---:|---:|
| Precio total del pliego | 4752.00 | 100% |
| — Impuestos estimados (20%) | 950.40 | 20% |
| = Neto disponible (KLG + partner) | 3801.60 | 80% |
| — KLG (rango horas × rate) | 1441.90 – 1901.52 | 30.3% – 40.0% |
| = **Partner residual** | **1900.08 – 2359.70** | **40.0% – 49.7%** |

**Semaforo del partner residual:** `AMARILLO_ALTO`

Partner residual comodo (40.0% – 49.7%). Encima del ideal (15%–30%). Evaluar bajar precio o negociar con partner.

_TC USD → UF: 0.0232._



## Viabilidad

- **Numerica (rate vs costo):** viable
- **Cualitativa (subagent):** ajustado
  - Razones: El presupuesto de 4.752 UF (impuestos incluidos) para 15 meses de servicio (10 desarrollo + 5 garantia) es razonable frente al esfuerzo funcional estimado (~3.100-4.100 h), pero el pliego impone una dedicacion minima de equipo (3.0 FTE combinados durante 10 meses, ~4.800 h) que excede las horas de tareas puramente funcionales, y el precio final se reduce por el descuento de tramo UTM del Convenio Marco antes de llegar al proveedor. La integracion con sistemas legados sin documentacion clara agrega riesgo adicional de sobrecosto.
  - Sugerencias: Validar con el partner el tramo UTM aplicable y el descuento exacto antes de comprometer precio; negociar que la dedicacion minima de equipo se interprete como maximo razonable y no como headcount fijo indiferente al avance; solicitar a Aduana acceso temprano a documentacion de los sistemas legados para reducir el riesgo de integracion.
  

## Supuestos (visibles al partner)

- Los servicios se prestan en modalidad 100% remota; reuniones presenciales solo por mutuo acuerdo y en Valparaiso.
- El pliego exige equipo minimo obligatorio: 1 Jefe de Proyecto (25% dedicacion), 1 Arquitecto (25%), 2 Analistas Programadores (100% c/u) y 1 Analista QA (50%), todos con titulo en Informatica y experiencia en proyectos AWS.
- Toda la infraestructura de desarrollo, pruebas y produccion debe alojarse en AWS de Aduanas; no se permite infraestructura propia ni de terceros salvo autorizacion explicita.
- El pliego exige transferencia total de codigo fuente, modelos de datos, documentacion tecnica, scripts de despliegue y APIs a favor del Servicio Nacional de Aduanas, versionados en repositorio institucional (GitLab), como condicion de aceptacion de entregables.
- Las certificaciones AWS y Scrum Master del equipo de trabajo son parte del criterio de evaluacion tecnica (40% del puntaje) y conviene maximizarlas en la oferta.
- Metodologia agil formal obligatoria (Scrum/Kanban) con definicion de MVP y pago contra 3 etapas fijas (20% / 40% / 40%).


## Supuestos internos KLG (no compartidos)

- KLG participaria como proveedor tecnico/subcontratista de un partner que actua como oferente o representante habilitado en el Convenio Marco 2239-19-LR23.
- Se asume que el partner gestiona la relacion comercial con Chilecompra/Aduana y absorbe el descuento por tramo UTM antes de distribuir el trabajo a KLG.
- Distribucion estimada de horas_bajo por rol: PM ~360h, Arquitecto ~352h, Desarrollo funcional ~1664h (modulos Sellos, Precintado, Auditoria, Alertas, Integracion legados, Usuarios), QA ~512h, Documentacion/Handover ~120h, Garantia ~136h.


## Riesgos (visibles al partner)

- Integracion con sistemas legados de Aduanas (Java 1.6-11, Oracle 11g, JBoss EAP 6.4/7, PL/SQL) con documentacion probablemente limitada, riesgo de sobreesfuerzo en la etapa de integracion.
- Plazo de 10 meses para desplegar un MVP completo en produccion con validacion institucional, considerado ajustado dado el alcance (6 modulos minimos + integraciones legadas).
- La evaluacion economica se realiza sobre el 'valor final' luego de aplicar el descuento por tramo UTM del Convenio Marco 2239-19-LR23; el precio ofertado no es el que efectivamente se recibe.


## Riesgos internos KLG (no compartidos)

- La dedicacion minima de equipo exigida por bases (0.25+0.25+1+1+0.5 = 3.0 FTE combinados durante 10 meses, equivalente a unas 4.800 h de dedicacion contractual) supera el total de horas_bajo estimadas a nivel de tareas (~3.100 h), lo que podria forzar sobre-dotacion de personal sin trabajo proporcional si se factura por dedicacion fija en vez de por entregable, afectando el margen.
- Riesgo cambiario: el pago del contrato es en UF/CLP mientras el costo interno de KLG se calcula en USD; una devaluacion del CLP o variacion de la UF puede erosionar el margen en dolares.
- No hay claridad sobre continuidad o renovacion del contrato tras el cierre de la garantia tecnica (5 meses); riesgo de baja recurrencia una vez entregado el codigo fuente completo al cliente.


## Transferencia de codigo fuente / IP

> El contrato exige transferencia de código fuente y propiedad intelectual al cliente al finalizar.
>
> **Impacto en estimacion:** mayor esfuerzo de documentacion tecnica, handover formal y capacitacion (~+10-15% en modulos de documentacion y capacitacion).
