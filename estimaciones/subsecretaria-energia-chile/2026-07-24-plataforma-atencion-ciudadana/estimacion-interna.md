# Estimacion interna KLG — subsecretaria-energia-chile

**Fecha:** 2026-07-24
**Modelo comercial detectado:** proyecto
**Moneda original de la licitacion:** UF
**Tipo de cambio usado:** 2026-07-24

> ⚠ **SANITY CHECK PRESUPUESTO FALLADO**
>
> Precio del pliego insuficiente: en el peor caso KLG solo consume 1427.07 UF, dejando -107.07 UF negativos para el partner. Ni siquiera cubre KLG a rate acordado.

## Resumen ejecutivo

Licitacion bajo Convenio Marco Chilecompra 2239-19-LR23 para desarrollar e implementar una Plataforma Integral de Atencion Ciudadana para la Subsecretaria de Energia (Chile), que centraliza portal ciudadano, catalogo de tramites, gestion de requerimientos ciudadanos, solicitudes SAIP (Ley 20.285) y oficios parlamentarios, con modulos transversales de bandejas, notificaciones, reporteria, interoperabilidad (Clave Unica, AD/Entra ID) y seguridad/auditoria. El desarrollo debe entregarse en 120 dias corridos (3 informes hito) con garantia posterior de 6 meses, stack obligatorio .NET/C# + React 18 + SQL Server, y transferencia completa de codigo fuente e IP al cliente via GitLab institucional. El presupuesto tope de 1.650 UF impuestos incluidos resulta ajustado frente a la amplitud del alcance y al equipo minimo obligatorio muy acotado (Jefe de Proyecto, Lider Tecnico, 1 Full Stack Sr y 1 Junior).

## Totales estimados por KLG

| Concepto | Bajo | Alto | Compromiso al partner |
|---|---|---|---|
| Horas hombre | 1950 | 3080 | 1950 |
| Horas con IA | 1494 | 2351 | — |
| USD KLG al partner | $39000.00 | $61600.00 | — |
| Costo interno estimado | $25350.00 | $40040.00 | — |
| Monto en UF | 903.50 | 1427.07 | — |


## Vigencia

- Meses de desarrollo: **4**
- Meses de garantia tecnica: **6**
- Fecha limite del contrato: **2026-12-31**


## Ahorro por IA (tareas agilizables)

