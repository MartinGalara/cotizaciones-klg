# Desglose por perfil — aduanas-chile (2026-07-24-sistema-sellos)

**Fecha del analisis:** 2026-07-24
**Presupuesto del pliego:** 4752 UF (impuestos incluidos)
**Margen competitivo actual:** 29.7% (saludable)
**Vigencia:** 10m desarrollo + 5m garantia (15m total)
**Horas KLG (promedio):** 3608 h

---

## Etapas del pliego

El pliego define **3 etapas fijas de pago (20% / 40% / 40%)** sobre 10 meses de desarrollo mas 5 meses de garantia. No hay cronograma explicito por mes en el PDF escaneado; los porcentajes de pago actuan como hitos de facturacion.

| # | Etapa | Meses aprox. | % pago | Descripcion |
|---|-------|--------------|--------|-------------|
| 1 | Kick-off, analisis y arquitectura | 1-2 | 20% | Plan de gestion, backlog inicial, arquitectura AWS, modelo de datos, matriz de integracion legados, PoC de integraciones criticas, plan de pruebas |
| 2 | Desarrollo iterativo y MVP | 3-8 | 40% | Construccion de los 6 modulos funcionales, integraciones con sistemas legados, frontend, tests unitarios/integracion, regresion continua |
| 3 | Cierre productivo, handover y garantia | 9-15 | 40% | MVP en produccion, QA cross-modulo (regresion final, seguridad, rendimiento, usabilidad, E2E), documentacion, transferencia de codigo (GitLab), capacitacion, 5 meses de garantia tecnica |

_Fuente: `agent-output.json` — campo `resumen_ejecutivo` ("pago contra 3 etapas fijas 20%/40%/40%") y `supuestos` ("Metodologia agil formal obligatoria con definicion de MVP y pago contra 3 etapas fijas"). El pliego original es un PDF escaneado sin cronograma detallado extraible._

---

## Perfiles participantes

| Perfil | Horas totales (promedio) | % del esfuerzo |
|--------|-------------------------:|---------------:|
| Backend Sr / Arquitecto | 1472 h | 40.8% |
| Backend Ssr | 672 h | 18.6% |
| QA | 668 h | 18.5% |
| PM | 460 h | 12.7% |
| Frontend Ssr | 256 h | 7.1% |
| DevOps | 80 h | 2.2% |
| **Total** | **3608 h** | **100.0%** |

_Nota: el perfil "Backend Sr" agrupa las tareas del Arquitecto (Modulo 2, 404 h) y las tareas de desarrollo senior sobre logica de negocio critica (precintado, validaciones, integracion legados, RBAC/SSO). En el equipo del pliego se corresponden con "1 Arquitecto 25%" + parte de "2 Analistas Programadores 100%"._

---

## Backend Sr / Arquitecto — 1472 h total (40.8%)

### Etapa 1 — Analisis y arquitectura (538 h)
- **Arquitectura de Solucion / Arquitectura AWS: diagrama de componentes e integraciones**: 64 h
- **Arquitectura de Solucion / Modelo de datos logico y fisico**: 56 h
- **Arquitectura de Solucion / Matriz de integracion con sistemas legados/externos**: 64 h
- **Arquitectura de Solucion / Politicas de seguridad, respaldo y monitoreo**: 56 h
- **Arquitectura de Solucion / Estimacion de costos AWS y validacion de arquitectura**: 40 h
- **Arquitectura de Solucion / PoC de integraciones criticas con AWS**: 48 h
- **Arquitectura de Solucion / Acompanamiento tecnico continuo (share Etapa 1)**: 38 h — distribuido 50/30/20 sobre 76 h
- **Consultar y Precintar / Diseno y modelo de flujo de precintado**: 56 h
- **Auditoria / Diseno de modelo de auditoria (eventos, trazabilidad)**: 48 h
- **Integracion Legados / Analisis de interfaces legadas (Java 1.6-11, Oracle 11g, JBoss EAP, PL/SQL)**: 68 h

