# Estimacion interna KLG — subsecretaria-energia-chile

**Fecha:** 2026-08-11
**Modelo comercial detectado:** proyecto
**Moneda original de la licitacion:** UF
**Tipo de cambio usado:** 2026-08-11

> ⚠ **SANITY CHECK PRESUPUESTO FALLADO**
>
> Suma comprometida (2261.77 UF, 179.6%) supera el techo del pliego (1259.00). La formula no cierra — KLG + impuestos + partner (a ratio configurado) excede lo disponible.

## Resumen ejecutivo

Rediseno, migracion desde Drupal 7 (EOL) a WordPress e implementacion del sitio institucional www.energia.gob.cl bajo estandares del Kit Digital de Gobierno de Chile, WCAG 2.1 AA y Ley 21.180. Contempla 18 semanas de desarrollo (Fases 1-4), 6 meses de garantia y una bolsa cerrada de 720 HH para mantencion evolutiva durante los 12 meses contractuales. Presupuesto pliego: 1.259 UF IVA incluido (Convenio Marco 2239-19-LR23, Tramo 2).

## Totales estimados por KLG

| Concepto | Bajo | Alto | Compromiso al partner |
|---|---|---|---|
| Horas hombre | 2532 | 3740 | 2532 |
| Horas con IA | 1725 | 2569 | — |
| USD KLG al partner | $50640.00 | $74800.00 | — |
| Costo interno estimado | $32916.00 | $48620.00 | — |
| Monto en UF | 1135.97 | 1677.93 | — |


## Vigencia

- Meses de desarrollo: **5**
- Meses de garantia tecnica: **6**


## Ahorro por IA (tareas agilizables)