- **Levantamiento funcional y tecnico / Coordinacion inicial y definicion de mecanismos de trabajo con contraparte tecnica**: 10.0% agilizable — Reuniones y actas; poco agilizable con IA.
- **Levantamiento funcional y tecnico / Levantamiento funcional de los 3 flujos (requerimientos ciudadanos, SAIP, oficios parlamentarios)**: 15.0% agilizable — Requiere entrevistas y validacion humana con la contraparte; IA solo ayuda a estructurar notas.
- **Levantamiento funcional y tecnico / Levantamiento tecnico y analisis de requerimientos no funcionales**: 20.0% agilizable — Analisis de plataforma actual e integraciones; decisiones arquitectonicas custom.
- **Levantamiento funcional y tecnico / Elaboracion y validacion del Documento de Requerimientos de Software (Informe N1)**: 45.0% agilizable — Redaccion de especificaciones asistida por IA; incluye +12% por exigencia de documentacion tecnica formal para transferencia de codigo.
- **Portal de Atencion Ciudadana / Diseno UX/UI y arquitectura de informacion del portal**: 20.0% agilizable — Diseno centrado en usuario y lenguaje claro requiere criterio humano.
- **Portal de Atencion Ciudadana / Implementacion pagina principal, orientacion ciudadana, canales, horarios y FAQ**: 40.0% agilizable — Componentes React estandar, scaffolding agilizable con IA.
- **Portal de Atencion Ciudadana / Buscador, navegacion y accesibilidad web (DS N1/2015)**: 30.0% agilizable — Patrones de accesibilidad conocidos, pero requiere validacion manual WCAG.
- **Portal de Atencion Ciudadana / Responsividad multi-dispositivo (1920x1080, 768x1024, 375x667)**: 45.0% agilizable — CSS responsivo boilerplate, alta agilizacion con IA.
- **Portal de Atencion Ciudadana / Gestion de contenidos del portal (banners, enlaces, FAQ, publicacion)**: 40.0% agilizable — CRUD de contenidos estandar.
- **Catalogo de Tramites y Servicios / Levantamiento y definicion de categorias, criterios de clasificacion y filtros**: 15.0% agilizable — Depende de insumos institucionales.
- **Catalogo de Tramites y Servicios / Diseno de fichas informativas y estructura del catalogo**: 25.0% agilizable — Diseno de fichas con lenguaje claro.
- **Catalogo de Tramites y Servicios / Implementacion CRUD de catalogo, fichas y redireccionamiento a sistemas asociados**: 45.0% agilizable — CRUD estandar sobre patrones conocidos.
- **Catalogo de Tramites y Servicios / Busqueda, filtrado y categorizacion**: 35.0% agilizable — Filtros combinados, patron reusable.
- **Catalogo de Tramites y Servicios / Administracion y permisos del catalogo para perfiles autorizados**: 35.0% agilizable — CRUD + permisos estandar.
- **Gestion de Requerimientos Ciudadanos / Levantamiento de flujo de consultas, reclamos, sugerencias y felicitaciones (Anexo 6)**: 15.0% agilizable — Analisis de reglas de negocio con la contraparte.
- **Gestion de Requerimientos Ciudadanos / Diseno de formularios digitales, bandejas de gestion y roles UTAC/unidades**: 20.0% agilizable — Requiere validacion con multiples perfiles intervinientes.
- **Gestion de Requerimientos Ciudadanos / Implementacion de formularios digitales con adjuntos (multi-archivo, hasta 20MB)**: 35.0% agilizable — Formularios con validaciones y carga de archivos, parcialmente boilerplate.
- **Gestion de Requerimientos Ciudadanos / Motor de clasificacion, derivacion, estados, plazos e identificador unico**: 15.0% agilizable — Logica de negocio de estados y derivaciones custom, baja agilizacion.
- **Gestion de Requerimientos Ciudadanos / Elaboracion de respuestas + integracion con gestion de conocimiento**: 20.0% agilizable — Integracion con modulo de conocimiento, logica especifica.
- **Gestion SAIP (Ley 20.285) / Levantamiento de flujo SAIP y plazos legales (Anexo 7)**: 15.0% agilizable — Requiere entendimiento normativo especifico.
- **Gestion SAIP (Ley 20.285) / Diseno de formulario con control de plazos y suspension para perfiles determinados**: 20.0% agilizable — Regla de negocio especifica de suspension de plazos.
- **Gestion SAIP (Ley 20.285) / Implementacion del modulo SAIP (recepcion, derivacion, respuesta, cierre)**: 15.0% agilizable — Cumplimiento normativo Ley 20.285, logica de negocio critica.
- **Gestion SAIP (Ley 20.285) / Control de plazos, alertas e identificador unico igual al N de solicitud**: 15.0% agilizable — Calculo de plazos legales con pausas, riesgo de error si se automatiza sin revision.
- **Gestion SAIP (Ley 20.285) / Busqueda/reutilizacion de respuestas historicas y validacion ortografica**: 40.0% agilizable — Busqueda por keywords y sugerencias, buen candidato a IA generativa.
- **Gestion de Oficios Parlamentarios / Levantamiento del flujo de oficios parlamentarios (Anexo 8)**: 15.0% agilizable — Analisis normativo Ley 18.918.
- **Gestion de Oficios Parlamentarios / Diseno de formularios, bandejas y consolidacion de respuestas**: 20.0% agilizable — Multiples unidades colaboradoras, diseno de flujo colaborativo.
- **Gestion de Oficios Parlamentarios / Implementacion del modulo (ingreso, derivacion, consolidacion, cierre)**: 15.0% agilizable — Logica de consolidacion de respuestas multi-unidad.
- **Gestion de Oficios Parlamentarios / Control de plazos, criticidad y trazabilidad del oficio**: 20.0% agilizable — Reglas de criticidad especificas.
- **Seguimiento Ciudadano, Notificaciones y Encuestas / Seguimiento ciudadano (consulta de estado, historial, acuses de recibo)**: 35.0% agilizable — Funcionalidad transversal reusable entre los 3 flujos.
- **Seguimiento Ciudadano, Notificaciones y Encuestas / Notificaciones y alertas automaticas con plantillas configurables**: 35.0% agilizable — Integracion con email transaccional, patron conocido.
- **Seguimiento Ciudadano, Notificaciones y Encuestas / Registro multicanal de atenciones (presencial, telefonico, digital, Oficina de Partes)**: 30.0% agilizable — CRUD con asociacion a casos existentes.
- **Seguimiento Ciudadano, Notificaciones y Encuestas / Encuestas de satisfaccion, mantenedor configurable y tablero de resultados**: 35.0% agilizable — Mantenedor CRUD + dashboard de resultados.
- **Gestion Documental, Bandejas y Parametrizacion de Flujos / Expediente electronico y repositorio documental por caso/solicitud/oficio**: 20.0% agilizable — Modelo de datos complejo con historial documental.
- **Gestion Documental, Bandejas y Parametrizacion de Flujos / Bandejas de trabajo, asignacion multiple y derivaciones internas**: 20.0% agilizable — Logica de asignacion y reasignacion custom.
- **Gestion Documental, Bandejas y Parametrizacion de Flujos / Motor de parametrizacion de flujos (estados, formularios, reglas sin tocar codigo)**: 10.0% agilizable — Motor de configuracion generico, decision arquitectonica de alto impacto.
- **Gestion Documental, Bandejas y Parametrizacion de Flujos / Auditoria de cambios en configuraciones y parametros**: 40.0% agilizable — Bitacora de auditoria, patron estandar.
- **Administracion de Usuarios, Seguridad y Auditoria / Gestion de usuarios, perfiles, roles y permisos**: 30.0% agilizable — RBAC estandar sobre patrones conocidos.
- **Administracion de Usuarios, Seguridad y Auditoria / Autenticacion e integracion con Clave Unica y AD/LDAP/Entra ID**: 15.0% agilizable — Integracion con proveedor gubernamental, documentacion variable.
- **Administracion de Usuarios, Seguridad y Auditoria / Auditoria y trazabilidad de acciones (usuario, fecha, modulo, accion)**: 40.0% agilizable — Bitacora de transacciones, patron reusable.
- **Administracion de Usuarios, Seguridad y Auditoria / Seguridad de la informacion (encriptacion, SSL, timeout sesion, OWASP)**: 20.0% agilizable — Requiere revision de seguridad experta.
- **Reporteria, Interoperabilidad y Gestion de Conocimiento / Dashboards e indicadores operacionales (historico y tiempo real)**: 30.0% agilizable — Widgets de dashboard sobre libreria de graficos conocida.
- **Reporteria, Interoperabilidad y Gestion de Conocimiento / Exportacion de reportes (CSV/XLSX/PDF)**: 45.0% agilizable — Exportacion estandar, alta agilizacion.
- **Reporteria, Interoperabilidad y Gestion de Conocimiento / Interoperabilidad via APIs, AD/Entra ID, Clave Unica y correo institucional**: 15.0% agilizable — Integraciones custom con sistemas de terceros.
- **Reporteria, Interoperabilidad y Gestion de Conocimiento / Arquitectura extensible para integracion futura de asistentes de IA via API**: 15.0% agilizable — Decision arquitectonica de extensibilidad, no implementacion de IA en si.
- **Reporteria, Interoperabilidad y Gestion de Conocimiento / Base de conocimiento (busqueda y reutilizacion de respuestas historicas)**: 40.0% agilizable — Motor de busqueda por palabras clave, patron conocido.
- **QA, Pruebas Integrales y Puesta en Marcha / Pruebas funcionales e integracion entre todos los modulos de la plataforma**: 10.0% agilizable — Validacion exploratoria manual predominante.
- **QA, Pruebas Integrales y Puesta en Marcha / Pruebas de seguridad y control de accesos**: 5.0% agilizable — Pruebas de seguridad requieren criterio experto.
- **QA, Pruebas Integrales y Puesta en Marcha / Pruebas unitarias y de integracion automatizadas (cobertura minima 80%)**: 55.0% agilizable — Generacion de tests unitarios repetitivos, alta agilizacion con IA.
- **QA, Pruebas Integrales y Puesta en Marcha / Correcciones y ajustes derivados de observaciones/incidencias**: 25.0% agilizable — Fixes variados, parcialmente acelerables.
- **QA, Pruebas Integrales y Puesta en Marcha / Validacion final y puesta en marcha en ambiente productivo**: 10.0% agilizable — Despliegue productivo con checklist, requiere supervision humana.
- **Documentacion, Capacitacion y Transferencia de Codigo Fuente / Documentacion funcional y tecnica (flujos, formularios, reglas de negocio)**: 55.0% agilizable — Redaccion asistida por IA; incluye +12% por exigencia de transferencia de codigo fuente e IP al cliente.
- **Documentacion, Capacitacion y Transferencia de Codigo Fuente / Manuales tecnicos y de usuario, guias de instalacion/despliegue/rollback**: 55.0% agilizable — Documentacion estructurada, incluye +12% por handover formal exigido en el pliego.
- **Documentacion, Capacitacion y Transferencia de Codigo Fuente / Documentacion de APIs (Swagger/OpenAPI) y entrega de codigo fuente en GitLab institucional**: 50.0% agilizable — Generacion automatica de specs OpenAPI; incluye +12% por preparacion formal de repositorio para transferencia de IP.
- **Documentacion, Capacitacion y Transferencia de Codigo Fuente / Capacitacion y sesiones de transferencia de conocimiento al equipo tecnico del cliente**: 10.0% agilizable — Sesiones presenciales/remotas de capacitacion, incluye +12% por exigencia explicita de handover en el pliego.
- **Soporte y Garantia Post-Produccion (6 meses) / Soporte tecnico correctivo 10x5 (L-V 8:00-20:00) durante 6 meses de garantia**: 10.0% agilizable — Resolucion de incidentes reportados, requiere criterio humano caso a caso.
- **Soporte y Garantia Post-Produccion (6 meses) / Monitoreo, respaldo y mecanismos de continuidad operacional**: 25.0% agilizable — Configuracion de monitoreo/backup, parcialmente estandarizable.
- **Soporte y Garantia Post-Produccion (6 meses) / Gestion de incidencias, matriz de criticidad y SLA con la contraparte**: 20.0% agilizable — Coordinacion y reporting durante garantia.
- **Infraestructura y DevOps / Ambientes diferenciados dev/qa/prod, contenedores Docker y CI/CD**: 35.0% agilizable — Pipelines y ambientes con patrones conocidos.
- **Infraestructura y DevOps / Arquitectura de microservicios/APIs RESTful y estandares de despliegue**: 15.0% agilizable — Decision arquitectonica de fondo.
- **Infraestructura y DevOps / Hardening de infraestructura (SSL, gestion de secretos, encriptacion en transito)**: 20.0% agilizable — Configuracion de seguridad de infraestructura.
- **PM y Coordinacion Transversal / Gestion integral del proyecto, reuniones semanales, seguimiento de hitos y elaboracion de los 3 informes contractuales**: 15.0% agilizable — Coordinacion humana con contraparte tecnica, reporting formal ante Oficina de Partes.


