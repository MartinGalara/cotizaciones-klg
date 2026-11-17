# Estimacion interna KLG — dgtm-armada-chile

**Fecha:** 2026-08-28
**Modelo comercial detectado:** proyecto
**Moneda original de la licitacion:** UF
**Tipo de cambio usado:** 2026-08-28

## Resumen ejecutivo

DIRECTEMAR (Armada de Chile) licita el desarrollo de un nuevo Sistema de Emision de Documentos de Cobro (Ordenes de Ingreso/Egreso) y Gestion de Cobranza, con integraciones a sistemas legados de la Armada (SIAN, INTERMAR, Registro de Naves, Contabilidad CGU, planillas de practicaje/pilotaje/inspecciones) y medios de pago (Banco Estado, Transbank/Webpay POS y online). Stack impuesto (MS SQL 2022, Docker/Linux, LDAP AD, JWT, MFA email). Hitos hasta 30-ago-2027 + soporte 48 meses + garantia 3 meses. Presencialidad exigida para instalacion, marcha blanca y capacitacion (bloqueo estructural KLG).

## Totales estimados por KLG

| Concepto | Bajo | Alto | Compromiso al partner |
|---|---|---|---|
| Horas hombre | 10514 | 16508 | 10514 |
| Horas con IA | 7896 | 12446 | — |
| USD KLG al partner | $210280.00 | $330160.00 | — |
| Costo interno estimado | $136682.00 | $214604.00 | — |
| Monto en UF | 4760.52 | 7474.48 | — |


## Vigencia

- Meses de desarrollo: **12**
- Meses de garantia tecnica: **3**
- Fecha limite del contrato: **2027-08-30**


## Ahorro por IA (tareas agilizables)