- **Fase 1 - Diagnostico, investigacion UX y planificacion / Diagnostico sitio actual: inventario de contenidos, mapa de secciones, auditoria de accesibilidad WCAG y reporte de funcionamiento**: 25.0% agilizable — IA acelera crawling e inventario automatizado y borrador del informe; auditoria manual sigue humana
- **Fase 1 - Diagnostico, investigacion UX y planificacion / Entrevistas stakeholders, personas, escenarios y tests de usuarios sobre version actual**: 15.0% agilizable — IA ayuda con sintesis de entrevistas y clustering de hallazgos
- **Fase 1 - Diagnostico, investigacion UX y planificacion / Card sorting, tree testing, journey map y conceptualizacion de arquitectura de informacion**: 20.0% agilizable — IA para diagramacion asistida y armado de journey
- **Fase 1 - Diagnostico, investigacion UX y planificacion / Plan de proyecto, Gantt detallado, definicion de KPIs y presentacion cierre de investigacion**: 35.0% agilizable — IA agiliza redaccion de Gantt, minutas y plan de trabajo
- **Fase 1 - Diseno UX/UI y wireframes / Wireframes low-fi de home, secciones principales y CPTs (10-12 vistas)**: 20.0% agilizable — IA acelera bocetos iniciales y variantes; iteracion humana
- **Fase 1 - Diseno UX/UI y wireframes / Diseno visual alto detalle alineado a UI Kit Gobierno Digital de Chile (estilos, componentes, layouts)**: 15.0% agilizable — IA para exploracion de estilos y adaptaciones; validacion humana
- **Fase 1 - Diseno UX/UI y wireframes / Prototipos navegables y test de usuarios de wireframes/diseno**: 10.0% agilizable — Prototipado en Figma; testing sigue humano
- **Fase 1 - Diseno UX/UI y wireframes / Documento ERS/especificacion de requerimientos, guia de estilos y handoff a desarrollo**: 45.0% agilizable — IA redacta specs y documentacion de componentes de forma eficaz
- **Fase 2 - Setup WordPress y tema institucional / Instalacion WordPress LTS + PHP 8.3, MariaDB/MySQL, configuracion multiambiente (dev/QA)**: 40.0% agilizable — IA agiliza scripts de aprovisionamiento y configuraciones estandar
- **Fase 2 - Setup WordPress y tema institucional / Adopcion e integracion del tema base institucional del Kit Digital (Bootstrap 5) + child theme**: 30.0% agilizable — IA acelera adaptaciones de estilos y componentes
- **Fase 2 - Setup WordPress y tema institucional / Configuracion GitLab institucional, CI/CD basico y flujo de despliegue dev-QA-prod**: 45.0% agilizable — Boilerplate CI/CD con IA
- **Fase 2 - Setup WordPress y tema institucional / Recomendaciones de infraestructura AWS auto scaling, CDN, SSL/TLS y documentacion para el area de infra del Ministerio**: 40.0% agilizable — IA para redaccion de guias tecnicas
- **Fase 2 - Custom Post Types, taxonomias y estructura de contenidos / Modelado e implementacion de CPTs: Servicios Online, Noticias, Ruta Energetica, Informacion General, Regiones+SEREMI, Participacion Ciudadana, FAQ, Documentos, Banners, Sitios Relacionados**: 40.0% agilizable — Codigo generable con IA a partir de esquema; ajustes de negocio humano
- **Fase 2 - Custom Post Types, taxonomias y estructura de contenidos / Taxonomias, campos personalizados (ACF), relaciones entre CPTs y roles editoriales**: 45.0% agilizable — ACF y taxonomias son alto boilerplate
- **Fase 2 - Migracion de contenidos Drupal 7 a WordPress / Analisis del modelo de contenido origen (Drupal 7), mapeo campo a campo y estrategia de migracion**: 25.0% agilizable — IA ayuda a inferir mapeos; decisiones humanas
- **Fase 2 - Migracion de contenidos Drupal 7 a WordPress / Scripts de exportacion/importacion (WP-CLI, migradores) con preservacion de URLs, redirects 301 y medios**: 40.0% agilizable — Codigo de migracion muy asistible con IA
- **Fase 2 - Migracion de contenidos Drupal 7 a WordPress / Validacion post-migracion: chequeo de integridad, enlaces, imagenes, correcciones e iteraciones**: 15.0% agilizable — Validacion mayormente humana; scripts de check con IA
- **Fase 2 - Modulos funcionales y frontend / Home: tramites en linea, carruseles, noticias destacadas, redes sociales, ruta energetica, informacion general**: 30.0% agilizable — Componentes UI con IA + Kit Digital
- **Fase 2 - Modulos funcionales y frontend / Seccion Ministerio: autoridades, organigrama interactivo, areas de trabajo, mapa del sector energetico**: 30.0% agilizable — Layouts editoriales asistidos por IA
- **Fase 2 - Modulos funcionales y frontend / Seccion Regiones: 16 regiones con SEREMI y SEC, imagen, contacto, descripcion; navegador interactivo**: 30.0% agilizable — Componente repetido por region
- **Fase 2 - Modulos funcionales y frontend / Noticias: landing con filtros, buscador, galeria multimedia, paginacion**: 35.0% agilizable — Patron conocido en WP
- **Fase 2 - Modulos funcionales y frontend / Buscador avanzado con filtros, FAQ integradas y campo de promocion a buscador**: 25.0% agilizable — Busqueda mejorada con IA para query rewriting; base humana
- **Fase 2 - Modulos funcionales y frontend / Participacion Ciudadana + Documentos con categorizacion y paginacion**: 35.0% agilizable — Patron editorial
- **Fase 2 - Modulos funcionales y frontend / Header global (banner de notificaciones, opciones de accesibilidad, buscador, menu) y Footer global (contacto, redes, banners de Gobierno)**: 40.0% agilizable — Componentes globales con IA
- **Fase 2 - Modulos funcionales y frontend / Intranet: panel WordPress paralelo con autenticacion via cuentas Microsoft del Ministerio (OAuth/SSO Azure AD)**: 20.0% agilizable — SSO Microsoft requiere config custom y coordinacion con TI
- **Fase 2 - Modulos funcionales y frontend / Formularios de contacto y participacion con CAPTCHA, validaciones accesibles**: 45.0% agilizable — Patron conocido
- **Fase 2 - Modulos funcionales y frontend / Paginas de error personalizadas (404, 500) y logs del sistema (>=10.000 registros en BD)**: 45.0% agilizable — Boilerplate
- **Accesibilidad WCAG 2.1 AA (Sello Chile Inclusivo) / Plan de auditoria de accesibilidad y hoja de ruta a WCAG 2.1 AA + criterios WCAG 2.2 pertinentes**: 30.0% agilizable — IA borra plan y checklists
- **Accesibilidad WCAG 2.1 AA (Sello Chile Inclusivo) / Implementacion de HTML semantico, landmarks, roles ARIA, navegacion por teclado, contraste, foco**: 30.0% agilizable — IA acelera correcciones estandar; validacion humana
- **Accesibilidad WCAG 2.1 AA (Sello Chile Inclusivo) / Auditoria con herramientas automaticas (axe, WAVE, Lighthouse) + revision manual con lectores de pantalla (NVDA, JAWS, VoiceOver)**: 10.0% agilizable — Validacion humana obligatoria
- **Accesibilidad WCAG 2.1 AA (Sello Chile Inclusivo) / Correcciones iterativas y preparacion de expediente para postulacion al Sello Chile Inclusivo SENADIS**: 20.0% agilizable — Trabajo iterativo humano
- **SEO, rendimiento y seguridad / Config SEO: URLs amigables, metadatos por contenido, Open Graph, canonicals, sitemap XML, robots.txt, Schema.org (NewsArticle, GovernmentOrganization, Service)**: 45.0% agilizable — Config estandar altamente asistible
- **SEO, rendimiento y seguridad / Optimizacion de rendimiento: PageSpeed >=80 mobile y >=90 desktop, cache (W3TC/WP Rocket), minificacion, WebP, lazy loading, CDN**: 30.0% agilizable — IA sugiere optimizaciones; medicion humana
- **SEO, rendimiento y seguridad / Endurecimiento de seguridad WordPress: proteccion XSS/CSRF/SQLi, CSP, hardening de plugins, auditoria previa al lanzamiento**: 25.0% agilizable — Config asistible; auditoria humana
- **Integraciones y analitica / Integracion con Google Analytics 4 y/o Matomo + dashboard de metricas + informe mensual template**: 45.0% agilizable — Config y templates asistibles
- **Integraciones y analitica / API REST WordPress para exposicion de contenidos a otras plataformas del Estado + feed RSS**: 40.0% agilizable — REST built-in de WP + extensiones
- **Integraciones y analitica / Preparacion para integracion con Notificaciones Electronicas del Estado (2026) y compatibilidad con ClaveUnica (habilitable a futuro)**: 15.0% agilizable — Depende de documentacion oficial; interfaces genericas
- **Integraciones y analitica / Compatibilidad con Medicion de Satisfaccion Usuaria (MESU) de la SGD**: 30.0% agilizable — Integracion menor
- **Fase 3 - QA integral y correcciones / Plan de pruebas funcionales, casos de prueba y ejecucion sobre modulos y CPTs**: 30.0% agilizable — IA para generacion de casos; ejecucion humana
- **Fase 3 - QA integral y correcciones / Pruebas de compatibilidad de navegadores (Chrome/FF/Edge/Safari) y responsive 320-2560px + iOS15/Android10**: 10.0% agilizable — Testing manual multi-dispositivo
- **Fase 3 - QA integral y correcciones / Pruebas de rendimiento (PageSpeed, Core Web Vitals) y correcciones**: 20.0% agilizable — Medicion humana
- **Fase 3 - QA integral y correcciones / Correccion de errores detectados en QA (bug fixing)**: 30.0% agilizable — IA acelera fixes tipicos
- **Fase 4 - Lanzamiento, documentacion y transferencia / Puesta en produccion coordinada con infraestructura del Ministerio (AWS auto scaling), plan de rollback**: 25.0% agilizable — Runbook con IA
- **Fase 4 - Lanzamiento, documentacion y transferencia / Monitoreo post-lanzamiento, correccion de incidencias, marcha blanca**: 20.0% agilizable — Diagnosis humana
- **Fase 4 - Lanzamiento, documentacion y transferencia / Documentacion tecnica completa: arquitectura, base de datos, CPTs, APIs, DRP (aumentada por transferencia de codigo fuente)**: 55.0% agilizable — IA acelera fuertemente documentacion tecnica
- **Fase 4 - Lanzamiento, documentacion y transferencia / Manual de administracion de contenidos WordPress + manual de instalacion actualizado**: 55.0% agilizable — IA + capturas
- **Fase 4 - Lanzamiento, documentacion y transferencia / Capacitacion al equipo editorial y tecnico del Ministerio (sesiones + material) - handover formal por transferencia de codigo fuente + IP**: 30.0% agilizable — Material asistido por IA; sesiones humanas
- **Fase 4 - Lanzamiento, documentacion y transferencia / Entrega de codigo fuente final, repositorio GitLab, tags de version y checklist de traspaso**: 40.0% agilizable — Cierre formal
- **Gestion de proyecto y coordinacion / Jefatura de proyecto: coordinacion con contraparte tecnica del Ministerio, reuniones semanales, gestion de riesgos y control de avance por 18 semanas**: 30.0% agilizable — IA acelera minutas, informes de estado, seguimiento
- **Gestion de proyecto y coordinacion / Presentaciones semanales de avance, minutas y entregables de gestion (informes por fase)**: 55.0% agilizable — IA excelente para redaccion de minutas e informes
- **Mantencion evolutiva (bolsa 720 HH) / Bolsa de mantencion evolutiva de 720 HH: nuevas funcionalidades, ajustes, nuevos CPT, integraciones API, mejoras SEO/UX/accesibilidad/seguridad. Composicion referencial 90% Analista Desarrollador WordPress**: 35.0% agilizable — IA acelera desarrollo iterativo WordPress y CPTs adicionales
- **Mantencion evolutiva (bolsa 720 HH) / Coordinacion, estimacion previa por requerimiento e informe mensual (horas consumidas, disponibles, actividades, riesgos) - 10% Jefe de Proyecto**: 45.0% agilizable — IA redacta informes mensuales y estimaciones
- **Garantia tecnica (6 meses post produccion) / Reserva para atencion de garantia: correccion sin costo de errores de desarrollo, integracion, configuracion y vulnerabilidades atribuibles - SLA critica 8h, alta 24h, media 72h**: 25.0% agilizable — Fix asistido; diagnosis humana