Reduccion total estimada: **456h** (bajo) / **729h** (alto).

## Sugerencias de precio al partner

Rangos en USD sobre el precio base KLG:

| Margen | USD bajo | USD alto |
|---|---|---|
| +15% | $44850.00 | $70840.00 |
| +20% | $46800.00 | $73920.00 |
| +25% | $48750.00 | $77000.00 |


## Descomposicion residual del precio del pliego

Modelo: el partner NO reserva un % fijo. Su margen es residual = precio del pliego − impuestos − costo de KLG al rate acordado. Si el residual queda muy alto, la competencia probablemente baje el precio y KLG pierde la licitacion. Si queda muy bajo, el partner no acepta.

**Estimacion de desarrollo KLG:** 1950 h – 3080 h equivalente a **903.50 – 1427.07 UF** al rate KLG × TC vigente. Compromiso propuesto: **1950 h ≡ 903.50 UF**.

| Concepto | Valor (UF) | % del total |
|---|---:|---:|
| Precio total del pliego | 1650.00 | 100% |
| — Impuestos estimados (20%) | 330.00 | 20% |
| = Neto disponible (KLG + partner) | 1320.00 | 80% |
| — KLG (rango horas × rate) | 903.50 – 1427.07 | 54.8% – 86.5% |
| = **Partner residual** | **-107.07 – 416.50** | **-6.5% – 25.2%** |