- **Analisis funcional y diseno del sistema (Hito 1 - 15%) / Levantamiento de requerimientos con Depto Finanzas + TECMAR + Div. Recaudaciones (60 Capitanias de Puerto)**: 20.0% agilizable — Estructuracion de entrevistas y minutas asistida por IA
- **Analisis funcional y diseno del sistema (Hito 1 - 15%) / Mockups UI/UX de todos los modulos**: 25.0% agilizable — Generacion de wireframes iniciales con IA
- **Analisis funcional y diseno del sistema (Hito 1 - 15%) / Modelo de base de datos (entidades, indices, RLS, plan de cuentas)**: 30.0% agilizable — Modelado apoyado con IA
- **Analisis funcional y diseno del sistema (Hito 1 - 15%) / Arquitectura de software (Docker, capas, contratos API)**: 25.0% agilizable — Templates arquitecturales KLG
- **Analisis funcional y diseno del sistema (Hito 1 - 15%) / Documentacion de diseno (levantamiento + arquitectura + mockups + modelo BD)**: 50.0% agilizable — IA acelera redaccion tecnica
- **Setup + infraestructura + seguridad transversal / Setup proyecto, Gitlab privado del adjudicatario, estructura de repos**: 45.0% agilizable — Scaffolding + templates
- **Setup + infraestructura + seguridad transversal / Docker host en Linux + configuracion MS SQL Server 2022**: 30.0% agilizable — Configuraciones apoyadas por IA
- **Setup + infraestructura + seguridad transversal / CI/CD para ambientes prueba y produccion**: 40.0% agilizable — Pipelines de referencia
- **Setup + infraestructura + seguridad transversal / Autenticacion LDAP Active Directory + JWT + MFA correo institucional**: 30.0% agilizable — Patrones conocidos
- **Setup + infraestructura + seguridad transversal / RBAC (roles/perfiles por modulo, permisos granulares)**: 35.0% agilizable — Scaffolding + validaciones
- **Setup + infraestructura + seguridad transversal / TLS 1.3 + certificados + hardening ciberseguridad (Ley 21.663, ISO 27001, DS 83)**: 15.0% agilizable — Requiere validacion humana
- **Modulo Emision de Documentos de Cobro (Hito 2 parte 1) / Modelo de dominio OO.II. + OO.EE. con estados y trazabilidad**: 25.0% agilizable — Logica de negocio compleja
- **Modulo Emision de Documentos de Cobro (Hito 2 parte 1) / Emision OO.II. en pesos y dolar con calculo automatico de mora e intereses**: 20.0% agilizable — Reglas de negocio del DS 427
- **Modulo Emision de Documentos de Cobro (Hito 2 parte 1) / Integracion valor dolar observado desde Banco Central / CMF**: 40.0% agilizable — API REST documentada
- **Modulo Emision de Documentos de Cobro (Hito 2 parte 1) / Generacion PDF de OO.II. y OO.EE. con template oficial DIRECTEMAR**: 45.0% agilizable — Template PDF asistido por IA
- **Modulo Emision de Documentos de Cobro (Hito 2 parte 1) / Envio automatico via correo electronico al usuario maritimo**: 45.0% agilizable — Patron conocido
- **Modulo Emision de Documentos de Cobro (Hito 2 parte 1) / Frontend emision (formularios complejos, seleccion multi-tarifa, unidad ejecutora)**: 30.0% agilizable — UX especifica
- **Modulo Emision de Documentos de Cobro (Hito 2 parte 1) / Logica separacion montos DIRECTEMAR / FONLIT / Viaticos / Terceros**: 15.0% agilizable — Logica compleja plan de cuentas
- **Modulo Gestion de Documentos de Cobro (Hito 2 parte 2) / Maquina de estados (impaga/pagada/anulada/incobrable/depositada)**: 25.0% agilizable — Logica de transicion
- **Modulo Gestion de Documentos de Cobro (Hito 2 parte 2) / Autorizaciones especiales del Usuario Finanzas (cambio moneda, excepciones)**: 25.0% agilizable — Reglas de autorizacion
- **Modulo Gestion de Documentos de Cobro (Hito 2 parte 2) / Audit trail y trazabilidad (usuario, timestamps, comentarios)**: 45.0% agilizable — Patron audit trail
- **Modulo Gestion de Documentos de Cobro (Hito 2 parte 2) / Frontend gestion documentos con filtros y cambios de estado**: 30.0% agilizable — UX especifica
- **Modulo Gestion de Documentos de Cobro (Hito 2 parte 2) / Comprobantes de pago (PDF + duplicados)**: 40.0% agilizable — Template + boilerplate
- **Modulo Administracion del Sistema (Hito 2 parte 3) / CRUD usuarios internos, roles/perfiles y asociacion a modulos**: 45.0% agilizable — CRUD estandar
- **Modulo Administracion del Sistema (Hito 2 parte 3) / Parametros globales + locales por modulo**: 45.0% agilizable — CRUD con validaciones
- **Modulo Administracion del Sistema (Hito 2 parte 3) / Frontend administracion (usuarios, roles, parametros)**: 40.0% agilizable — Formularios estandar
- **Modulo Administracion del Sistema (Hito 2 parte 3) / Auditoria de cambios administrativos**: 40.0% agilizable — Patron audit
- **Modulo Gestion de Cobranza (Hito 3 parte 1) / Seguimiento de OO.II. impagas y consulta por Rut/Unidad Ejecutora**: 30.0% agilizable — Logica de filtros
- **Modulo Gestion de Cobranza (Hito 3 parte 1) / Apremios de cobranza (llamados agendados, emails automaticos, suspension de servicios)**: 20.0% agilizable — Logica de negocio compleja
- **Modulo Gestion de Cobranza (Hito 3 parte 1) / API consulta de suspension para sistemas externos**: 40.0% agilizable — API REST estandar
- **Modulo Gestion de Cobranza (Hito 3 parte 1) / Alertas automaticas en fechas clave y pop-ups a Usuario Local**: 35.0% agilizable — Scheduler + notifs
- **Modulo Gestion de Cobranza (Hito 3 parte 1) / Compromisos de pago y comentarios por OO.II. o grupo**: 40.0% agilizable — CRUD + validaciones
- **Modulo Gestion de Cobranza (Hito 3 parte 1) / Frontend gestion cobranza (dashboards, alertas, filtros)**: 30.0% agilizable — UX compleja
- **Modulo Reportes de Gestion y Trazabilidad (Hito 3 parte 2) / Motor de reportes parametrizables por filtros combinados**: 30.0% agilizable — Query builder
- **Modulo Reportes de Gestion y Trazabilidad (Hito 3 parte 2) / Reportes especificos: vista rapida, emision diaria, conciliacion diaria, cuadratura mensual**: 30.0% agilizable — Templates de reporte
- **Modulo Reportes de Gestion y Trazabilidad (Hito 3 parte 2) / Registro de Transacciones inmutable para auditoria**: 35.0% agilizable — Patron event sourcing
- **Modulo Reportes de Gestion y Trazabilidad (Hito 3 parte 2) / Export a PDF y Excel de todos los reportes**: 50.0% agilizable — Boilerplate export
- **Modulo Reportes de Gestion y Trazabilidad (Hito 3 parte 2) / Frontend reportes con filtros combinados y URL sync**: 30.0% agilizable — UX especifica
- **Modulo Pago a Terceros (Hito 3 parte 3) / Reportes parametrizables de pago a terceros (practicos, inspectores)**: 30.0% agilizable — Reportes complejos
- **Modulo Pago a Terceros (Hito 3 parte 3) / Logica separacion viaticos, maniobras, asignaciones especiales (DS 427)**: 15.0% agilizable — Reglas del reglamento
- **Modulo Pago a Terceros (Hito 3 parte 3) / Frontend pago a terceros**: 40.0% agilizable — CRUD + reportes
- **Modulo Gestion de Tarifas (Hito 4) / CRUD de tarifas con historial (creacion, modificacion, eliminacion) segun DS 427**: 45.0% agilizable — CRUD con audit
- **Modulo Gestion de Tarifas (Hito 4) / Formulas de calculo (monto fijo + porcentaje de dato especifico)**: 25.0% agilizable — Logica de calculo
- **Modulo Gestion de Tarifas (Hito 4) / Frontend administracion de tarifas**: 40.0% agilizable — CRUD frontend
- **Integraciones con sistemas legados y externos / Integracion SIAN (Sistema Integral de Atencion a la Nave)**: 15.0% agilizable — Docs pobres, sistema legado
- **Integraciones con sistemas legados y externos / Integracion INTERMAR**: 15.0% agilizable — Legado
- **Integraciones con sistemas legados y externos / Integracion Registro de Naves**: 15.0% agilizable — Legado
- **Integraciones con sistemas legados y externos / Integracion con sistema Contable externo (registro de hechos economicos)**: 10.0% agilizable — Critico y complejo
- **Integraciones con sistemas legados y externos / Integracion planillas practicaje / pilotaje / inspecciones**: 15.0% agilizable — Legado
- **Integraciones con sistemas legados y externos / Integracion Banco Estado (Caja Vecina, botones pago, TXT diarios pesos y dolar)**: 15.0% agilizable — Multiple canales
- **Integraciones con sistemas legados y externos / Integracion Transbank / Webpay (POS presencial + boton pago online)**: 30.0% agilizable — SDKs documentados
- **Integraciones con sistemas legados y externos / Vistas BD equivalentes a tablas actuales (backward compatibility con sistemas legados)**: 30.0% agilizable — Analisis + SQL
- **Integraciones con sistemas legados y externos / APIs para creacion de OO.II. desde sistemas legados actuales**: 35.0% agilizable — API contract
- **Migracion de datos historicos (desde 2003) / Analisis de fuente y mapping de datos historicos**: 20.0% agilizable — Analisis humano
- **Migracion de datos historicos (desde 2003) / Scripts ETL de migracion**: 30.0% agilizable — Scaffolding scripts
- **Migracion de datos historicos (desde 2003) / Validacion y reconciliacion de datos migrados**: 15.0% agilizable — QA humano
- **Portal de incidencias y Mesa de Ayuda (a proveer) / Portal de tickets con SLA, escalamiento jerarquico, evidencias**: 40.0% agilizable — CRUD + workflow
- **Portal de incidencias y Mesa de Ayuda (a proveer) / Reportes SLA (exportables por criterios)**: 45.0% agilizable — Reportes estandar
- **Portal de incidencias y Mesa de Ayuda (a proveer) / Frontend portal incidencias (usuarios internos DIRECTEMAR)**: 40.0% agilizable — Formularios + tablas
- **Portal de incidencias y Mesa de Ayuda (a proveer) / Setup mesa de ayuda (numero telefonico Chile + email + procesos)**: 5.0% agilizable — Coordinacion
- **QA, testing y aseguramiento de calidad / Unit tests (paralelo al desarrollo, ~20% del esfuerzo backend)**: 50.0% agilizable — Boilerplate de tests
- **QA, testing y aseguramiento de calidad / Tests de integracion (flujos con sistemas legados y contable)**: 30.0% agilizable — Mocks complejos
- **QA, testing y aseguramiento de calidad / E2E tests (Playwright/Cypress) para flujos criticos**: 30.0% agilizable — Scripts asistidos
- **QA, testing y aseguramiento de calidad / Setup fixtures + seed data**: 40.0% agilizable — Boilerplate
- **QA, testing y aseguramiento de calidad / Coordinacion pentesting (KLG facilita, ejecuta DIRECTEMAR o tercero)**: 10.0% agilizable — Coord humana
- **QA, testing y aseguramiento de calidad / Correcciones de iteraciones QA (hasta 3 gratuitas por modulo, riesgo de multas)**: 25.0% agilizable — Refactor asistido
- **Instalacion, marcha blanca, capacitacion y handover (Hito 5 - 5%) / Instalacion presencial en ambientes prueba y produccion (Valparaiso)**: 5.0% agilizable — Presencial
- **Instalacion, marcha blanca, capacitacion y handover (Hito 5 - 5%) / Marcha blanca 30 dias corridos por Hito (soporte activo, correccion incidencias)**: 10.0% agilizable — Soporte real
- **Instalacion, marcha blanca, capacitacion y handover (Hito 5 - 5%) / Manuales (instalacion, tecnico con diccionario de datos, usuario)**: 55.0% agilizable — Docs asistidas por IA + boost por transferencia codigo
- **Instalacion, marcha blanca, capacitacion y handover (Hito 5 - 5%) / Capacitacion tecnica + usuarios finales (min 1 semana x 8h presencial u online)**: 10.0% agilizable — Sesiones humanas
- **Instalacion, marcha blanca, capacitacion y handover (Hito 5 - 5%) / Handover formal a DIRECTEMAR y equipo TECMAR (transferencia codigo fuente + IP)**: 25.0% agilizable — Docs asistidas
- **Instalacion, marcha blanca, capacitacion y handover (Hito 5 - 5%) / Transferencia repositorio Gitlab + documentacion + IP**: 25.0% agilizable — Automatizable parcial
- **Gestion de proyecto y coordinacion / PM + Comision de Reconocimiento y Recepcion (~10% del esfuerzo)**: 10.0% agilizable — Minutas + informes con IA
- **Gestion de proyecto y coordinacion / Reuniones semanales, refinamientos, demos y actas (via Teams/online)**: 5.0% agilizable — Coordinacion humana
- **Soporte 48 meses post-garantia (compromiso separado del pliego) / Mesa de ayuda 8-17h dias habiles + monitoreo + atencion incidencias**: 25.0% agilizable — Triage asistido por IA
- **Soporte 48 meses post-garantia (compromiso separado del pliego) / Mantencion correctiva + parches + upgrades de componentes (48 meses)**: 20.0% agilizable — Trabajo tecnico continuo
- **Soporte 48 meses post-garantia (compromiso separado del pliego) / Actualizaciones de seguridad (Ley 21.663) + informes ante vulnerabilidades**: 20.0% agilizable — Reportes asistidos
- **Bolsa mejoras evolutivas (400 HH minimo del pliego) / Bolsa de horas para desarrollos y mejoras evolutivas autorizadas por administrador de contrato**: 30.0% agilizable — Trabajo variado; promedio