### Etapa 2 — Desarrollo (855 h)
- **Arquitectura / Acompanamiento tecnico continuo (share Etapa 2)**: 23 h
- **Administracion de Sellos / Gestion de ciclo de vida y distribucion a puntos de control**: 72 h
- **Administracion de Sellos / Control de stock y trazabilidad de inventario**: 64 h
- **Administracion de Sellos / Validaciones de negocio y reglas de asignacion/estados**: 64 h
- **Consultar y Precintar / Backend: registro de precintado y consulta en terreno**: 76 h
- **Consultar y Precintar / Validacion de identidad unica del sello y control de estado**: 64 h
- **Consultar y Precintar / Soporte de escaneo/lectura de identificador de sello**: 72 h
- **Auditoria / Implementacion de logging/audit trail transversal**: 64 h
- **Integracion Legados / Desarrollo de conectores hacia sistemas de negocio aduanero**: 76 h
- **Integracion Legados / Desarrollo de conectores hacia sistemas administrativos**: 72 h
- **Integracion Legados / Manejo de errores, reintentos y resiliencia**: 56 h
- **Usuarios y Seguridad / Autenticacion y gestion de usuarios (login, roles)**: 48 h
- **Usuarios y Seguridad / RBAC: roles y permisos por perfil**: 56 h
- **Usuarios y Seguridad / Integracion con mecanismo de autenticacion institucional (SSO/AD)**: 48 h

### Etapa 3 — Cierre y garantia (79 h)
- **Arquitectura / Acompanamiento tecnico continuo (share Etapa 3)**: 15 h
- **Integracion Legados / Pruebas de integracion end-to-end con sistemas legados**: 64 h

---

## Backend Ssr — 672 h total (18.6%)

### Etapa 1 — Analisis y arquitectura (40 h)
- **Notificaciones y Alertas / Diseno de reglas de alertas (stock bajo, vencimientos, anomalias)**: 40 h

### Etapa 2 — Desarrollo (404 h)
- **Administracion de Sellos / Modelo de datos y CRUD de sellos**: 64 h
- **Administracion de Sellos / Reportes y exportes de stock/movimientos**: 56 h
- **Administracion de Sellos / Import/export masivo (bulk, CSV)**: 48 h
- **Administracion de Sellos / Unit tests del modulo**: 40 h
- **Consultar y Precintar / Historial de precintado y consultas**: 56 h
- **Consultar y Precintar / Unit e integration tests del modulo**: 48 h
- **Auditoria / Reportes de auditoria exportables**: 40 h
- **Notificaciones / Integracion de envio de correo transaccional institucional**: 32 h
- **Notificaciones / Configuracion de plantillas y destinatarios**: 20 h

### Etapa 3 — Cierre y garantia (228 h)
- **Integracion Legados / Documentacion de matriz de integracion operativa**: 40 h
- **Documentacion / Manual tecnico detallado y manual de administracion**: 48 h
- **Documentacion / Documentacion de APIs y flujos funcionales**: 40 h
- **Garantia Post-Produccion / Soporte correctivo durante garantia (5 meses)**: 100 h

---

## QA — 668 h total (18.5%)

### Etapa 1 — Analisis y arquitectura (48 h)
- **QA / Plan de pruebas y diseno de casos**: 48 h

### Etapa 2 — Desarrollo (212 h)
- **QA / Pruebas funcionales de regresion - etapa 1 (sprints iniciales)**: 64 h
- **QA / Pruebas funcionales de regresion - etapa 2 (sprints intermedios)**: 64 h
- **QA / Setup de fixtures, datos de prueba y ambientes de test**: 48 h
- **QA / Gestion y seguimiento de defectos (share desarrollo)**: 36 h — bugs distribuidos 50/50 entre E2 y E3

### Etapa 3 — Cierre y garantia (408 h)
- **QA / Pruebas funcionales de regresion - etapa 3 (cierre/MVP)**: 64 h
- **QA / Pruebas de seguridad (hardening basico)**: 64 h
- **QA / Pruebas de rendimiento y carga**: 56 h
- **QA / Pruebas de usabilidad con usuarios clave**: 48 h
- **QA / Gestion y seguimiento de defectos (share cierre)**: 36 h
- **QA / Automatizacion de pruebas E2E de flujos criticos**: 64 h
- **Auditoria / Tests de auditoria**: 28 h
- **Notificaciones / Tests de notificaciones**: 20 h
- **Usuarios y Seguridad / Tests de seguridad de autenticacion/autorizacion**: 28 h