**Semaforo del partner residual:** `MIXTO`

Partner residual variable (-6.5% – 25.2%). Cruza el rango ideal (15%–30%). Depende del escenario real de horas.

_TC USD → UF: 0.0232._



## Viabilidad

- **Numerica (rate vs costo):** viable
- **Cualitativa (subagent):** ajustado
  - Razones: El alcance funcional es muy amplio (16 modulos/objetivos especificos, multiples integraciones con Clave Unica y AD/Entra ID, cobertura de tests del 80%, accesibilidad web, auditoria completa) para un plazo de desarrollo de solo 120 dias corridos y un equipo minimo obligatorio muy acotado (2 desarrolladores efectivos mas PM y Lider Tecnico). El rango estimado (~1.936-3.056 horas) es viable en su extremo bajo pero queda ajustado en el extremo alto frente al presupuesto tope de 1.650 UF, una vez aplicado el descuento de tramo del Convenio Marco y el margen del partner.
  - Sugerencias: Priorizar en el segundo entregable los modulos core (portal, requerimientos ciudadanos, SAIP, oficios parlamentarios, seguridad/auditoria) y negociar alcance incremental para reporteria avanzada, encuestas y gestion de conocimiento. Validar con el partner la disponibilidad real de horas del Jefe de Proyecto y Lider Tecnico, dado que estan topeados a un maximo de reemplazos durante toda la vigencia del contrato.
  