Reduccion total estimada: **2618h** (bajo) / **4062h** (alto).

## Sugerencias de precio al partner

Rangos en USD sobre el precio base KLG:

| Margen | USD bajo | USD alto |
|---|---|---|
| +15% | $241822.00 | $379684.00 |
| +20% | $252336.00 | $396192.00 |
| +25% | $262850.00 | $412700.00 |


## Analisis competitivo del precio del pliego

**Modelo:** aplicamos la formula del partner (ratio fijo sobre lo que le paga a KLG). Del techo del pliego se descuentan KLG (horas promedio × rate × TC), impuestos e importe del partner. Lo que sobra es el **margen competitivo** — cuanto podemos bajar el precio de la oferta y seguir cerrando los numeros con la formula pactada.

**Horas KLG (promedio):** 13511 h ≡ **6117.50 UF** al rate KLG × TC vigente.

| Concepto | Valor (UF) | % del total |
|---|---:|---:|
| Total de la licitacion | 10929.00 | 100.0% |
| — KLG (horas promedio × rate) | 6117.50 | 56.0% |
| — Impuestos (20% del total) | 2185.80 | 20.0% |
| — Partner (42.9% de KLG) | 2621.96 | 24.0% |
| = **Suma comprometida** | **10925.26** | **100.0%** |
| = **Margen competitivo** | **3.74** | **0.0%** |