Reduccion total estimada: **807h** (bajo) / **1171h** (alto).

## Sugerencias de precio al partner

Rangos en USD sobre el precio base KLG:

| Margen | USD bajo | USD alto |
|---|---|---|
| +15% | $58236.00 | $86020.00 |
| +20% | $60768.00 | $89760.00 |
| +25% | $63300.00 | $93500.00 |


## Analisis competitivo del precio del pliego

**Modelo:** aplicamos la formula del partner (ratio fijo sobre lo que le paga a KLG). Del techo del pliego se descuentan KLG (horas promedio × rate × TC), impuestos e importe del partner. Lo que sobra es el **margen competitivo** — cuanto podemos bajar el precio de la oferta y seguir cerrando los numeros con la formula pactada.

**Horas KLG (promedio):** 3136 h ≡ **1406.95 UF** al rate KLG × TC vigente.

| Concepto | Valor (UF) | % del total |
|---|---:|---:|
| Total de la licitacion | 1259.00 | 100.0% |
| — KLG (horas promedio × rate) | 1406.95 | 111.8% |
| — Impuestos (20% del total) | 251.80 | 20.0% |
| — Partner (42.9% de KLG) | 603.02 | 47.9% |
| = **Suma comprometida** | **2261.77** | **179.6%** |
| = **Margen competitivo** | **-1002.77** | **-79.6%** |