## Supuestos (visibles al partner)

- El equipo minimo obligatorio incluye Jefe de Proyecto, Lider Tecnico, Desarrollador Full Stack (.NET/React) y Desarrollador Junior, sin reemplazos libres durante la vigencia del contrato.
- Stack tecnologico obligatorio: backend .NET (ultima LTS) en C#, frontend React 18+, base de datos SQL Server 2019+, arquitectura de microservicios/APIs REST y contenedores Docker.
- El pliego exige transferencia completa de codigo fuente y propiedad intelectual a la Subsecretaria al finalizar, con entrega progresiva en el repositorio institucional GitLab (gitlab.minenergia.cl), incluyendo guias de instalacion, despliegue y rollback -- esto incrementa las horas de documentacion tecnica y handover formal.
- Garantia minima de 6 meses posteriores a la puesta en produccion, con soporte correctivo 10x5 (lunes a viernes 8:00-20:00) sin costo adicional; su omision invalida la oferta.
- Se requiere integracion obligatoria con Clave Unica del Gobierno de Chile, y opcionalmente con Active Directory/Entra ID.
- Cobertura minima de pruebas automatizadas (unitarias + integracion) del 80% del codigo.
- Se exige accesibilidad web conforme al Decreto Supremo N1/2015 y diseno responsivo validado en 3 resoluciones (1920x1080, 768x1024, 375x667).
- Precio ofertado bajo Convenio Marco 2239-19-LR23 (Tramo 2, 500-1000 UTM), sujeto a descuento por tramo segun tabla vigente de Chilecompra.