Margen competitivo minimo (0.0%). Riesgoso — cualquier oferta competitiva similar te saca de la ecuacion.

_TC USD → UF: 0.0226._



## Analisis competitivo — Escenario SDD (Specification-Driven Development)

**Metodo:** aplicamos el metodo SDD KLG (ver `catalogo/sdd-klg.md`): SDDs formales por dominio → codigo generado + verificado desde spec → docs son los SDDs mismos. La reduccion se aplica **tarea por tarea** en base al campo `sdd_reduccion_pct` que el estimador asigna, condicionado por bloqueantes del pliego.

**Estado de viabilidad SDD:** `restringido` (factor de ahorro aplicable: **90%**)

**Bloqueantes detectados en el pliego:**
- B3: documentacion obligatoria en formato/manuales especificos (manual de instalacion, manual tecnico con diccionario de datos, manual de usuario) — fuente: Bases Tecnicas punto 5.k y Anexo 1 punto 1. Los SDDs se re-formatean al template DIRECTEMAR al final.
- B5: confidencialidad estricta militar aplicable a specs y codigo por tratarse de sistema de recaudacion de la Armada — fuente: Bases Tecnicas punto 4 (Normas Penales sobre materias clasificadas, Codigo Justicia Militar Arts. 255-257) y clausula 23 (Confidencialidad y Reserva). Obliga a mantener SDDs en infraestructura KLG controlada.