---

## PM — 460 h total (12.7%)

Tareas transversales distribuidas 25/50/25 aprox. sobre las 3 etapas, con excepciones asignadas por hito.

### Etapa 1 — Analisis y arquitectura (157 h)
- **Gestion del Proyecto / Plan de gestion, cronograma y propuesta metodologica agil (Etapa 1)**: 40 h
- **Gestion del Proyecto / Backlog general y roadmap de sprints**: 48 h
- **Gestion del Proyecto / Coordinacion institucional (share E1)**: 19 h
- **Gestion del Proyecto / Retrospectivas y mejora continua (share E1)**: 12 h
- **Gestion del Proyecto / Seguimiento de avance y reportes (share E1)**: 19 h
- **Gestion del Proyecto / Buffer de coordinacion transversal (share E1)**: 19 h

### Etapa 2 — Desarrollo (138 h)
- **Gestion del Proyecto / Coordinacion institucional (share E2)**: 38 h
- **Gestion del Proyecto / Retrospectivas y mejora continua (share E2)**: 24 h
- **Gestion del Proyecto / Seguimiento de avance y reportes (share E2)**: 38 h
- **Gestion del Proyecto / Buffer de coordinacion transversal (share E2)**: 38 h

### Etapa 3 — Cierre y garantia (165 h)
- **Gestion del Proyecto / Coordinacion institucional (share E3)**: 19 h
- **Gestion del Proyecto / Retrospectivas y mejora continua (share E3)**: 12 h
- **Gestion del Proyecto / Seguimiento de avance y reportes (share E3)**: 19 h
- **Gestion del Proyecto / Capacitacion e induccion a usuarios clave**: 48 h
- **Gestion del Proyecto / Buffer de coordinacion transversal (share E3)**: 19 h
- **Documentacion / Sesiones formales de handover y capacitacion tecnica**: 28 h
- **Garantia Post-Produccion / Cierre de garantia: acta y validacion final**: 20 h

---

## Frontend Ssr — 256 h total (7.1%)

Todo el esfuerzo cae en Etapa 2, siguiendo el desarrollo iterativo de cada modulo.

### Etapa 2 — Desarrollo (256 h)
- **Administracion de Sellos / Pantallas de administracion de sellos**: 76 h
- **Consultar y Precintar / Pantalla de consulta y precintado para operadores**: 76 h
- **Auditoria / Consulta y visualizacion de auditoria**: 56 h
- **Usuarios y Seguridad / Frontend gestion de usuarios**: 48 h

---

## DevOps — 80 h total (2.2%)

### Etapa 3 — Cierre y garantia (80 h)
- **Documentacion / Preparacion y versionado de repositorio institucional (GitLab) con codigo fuente completo**: 32 h
- **Garantia Post-Produccion / Monitoreo, ajustes menores y seguimiento post go-live**: 48 h

---

## Resumen por etapa

| Etapa | Horas | % esfuerzo | % pago pliego | Diferencia |
|-------|------:|-----------:|--------------:|-----------:|
| Etapa 1 — Analisis y arquitectura | 783 h | 21.7% | 20% | +1.7 pp |
| Etapa 2 — Desarrollo y MVP | 1865 h | 51.7% | 40% | +11.7 pp |
| Etapa 3 — Cierre, testing y garantia | 960 h | 26.6% | 40% | -13.4 pp |
| **Total** | **3608 h** | **100.0%** | **100%** | — |

Observacion: el pago del pliego (20/40/40) esta desalineado con la carga real (22/52/27). La Etapa 2 concentra el 52% del esfuerzo pero solo se cobra 40%. La Etapa 3 se cobra 40% pero solo demanda 27% del esfuerzo (incluye 5 meses de garantia con soporte reactivo, no desarrollo). Esto es **favorable al flujo de caja** hacia el cierre, pero exige buen control de scope para no comer la ganancia en la Etapa 2.

