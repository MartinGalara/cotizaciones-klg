# Estimacion interna KLG — municipalidad-torres-del-paine

**Fecha:** 2026-07-24
**Modelo comercial detectado:** proyecto
**Moneda original de la licitacion:** CLP
**Tipo de cambio usado:** 2026-07-24

> ⚠ **SANITY CHECK PRESUPUESTO FALLADO**
>
> Precio del pliego insuficiente: en el peor caso KLG solo consume 89779251.20 CLP, dejando -65779251.20 CLP negativos para el partner. Ni siquiera cubre KLG a rate acordado.

## Resumen ejecutivo

Licitacion publica (LE, sin Convenio Marco) de la Municipalidad de Torres del Paine (ID 4589-12-LE26) para una plataforma web integral de gestion municipal (SaaS/Cloud) con 14 modulos obligatorios: gestion documental con firma electronica avanzada, expediente electronico, correspondencia/oficina de partes, DTE, compras, viajes/flota, RRHH completo, portal ciudadano, OIRS, reportabilidad, control horario, PMG, Ley Karin y gestion de tareas/calendario/subrogancias, mas integraciones obligatorias con ClaveUnica, FirmaGob, DocDigital y SII. Contrato a suma alzada por 24 meses, presupuesto maximo CLP 30.000.000 impuestos incluidos, puesta en marcha completa en 30 dias corridos y soporte 8x5 con SLA y multas por incumplimiento de hasta 10% del contrato. El alcance funcional es propio de un ERP municipal completo; el presupuesto disponible es extremadamente bajo en relacion al esfuerzo de implementacion y 24 meses de soporte/mantenimiento requeridos.

## Totales estimados por KLG

| Concepto | Bajo | Alto | Compromiso al partner |
|---|---|---|---|
| Horas hombre | 2920 | 4744 | 2584 |
| Horas con IA | 2214 | 3596 | — |
| USD KLG al partner | $58400.00 | $94880.00 | — |
| Costo interno estimado | $37960.00 | $61672.00 | — |
| Monto en CLP (a TC oficial 946) | 55260416.00 | 89779251.20 | — |



## Vigencia

- Meses de desarrollo: **1**
- Meses de garantia tecnica: **23**


## Ahorro por IA (tareas agilizables)