### Comparativa Tradicional vs SDD

| Concepto | Tradicional | SDD | Ahorro |
|---|---:|---:|---:|
| Horas KLG (promedio) | 13511 h | 10453 h | **-3058 h (22.6%)** |
| KLG en UF | 6117.50 | 4732.69 | -1384.81 |
| Suma comprometida | 10925.26 (100.0%) | 8946.92 (81.9%) | — |
| **Margen competitivo** | **3.74 (0.0%)** | **1982.08 (18.1%)** | — |

### Descomposicion del escenario SDD

| Concepto | Valor (UF) | % del total |
|---|---:|---:|
| Total de la licitacion | 10929.00 | 100.0% |
| — KLG SDD (horas reducidas × rate) | 4732.69 | 43.3% |
| — Impuestos (20% del total) | 2185.80 | 20.0% |
| — Partner (42.9% de KLG SDD) | 2028.43 | 18.6% |
| = **Suma comprometida SDD** | **8946.92** | **81.9%** |
| = **Margen competitivo SDD** | **1982.08** | **18.1%** |

Escenario SDD con margen saludable (18.1%). El metodo SDD abre espacio real para bajar el precio o negociar mejor con el partner.

### Semaforo doble

- **Tradicional:** 0.0% margen — minimo
- **SDD:** 18.1% margen — saludable

_Nota del estimador sobre SDD:_ Escenario SDD restringido: la palanca fuerte esta en documentacion tecnica (manuales generados desde los SDDs y re-formateados al template DIRECTEMAR), CRUDs y boilerplate de los modulos administrativos, y tests derivados de RN-XX del domain model. La palanca cae en integraciones con sistemas legados (SIAN, INTERMAR, Contabilidad CGU, planillas de practicaje) donde la documentacion externa es pobre, y en tareas presenciales (instalacion, marcha blanca, capacitacion) donde el ahorro es marginal. Ahorro global esperado 25-30% del esfuerzo tradicional.