---

## Puntos de atencion

- **[posible subestimacion — integracion legados]** El modulo "Integracion con Sistemas Legados" tiene 376 h asignadas, pero el propio agent-output.json marca riesgo alto por documentacion pobre de sistemas Java 1.6-11 / Oracle 11g / JBoss EAP / PL/SQL. Historicamente estas integraciones "sin documentacion" duplican el esfuerzo. Si el partner puede negociar acceso temprano a la documentacion legada, este riesgo se mitiga; si no, sugerir buffer adicional del 20-30% (75-115 h) o clausula de alcance variable.

- **[posible subestimacion — documentacion / transferencia]** El pliego exige **transferencia total** de codigo fuente, modelos, scripts de despliegue y APIs a GitLab institucional como condicion de aceptacion. El modulo "Documentacion Tecnica" tiene 148 h totales (48+40+32+28), lo que parece justo pero no holgado para un sistema con 6 modulos + integraciones legadas + IP completa transferida. Si Aduana rechaza entregables por documentacion insuficiente, el reproceso puede erosionar margen.

- **[FTE contractual > horas estimadas]** El pliego exige dedicacion minima 3.0 FTE combinados x 10 meses = ~4800 h contractuales, mientras las horas funcionales estimadas son 3608 h. Si el contrato se factura por dedicacion fija (no por entregable), sobra headcount y el margen se reduce. **Ya listado en riesgos_internos** — vale reiterarlo por su peso en la ecuacion economica.

- **[concentracion en Backend Sr]** 40.8% del esfuerzo esta en perfil Sr/Arquitecto. Es consecuencia legitima del alcance (integracion legada + arquitectura AWS + logica critica de precintado), pero es tambien el perfil mas caro. Si se necesita bajar costo total, este es el principal punto de rebalanceo.

- **[bajo esfuerzo DevOps]** Solo 80 h (2.2%) para DevOps en 15 meses sobre infraestructura AWS que aloja produccion. Si Aduana entrega el ambiente AWS ya provisto y KLG solo consume, es razonable. Si hay setup de pipelines CI/CD, monitoreo custom o hardening que hoy no esta contemplado, esta cifra queda corta.

---

## Recomendaciones para ganar competitividad

1. **Bajar concentracion de Backend Sr trasladando trabajo a Ssr.** Tareas como "Historial de precintado", "Reportes de auditoria" y "Documentacion de matriz de integracion" ya estan en Ssr — revisar si algunas de "Administracion de Sellos" (validaciones, gestion de ciclo de vida) pueden hacerse por Ssr con supervision Sr, liberando 100-200 h del rate mas caro.

2. **Renegociar la formula partner (42.9% de KLG).** Con margen competitivo del 29.7% hay espacio, pero el partner absorbe 15.1% del pliego (716 UF). Si se baja el ratio a 30-35% (por ej. servicios de valor agregado acotados en vez de comision plana), se recuperan 100-200 UF para bajar precio ofertado o mejorar margen KLG.

3. **Bajar precio ofertado 5-10% para mejorar puntaje economico.** La evaluacion tecnica pesa 40% y la economica el resto. Con margen del 29.7%, se puede bajar hasta 4275 UF (-10%) manteniendo margen ~22%, aun saludable. Combinado con tramo UTM favorable, mejora competitividad sin sacrificar rentabilidad.

4. **Explotar tareas AI-agilizables identificadas.** El analisis interno estima reduccion de 640-858 h por uso de IA (17.7%-23.8% del total). Si se ejecuta con esos niveles reales (documentacion, CRUD, tests unitarios, exports), el costo interno cae sin tocar precio ofertado — mejora directa de margen.

5. **Acceso temprano a documentacion legada** — solicitud formal a Aduana durante la Etapa 1 para reducir el riesgo de sobrecosto en Modulo 7 (Integracion Legados, 376 h). Es la unica palanca de riesgo tecnico critico con mitigacion no-numerica.