- **Infraestructura y arquitectura base / Diseno de arquitectura SaaS multi-modulo y ambientes (dev/qa/prod)**: 20.0% agilizable — Decision arquitectonica; IA ayuda en boilerplate de IaC pero el diseno es manual.
- **Infraestructura y arquitectura base / CI/CD pipelines para despliegue continuo**: 45.0% agilizable — Pipelines estandar generables con asistencia de IA.
- **Infraestructura y arquitectura base / Infraestructura cloud con HA 99.9%, monitoreo y alerting**: 20.0% agilizable — Configuracion de HA y monitoreo requiere ajuste fino manual.
- **Infraestructura y arquitectura base / Politicas de backup diario, DR (RPO 24h/RTO 8h) y pruebas de restauracion**: 25.0% agilizable — Scripts de backup agilizables con IA; validacion y pruebas son manuales.
- **Seguridad, autenticacion y auditoria / RBAC multi-perfil por usuario, rol y unidad**: 35.0% agilizable — Patron RBAC conocido, boilerplate acelerable.
- **Seguridad, autenticacion y auditoria / MFA para cuentas administradoras y privilegiadas**: 40.0% agilizable — Integracion TOTP estandar.
- **Seguridad, autenticacion y auditoria / Integracion ClaveUnica (OAuth gubernamental)**: 15.0% agilizable — Integracion custom con documentacion estatal variable.
- **Seguridad, autenticacion y auditoria / Auditoria de eventos y trazabilidad de cambios criticos**: 40.0% agilizable — Logging estructurado, patron repetible.
- **Seguridad, autenticacion y auditoria / Cifrado en transito/reposo y gestion de vulnerabilidades**: 20.0% agilizable — Hardening requiere revision manual de politicas.
- **Gestion documental / Editor de documentos WYSIWYG en linea con plantillas por tipo documental**: 20.0% agilizable — UX de editor rico requiere trabajo manual fino, aunque scaffolding se acelera.
- **Gestion documental / Motor de plantillas, campos automaticos y numeracion configurable (por unidad/tipo/serie)**: 20.0% agilizable — Logica de negocio custom de numeracion y series.
- **Gestion documental / Flujos de visacion, V°B° y devolucion con observaciones**: 20.0% agilizable — Workflow engine custom.
- **Gestion documental / Firma electronica simple/multiple e integracion FirmaGob**: 10.0% agilizable — Integracion estatal critica con documentacion variable, poco agilizable.
- **Gestion documental / Versionamiento y trazabilidad completa de documentos**: 35.0% agilizable — Patron de versionado estandar.
- **Gestion documental / Clasificacion de confidencialidad (publico/reservado/confidencial) y permisos**: 20.0% agilizable — Reglas de acceso sensibles requieren revision manual.
- **Gestion documental / Distribucion de documentos (interna, email, DocDigital)**: 30.0% agilizable — Integraciones de envio con patrones conocidos.
- **Gestion documental / Validacion de documento final (QR, hash, codigo verificador)**: 40.0% agilizable — Generacion de hash/QR es boilerplate.
- **Expediente electronico / CRUD de expedientes con metadatos y estados**: 45.0% agilizable — CRUD estandar.
- **Expediente electronico / Asociacion documental, cronologia e indice/foliacion**: 25.0% agilizable — Logica de foliacion y orden cronologico es especifica.
- **Expediente electronico / Consulta, busqueda y exportacion integra del expediente**: 40.0% agilizable — Exportacion estructurada, patron repetible.
- **Expediente electronico / Comparticion controlada por permisos entre unidades**: 35.0% agilizable — Permisos sobre patron RBAC existente.
- **Correspondencia y oficina de partes / Ingreso, derivacion y seguimiento de correspondencia interna/externa**: 35.0% agilizable — Flujo CRUD con estados, parcialmente estandar.
- **Correspondencia y oficina de partes / Clasificacion de reserva/confidencialidad de correspondencia**: 30.0% agilizable — Reutiliza motor de permisos de documentos.
- **Correspondencia y oficina de partes / Casilla electronica institucional y comprobantes de recepcion/despacho**: 20.0% agilizable — Integracion de correo con trazabilidad custom.
- **Correspondencia y oficina de partes / Vinculacion de correspondencia con expedientes y documentos**: 35.0% agilizable — Relaciones entre entidades ya modeladas.
- **Gestion de DTE, facturas y boletas / Registro, derivacion y control de estados de DTE/facturas/boletas**: 30.0% agilizable — Flujo de estados parametrizable.
- **Gestion de DTE, facturas y boletas / Integracion/consulta con SII para validacion de DTE**: 10.0% agilizable — Integracion estatal critica, documentacion variable segun disponibilidad de credenciales.
- **Gestion de DTE, facturas y boletas / Alertas de plazos y vinculacion con solicitudes de compra/decretos de pago**: 40.0% agilizable — Sistema de alertas reutilizable de otros modulos.
- **Solicitudes de compra y control de pago de facturas / Flujo de solicitud, visacion y aprobacion de compras**: 35.0% agilizable — Workflow de aprobacion estandar.
- **Solicitudes de compra y control de pago de facturas / Vinculacion con DTE, facturas y documentos de respaldo**: 35.0% agilizable — Relaciones entre modulos ya modelados.
- **Viajes, cometidos, decretos y flota / Flujo de solicitud de cometidos/viajes y decretos asociados**: 35.0% agilizable — Workflow reutilizando motor documental.
- **Viajes, cometidos, decretos y flota / Administracion de vehiculos institucionales, conductores y vencimientos**: 35.0% agilizable — CRUD con reglas de disponibilidad.
- **Viajes, cometidos, decretos y flota / Alertas de vencimientos y conflictos de disponibilidad**: 40.0% agilizable — Motor de alertas reutilizable.
- **Modulos de recursos humanos / Permisos administrativos y vacaciones/feriados legales**: 35.0% agilizable — CRUD con reglas de saldo.
- **Modulos de recursos humanos / Registro y control de horas extraordinarias**: 35.0% agilizable — CRUD estandar con calculo simple.
- **Modulos de recursos humanos / Licencias medicas/de salud con confidencialidad reforzada**: 30.0% agilizable — Requiere reglas de acceso restringido.
- **Modulos de recursos humanos / Ficha de funcionario parametrizable**: 45.0% agilizable — CRUD estandar.
- **Modulos de recursos humanos / Liquidaciones de remuneraciones (carga, firma, consulta, descarga)**: 25.0% agilizable — Requiere firma y control de acceso estricto.
- **Modulos de recursos humanos / Autoservicio de funcionario (saldos, historial, estados) y administracion de reglas**: 35.0% agilizable — UI de consulta sobre datos ya modelados.
- **Portal ciudadano / Autenticacion ciudadana via ClaveUnica y perfil externo**: 15.0% agilizable — Reutiliza integracion ClaveUnica pero con flujo publico distinto.
- **Portal ciudadano / Formularios electronicos dinamicos y presentacion de tramites**: 25.0% agilizable — Motor de formularios parametrizables, parcialmente generable.
- **Portal ciudadano / Seguimiento de estado de tramites y notificaciones al ciudadano**: 35.0% agilizable — Reutiliza motor de notificaciones interno.
- **Portal ciudadano / Oficina de partes digital externa (recepcion de documentos/facturas)**: 30.0% agilizable — Extension del modulo de correspondencia.
- **Portal ciudadano / Mapa georreferenciado de servicios, noticias y calendario administrable**: 30.0% agilizable — Integracion de mapas y CMS liviano.
- **Portal ciudadano / UI accesible (temas, contraste, tamano de fuente, responsive, persistencia de preferencias)**: 30.0% agilizable — Componentes de accesibilidad con patrones conocidos pero validacion manual.
- **Oficina OIRS / Ingreso, derivacion, plazos, trazabilidad y cierre de solicitudes ciudadanas**: 35.0% agilizable — Workflow similar a correspondencia/expediente.
- **Reportabilidad / Motor de reportes y paneles configurables multi-modulo**: 25.0% agilizable — Motor generico requiere diseno cuidadoso.
- **Reportabilidad / Exportacion XLSX/CSV/PDF de reportes y listados**: 50.0% agilizable — Exportadores estandar altamente generables.
- **Reportabilidad / Dashboards con graficos por modulo**: 40.0% agilizable — Widgets de grafico reutilizables (Recharts/ECharts).
- **Control horario / Registro de marcacion, restricciones por dispositivo/IP/ubicacion**: 25.0% agilizable — Reglas de restriccion requieren ajuste especifico.
- **Control horario / Reportabilidad, historial y exportacion de marcaciones**: 40.0% agilizable — Reutiliza motor de reportes.
- **Control y seguimiento PMG / Gestion de metas, responsables, evidencias y estados de cumplimiento**: 35.0% agilizable — CRUD con flujo de estados.
- **Control y seguimiento PMG / Reportabilidad, impresion/exportacion y consulta de solo lectura para concejales**: 40.0% agilizable — Reutiliza motor de reportes y permisos.
- **Modulo Ley Karin / Flujo confidencial de denuncias con perfiles de acceso restringidos**: 15.0% agilizable — Requisitos de confidencialidad reforzada exigen diseno manual cuidadoso.
- **Gestion de tareas, calendario institucional y subrogancias / Asignacion y seguimiento de tareas con notificaciones**: 35.0% agilizable — In-app notifications con patron conocido.
- **Gestion de tareas, calendario institucional y subrogancias / Calendario institucional con exportacion/sincronizacion estandar**: 40.0% agilizable — Integracion de formato iCal estandar.
- **Gestion de tareas, calendario institucional y subrogancias / Gestion de subrogancias y redireccion automatica de tareas**: 30.0% agilizable — Logica de negocio especifica sobre asignaciones.
- **Migracion de datos historicos / Analisis de datos legacy y mapeo hacia el nuevo modelo**: 15.0% agilizable — Depende de calidad de datos del proveedor saliente, mayormente manual.
- **Migracion de datos historicos / Migracion de prueba e informe de resultados**: 20.0% agilizable — Scripts de ETL parcialmente generables, validacion manual.
- **Migracion de datos historicos / Migracion definitiva y validacion por muestras/totales de control**: 15.0% agilizable — Ejecucion critica que exige verificacion manual exhaustiva.
- **Migracion de datos historicos / Repositorio historico consultable para datos no migrables estructuradamente**: 35.0% agilizable — Repositorio de solo lectura, patron simple.
- **Capacitacion y documentacion / Preparacion de manuales, videos e instructivos para usuarios y administradores**: 55.0% agilizable — Documentacion tecnica altamente agilizable con IA.
- **QA y testing integral / Plan de pruebas y casos funcionales por modulo (14 modulos + integraciones)**: 30.0% agilizable — Generacion de casos de prueba parcialmente asistible con IA.
- **QA y testing integral / Regresion y ajustes post marcha blanca**: 10.0% agilizable — Correccion de bugs detectados, mayormente manual.
- **Gestion de proyecto (24 meses) / Kickoff, planificacion y plan de implementacion/migracion/pruebas**: 20.0% agilizable — Documentos de plan parcialmente generables, decision de contenido manual.
- **Gestion de proyecto (24 meses) / Reporting de cumplimiento SLA y disponibilidad durante 24 meses**: 30.0% agilizable — Generacion de reportes periodicos parcialmente automatizable.
- **Soporte y mantenimiento (24 meses) / Soporte tecnico correctivo 8x5 y mesa de ayuda/tickets durante 24 meses**: 15.0% agilizable — Atencion de incidentes reales, poco agilizable; triage inicial puede asistirse con IA.
- **Soporte y mantenimiento (24 meses) / Mantenimiento evolutivo y adecuaciones normativas durante 24 meses**: 25.0% agilizable — Cambios normativos requieren interpretacion legal manual, implementacion parcialmente agilizable.
- **Soporte y mantenimiento (24 meses) / Monitoreo de disponibilidad (99.9%) y reporting de SLA durante 24 meses**: 30.0% agilizable — Dashboards de monitoreo reutilizables, revision manual periodica.