Sin margen competitivo: la suma KLG + impuestos + partner (179.6%) supera el 100% del techo del pliego. Descartar u obtener descuento del partner.

_TC USD → UF: 0.0224._



## Viabilidad

- **Numerica (rate vs costo):** viable
- **Cualitativa (subagent):** ajustado
  - Razones: Alcance completo (rediseno + migracion Drupal->WP + 720 HH bolsa + garantia 6m) sobre presupuesto de 1.259 UF IVA incluido, con descuento adicional por Tramo 2 del Convenio Marco. El esfuerzo de desarrollo (Fases 1-4 + PM + accesibilidad + integraciones) mas los 720 HH de bolsa y la reserva de garantia dejan margen ajustado. El precio basal debe reservar espacio para el descuento del Convenio Marco antes de calcular rentabilidad.
  - Sugerencias: Priorizar reutilizacion maxima del tema Kit Digital para reducir horas de UI, y ejecutar la Fase 1 con checkpoints firmes para no perder tiempo en Fase 2. Definir upfront el consumo esperado de la bolsa para no sobre-comprometer perfiles seniors. Validar rate implicito post-descuento antes de ofertar.
  

## Supuestos (visibles al partner)

- El hosting AWS (auto scaling) es responsabilidad del Ministerio de Energia; el oferente entrega solo requerimientos y coordinacion.
- Los contenidos y su redaccion son responsabilidad del Ministerio; el oferente propone estructura y mejoras.
- Idioma unico: espanol.
- Se adopta el tema WordPress institucional del Kit Digital de Gobierno como base, reduciendo esfuerzo de diseno base.
- Se utiliza GitLab institucional del Ministerio como control de versiones.
- El proyecto incluye transferencia de codigo fuente + IP al Ministerio al cierre; documentacion y capacitacion dimensionadas en consecuencia (+10-15%).
- Bolsa de mantencion evolutiva de 720 HH consumida bajo aprobacion previa de la contraparte tecnica; el proveedor no garantiza consumo total.
- Equipo minimo con ISO/IEC 27001:2022 vigente durante todo el contrato, experiencia comprobable >= 3 anos en WordPress y experiencia en accesibilidad WCAG y migraciones desde Drupal.
- Integracion con Notificaciones Electronicas del Estado y ClaveUnica se prepara a nivel de compatibilidad; activacion final depende de habilitacion institucional.
- Intranet autentica con cuentas Microsoft del Ministerio (Azure AD/M365) via OAuth.