## Supuestos internos KLG (no compartidos)

- Se asume que KLG participa como subcontratista tecnico del partner adjudicado del Convenio Marco; no hay interaccion directa con Chilecompra ni firma de la orden de compra.
- El monto de 1.650 UF ya corresponde al presupuesto tope publicado; se debe descontar el porcentaje de descuento por Tramo 2 exigido por el Convenio Marco antes de calcular el margen neto de KLG.
- Se utiliza el tipo de cambio UF-CLP-USD vigente al dia de la cotizacion (UF ~40.844,79 CLP); existe riesgo cambiario si la orden de compra se emite semanas o meses despues.
- Distribucion mental del esfuerzo estimado: ~55% desarrollo backend/frontend, ~15% QA, ~10% PM/coordinacion, ~10% documentacion/handover y ~10% soporte de garantia.
- Se asume que el Desarrollador Junior exigido por el pliego opera a rendimiento efectivo reducido (~0.5 FTE) durante el primer mes de onboarding, absorbido internamente sin comunicarlo al partner.


## Riesgos (visibles al partner)

- El presupuesto maximo de 1.650 UF impuestos incluidos puede resultar ajustado frente a la amplitud del alcance (16 modulos funcionales, multiples integraciones, 80% de cobertura de tests) en un plazo de desarrollo de solo 120 dias corridos.
- El pliego admite un maximo de 4 iteraciones de correccion por informe; superado ese limite se considera incumplimiento grave, con exposicion a sanciones contractuales.
- Alta dependencia de que la Subsecretaria entregue oportunamente accesos al sistema actual, documentacion tecnica y estructura de base de datos para no atrasar el levantamiento (Objetivo Especifico N1).
- Los flujogramas de referencia (Anexos N6, N7 y N8) son referenciales y podrian ajustarse durante el levantamiento, generando retrabajo de diseno y desarrollo ya avanzado.


## Riesgos internos KLG (no compartidos)

- Margen operativo ajustado: con el presupuesto tope (1.650 UF, aprox. USD 71k al cliente final antes del descuento de tramo del Convenio Marco) y un equipo minimo obligatorio de 4 personas fijas sin flexibilidad de reemplazo, el costo de oportunidad de KLG es alto si el proyecto se extiende mas alla de los 4 meses previstos.
- Baja expectativa de renovacion: la garantia post-produccion es acotada a 6 meses sin bolsa de horas contractual clara para mantencion posterior, por lo que no hay continuidad de ingresos asegurada tras el cierre del contrato.
- El soporte 10x5 con escalamiento fuera de horario para incidentes criticos puede requerir guardia informal de un tecnico senior que no esta explicitamente presupuestada en las horas de garantia.
- El reemplazo de integrantes del equipo esta muy limitado contractualmente (Jefe de Proyecto: 1 vez; resto: maximo 2 reemplazos en total), lo que reduce la flexibilidad de KLG para rotar recursos entre proyectos durante la vigencia del contrato.


## Transferencia de codigo fuente / IP

> El contrato exige transferencia de código fuente y propiedad intelectual al cliente al finalizar.
>
> **Impacto en estimacion:** mayor esfuerzo de documentacion tecnica, handover formal y capacitacion (~+10-15% en modulos de documentacion y capacitacion).