Reduccion total estimada: **706h** (bajo) / **1148h** (alto).

## Sugerencias de precio al partner

Rangos en USD sobre el precio base KLG:

| Margen | USD bajo | USD alto |
|---|---|---|
| +15% | $67160.00 | $109112.00 |
| +20% | $70080.00 | $113856.00 |
| +25% | $73000.00 | $118600.00 |


## Descomposicion residual del precio del pliego

Modelo: el partner NO reserva un % fijo. Su margen es residual = precio del pliego − impuestos − costo de KLG al rate acordado. Si el residual queda muy alto, la competencia probablemente baje el precio y KLG pierde la licitacion. Si queda muy bajo, el partner no acepta.

**Estimacion de desarrollo KLG:** 2920 h – 4744 h equivalente a **55260416.00 – 89779251.20 CLP** al rate KLG × TC vigente. Compromiso propuesto: **2584 h ≡ 48901683.20 CLP**.

| Concepto | Valor (CLP) | % del total |
|---|---:|---:|
| Precio total del pliego | 30000000.00 | 100% |
| — Impuestos estimados (20%) | 6000000.00 | 20% |
| = Neto disponible (KLG + partner) | 24000000.00 | 80% |
| — KLG (rango horas × rate) | 55260416.00 – 89779251.20 | 184.2% – 299.3% |
| = **Partner residual** | **-65779251.20 – -31260416.00** | **-219.3% – -104.2%** |