## Viabilidad

- **Numerica (rate vs costo):** viable
- **Cualitativa (subagent):** no-viable
  - Razones: Descarte por presencialidad estructural: el pliego exige asistencia presencial permanente de personal del adjudicatario en dependencias de DIRECTEMAR (Valparaiso) para instalacion en servidor, marcha blanca por Hito, capacitacion inicial y a usuarios finales, asistencia presencial ante falla cuando se agotan instancias remotas, y menciona explicitamente a 'personas que trabajaran en las dependencias de la DIRECTEMAR' con reglas de convivencia militar. KLG opera 100% remoto desde Argentina y no puede cumplir este requerimiento por si sola. Adicionalmente, es un cliente militar (Armada) con exposicion penal por Codigo de Justicia Militar y el proceso previo se declaro desierto (umbral tecnico alto).
  - Sugerencias: Solo viable si el partner asume integramente la parte presencial (equipo local en Valparaiso para instalacion, marcha blanca, capacitacion y guardia presencial ante fallas). KLG podria ejecutar todo el desarrollo, integraciones, QA, soporte remoto L2/L3 y documentacion, delegando en el partner: (a) firma como oferente y responsabilidad contractual, (b) presencia fisica en Valparaiso durante hitos criticos, (c) mesa de ayuda con numero telefonico Chile, (d) supervision presencial de instalacion en servidores DIRECTEMAR. El detalle de horas queda listo para negociar con partner en ese esquema.
  

## Supuestos (visibles al partner)

- Se ofertan servicios de desarrollo llave en mano + soporte 48 meses + garantia 3 meses post puesta en marcha, segun bases del pliego.
- Stack impuesto por DIRECTEMAR: MS SQL Server 2022, Docker sobre Linux, Java/Node/Python/JS/TS (ultima version estable), JWT, LDAP Active Directory, MFA por correo institucional.
- Se incluye transferencia integra de propiedad intelectual y codigo fuente a DIRECTEMAR al momento de la puesta en produccion (repositorio Gitlab privado del adjudicatario transferido). Esto implica documentacion tecnica exhaustiva, manuales de instalacion, tecnicos y de usuario, y capacitacion tecnica del equipo receptor de DIRECTEMAR.
- Se cumple con normativa Chile: Ley 21.663 (Ciberseguridad), Ley 21.719 (Datos personales), Ley 21.180 (Transformacion digital), ISO 27001, DS 83, DS 93.
- Se incluye Mesa de Ayuda con numero telefonico Chile + email + portal de incidencias (SLA con multas UF); integracion contable externa (CGU) es critica y se incluyen ~9 integraciones con sistemas legados (SIAN, INTERMAR, Registro Naves, Planillas practicaje/pilotaje/inspecciones, Contabilidad, Banco Estado, Transbank/Webpay, valor dolar BC/CMF).
- Migracion de datos historicos desde el sistema actual (en produccion desde 2003) esta incluida.
- Se contempla al menos 400 HH de bolsa para desarrollos y mejoras evolutivas dentro del contrato, autorizadas por el administrador de contrato.
- El plazo total de desarrollo es de aprox. 12 meses (Hito 1 al 30-nov-2026; Hitos 2-5 al 30-ago-2027) con 5 hitos secuenciales sujetos a QA de DIRECTEMAR o tercero autorizado.


## Supuestos internos KLG (no compartidos)

- KLG participa como subcontratista tecnico del partner intermediario; el partner asume la interfaz formal con DIRECTEMAR y las obligaciones de presencia local en Valparaiso (personal permanente en dependencias, instalacion, marcha blanca, capacitacion, asistencia ante falla).
- Rate KLG al partner USD 20/h; costo interno KLG USD 13/h. Margen minimo para viabilidad 25%.
- Precio total pliego: $434.042.600 CLP IVA incluido = UF 10.929 aprox (UF ~39.708). Desarrollo $314M (~UF 7.907) + Soporte 48m $120M (~UF 3.022). El input inicial menciono UF 9.436 (numeros del presupuesto de mercado 2024, previo al ajuste por robustez y reajuste anual); se uso el actualizado del pliego.