## Supuestos internos KLG (no compartidos)

- Convenio Marco 2239-19-LR23 Tramo 2 (500-1000 UTM): el precio final al cliente ya viene con descuento por tramo aplicable; el precio basal debe calcularse hacia arriba antes de aplicar descuento.
- Presupuesto pliego 1.259 UF IVA incluido -> el neto disponible para KLG+partner es aprox. 1.058 UF (1.259/1.19). Sanity check contra costo horas.
- La bolsa de 720 HH esta comprimida en el precio unico; internamente su margen es sensible al mix real de consumo.
- Cliente historico opera via partner intermediario que suma 15-25% sobre precio KLG.
- Composicion 90% Analista WP + 10% JP en la bolsa hace que el rate promedio caiga; considerar al armar mix de perfiles.


## Riesgos (visibles al partner)

- Alcance amplio en 18 semanas con Fase 1 (investigacion+diseno) de 7 semanas: cualquier demora en validaciones del Ministerio comprime Fase 2 de desarrollo (7 semanas).
- Migracion desde Drupal 7 con estructura de contenidos heredada puede exponer sorpresas de calidad de datos (medios, taxonomias) que requieran re-trabajo.
- Certificacion informal para Sello Chile Inclusivo requiere iteraciones de accesibilidad manual dificiles de estimar con precision.
- SLA de garantia (8h criticos) exige disponibilidad de equipo durante 6 meses post-produccion.
- Integracion SSO con Microsoft/Azure AD del Ministerio depende de colaboracion oportuna del equipo TI.


## Riesgos internos KLG (no compartidos)

- Riesgo cambiario UF/USD durante 12 meses de vigencia (bolsa y garantia se ejecutan a lo largo del ano).
- Descuento por tramo del Convenio Marco puede achicar margen si no se calcula sobre precio basal ajustado.
- Bolsa de 720 HH puede quedar sub-consumida (Subsecretaria no garantiza uso total) o sobre-demandada con SLA agresivos: impacto ambiguo en margen real.
- Certificacion ISO 27001:2022 debe mantenerse vigente todo el contrato: costo de auditoria de renovacion.
- Garantia 6 meses fuera de la ventana de desarrollo genera costo residual no facturable.


## Transferencia de codigo fuente / IP

> El contrato exige transferencia de código fuente y propiedad intelectual al cliente al finalizar.
>
> **Impacto en estimacion:** mayor esfuerzo de documentacion tecnica, handover formal y capacitacion (~+10-15% en modulos de documentacion y capacitacion).