**Semaforo del partner residual:** `ROJO_BAJO`

Partner residual negativo (peor caso -219.3%, mejor caso -104.2%). El precio del pliego no alcanza para pagar KLG al rate acordado — no viable.

_TC USD → CLP: 946.2400._



## Viabilidad

- **Numerica (rate vs costo):** viable
- **Cualitativa (subagent):** no-viable
  - Razones: El presupuesto maximo de CLP 30.000.000 (impuestos incluidos) para 24 meses equivale a aproximadamente USD 31.700 totales (~USD 1.320/mes) al tipo de cambio de referencia. El esfuerzo de ingenieria estimado para el alcance descrito (14 modulos obligatorios de un ERP municipal completo, integraciones estatales criticas, SLA 24/7 con penalidades, migracion de datos y 24 meses de soporte/mantenimiento) ronda entre 2.900 y 4.300+ horas. Esto implica un rate efectivo muy por debajo del costo interno KLG (USD 13/h), incluso antes de considerar margen de partner, impuestos o reservas. El contrato es a suma alzada sin reajustes, con multas de hasta 10% del monto total, lo que agrava el riesgo financiero.
  - Sugerencias: Si el partner insiste en presentar oferta, evaluar: (a) participar solo si asume el proyecto como inversion de portafolio/referencia sin expectativa de margen en los 24 meses; (b) intentar via consultas/aclaraciones reducir el alcance obligatorio (ej. diferir modulos de menor criticidad como PMG o Ley Karin a fases posteriores) o extender el plazo de puesta en marcha; (c) evaluar si conviene no presentarse dado el desajuste estructural entre presupuesto y alcance.
  