## Riesgos (visibles al partner)

- Regimen de multas UF exigente: 3 UF por dia de atraso por Hito; 5 UF por cada rechazo desde el 4to en QA con tope de 5 correcciones (6ta = termino anticipado); topes de 60/45 UF por Hitos y multas por SLA. Requiere planificacion estricta y buffer de calidad.
- Documentacion tecnica y funcional de los sistemas legados (SIAN, INTERMAR, Registro Naves, Planillas, Contabilidad CGU) puede ser pobre o inexistente, lo que aumenta el esfuerzo real de integracion mas alla del rango bajo.
- Comision de Reconocimiento y Recepcion (Jefe Finanzas + asesor Finanzas + asesor TECMAR) tiene 5 dias habiles para observar y 10 dias habiles el adjudicatario para corregir; hitos son secuenciales (no se puede avanzar al Hito N+1 sin Hito N aprobado).
- El pliego exige asistencia presencial del adjudicatario en dependencias de la DIRECTEMAR (Valparaiso) para: instalacion en servidor, marcha blanca, capacitacion, personal permanente en sitio y asistencia presencial ante falla cuando no se resuelve remoto (bases tecnicas puntos 5.a, 5.i, 5.j, 6.j y clausula 24). Este es un requerimiento estructural del cliente.
- Ley 21.663 de Ciberseguridad exige medidas tecnicas y administrativas + pruebas de pentesting por terceros autorizados durante toda la vigencia del contrato; subsanacion de hallazgos dentro de plazos de bases (potencial esfuerzo adicional no cuantificado).
- Ley 21.719 de Datos Personales entra en vigencia el 01-dic-2026 (mismo periodo del desarrollo); el sistema debe proveer herramientas para cumplirla desde el arranque.
- Ventanas de bloqueo mensuales para actualizaciones/parches: entre dia 25 del mes en curso y dia 10 del mes siguiente por cierres contables (limita ventanas de deploy).
- El proceso anterior (ID 3134-10-LR26) se declaro desierto por no cumplir requisitos, lo que sugiere umbrales tecnicos y de experiencia altos.


## Riesgos internos KLG (no compartidos)

- requerimiento de presencialidad no compatible con KLG (equipo remoto en Argentina) — referencia: Bases Tecnicas punto 5.a (asistencia presencial en dependencias DIRECTEMAR ante falla), 5.i.3 (instalacion del SISTEMA integramente por profesionales del adjudicatario supervisado en sitio), 5.j (capacitacion presencial o online en dependencias DIRECTEMAR), 6.j (instalacion presencial en servidores DIRECTEMAR), clausula 24 (personas que trabajaran en las dependencias de la DIRECTEMAR).
- Cliente militar (Armada de Chile) — Codigo de Justicia Militar Arts. 255-257 sanciona divulgacion de informacion clasificada con penas de presidio; expone al equipo de desarrollo a riesgo penal adicional si la informacion se clasifica como reservada.
- El proceso previo (3134-10-LR26) se declaro desierto — umbral tecnico alto y probable friccion para ofertas competitivas; segundo intento con especificaciones actualizadas.
- Bolsa de 400 HH evolutivas + soporte 48 meses agregan cola de compromiso operacional de largo plazo con riesgo cambiario (UF vs USD) y de rotacion de equipo.
- Regimen de multas anuales tope 300 UF puede erosionar margen si hay incidentes de SLA repetidos; ademas 6ta correccion QA = termino anticipado (riesgo binario).
- Ventanas de deploy restringidas por cierre contable mensual dificultan hotfixes y aumentan costo operativo del soporte.


## Transferencia de codigo fuente / IP

> El contrato exige transferencia de código fuente y propiedad intelectual al cliente al finalizar.
>
> **Impacto en estimacion:** mayor esfuerzo de documentacion tecnica, handover formal y capacitacion (~+10-15% en modulos de documentacion y capacitacion).