## Supuestos (visibles al partner)

- La prestacion del servicio permite trabajo remoto para el equipo de desarrollo; solo hitos especificos (capacitacion, marcha blanca) podrian requerir presencia segun defina la Municipalidad.
- El equipo del partner/oferente cuenta con experiencia previa en integraciones con plataformas estatales chilenas (ClaveUnica, FirmaGob, DocDigital, SII).
- La Municipalidad entregara oportunamente las credenciales, habilitaciones y antecedentes necesarios para las integraciones obligatorias con plataformas del Estado.
- Los datos historicos a migrar seran entregados por el proveedor saliente en formatos exportables y documentados; datos no estructurados se incorporaran a un repositorio historico consultable, segun lo permiten las bases.
- Las 12 horas cronologicas minimas de capacitacion se ejecutan en modalidad remota o presencial segun disponibilidad, sin overhead logistico mayor.


## Supuestos internos KLG (no compartidos)

- Se asume que KLG participaria como subcontratista tecnologico de un partner/oferente que licita directamente ante la Municipalidad, dado que la Ley 19.886 exige inscripcion en Registro de Proveedores/ChileProveedores del oferente formal.
- Se asume tipo de cambio CLP/USD de referencia segun contexto.md (USD/CLP 946.24) para el analisis interno de viabilidad; el contrato se factura en CLP durante 24 meses sin reajustes, exponiendo a riesgo cambiario.
- Se asume que el partner podria intentar tomar este proyecto como inversion estrategica de portafolio/referencia en el sector municipal chileno, aceptando margen negativo o nulo en el corto plazo.


## Riesgos (visibles al partner)

- El plazo de puesta en marcha completa (30 dias corridos desde credenciales) es muy ajustado para el alcance de 14 modulos obligatorios mas integraciones estatales criticas; existe riesgo de multas por atraso (1 UTM por dia habil) desde el inicio del contrato.
- La disponibilidad y estabilidad de las integraciones estatales (ClaveUnica, FirmaGob, DocDigital, SII) depende de terceros fuera del control del oferente; demoras en su habilitacion pueden impactar la aceptacion de la puesta en marcha.
- El presupuesto maximo disponible (CLP 30.000.000 impuestos incluidos por 24 meses) es considerablemente bajo en relacion al alcance funcional exigido (ERP municipal completo con 14 modulos, SLA 24/7 y soporte continuo), lo que puede presionar recortes de calidad o incumplimientos de SLA no deseables para ningun oferente serio.


## Riesgos internos KLG (no compartidos)

- El presupuesto fijo sin reajustes durante 24 meses en un contexto de riesgo cambiario e inflacionario CLP representa perdida de poder adquisitivo real del contrato mes a mes para KLG como subcontratista.
- El rate efectivo implicito del pliego (aprox. USD 10-11/h sobre el esfuerzo estimado) esta por debajo del costo interno KLG de USD 13/h, por lo que el proyecto es sub-costo estructural antes de aplicar cualquier margen de partner.
- Las multas contractuales (hasta 10% del monto total del contrato, mas 1 UTM por dia habil de atraso y 2 UTM por evento de indisponibilidad) representan riesgo financiero adicional sobre un contrato que ya opera con margen negativo.
- Baja probabilidad de renovacion rentable: el precedente de precio fijado por la Municipalidad para este alcance dificulta renegociar tarifas al alza en una eventual extension o nueva licitacion.


