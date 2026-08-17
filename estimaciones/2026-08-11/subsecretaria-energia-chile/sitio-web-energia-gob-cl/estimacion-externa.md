# Estimacion — subsecretaria-energia-chile

**Fecha:** 2026-08-11

## Resumen

Rediseno, migracion desde Drupal 7 (EOL) a WordPress e implementacion del sitio institucional www.energia.gob.cl bajo estandares del Kit Digital de Gobierno de Chile, WCAG 2.1 AA y Ley 21.180. Contempla 18 semanas de desarrollo (Fases 1-4), 6 meses de garantia y una bolsa cerrada de 720 HH para mantencion evolutiva durante los 12 meses contractuales. Presupuesto pliego: 1.259 UF IVA incluido (Convenio Marco 2239-19-LR23, Tramo 2).

## Compromiso de esfuerzo por modulo



| Modulo | Horas | Perfiles asignados |
|--------|-------|--------------------|
| Fase 1 - Diagnostico, investigacion UX y planificacion | 164 | ux, pm |
| Fase 1 - Diseno UX/UI y wireframes | 210 | ux |
| Fase 2 - Setup WordPress y tema institucional | 140 | devops, frontend-sr |
| Fase 2 - Custom Post Types, taxonomias y estructura de contenidos | 144 | backend-sr, backend-ssr |
| Fase 2 - Migracion de contenidos Drupal 7 a WordPress | 164 | backend-sr, qa |
| Fase 2 - Modulos funcionales y frontend | 420 | frontend-sr, frontend-ssr, fullstack-ssr, backend-sr, backend-ssr |
| Accesibilidad WCAG 2.1 AA (Sello Chile Inclusivo) | 192 | qa, frontend-sr |
| SEO, rendimiento y seguridad | 140 | backend-ssr, frontend-sr, backend-sr |
| Integraciones y analitica | 104 | fullstack-ssr, backend-ssr, backend-sr |
| Fase 3 - QA integral y correcciones | 180 | qa, fullstack-ssr |
| Fase 4 - Lanzamiento, documentacion y transferencia | 216 | devops, fullstack-ssr, fullstack-sr |
| Gestion de proyecto y coordinacion | 222 | pm |
| Mantencion evolutiva (bolsa 720 HH) | 720 | backend-ssr, pm |
| Garantia tecnica (6 meses post produccion) | 120 | fullstack-ssr |
| **Total** | **3136** | |

## Alcance por modulo


### Fase 1 - Diagnostico, investigacion UX y planificacion

- Diagnostico sitio actual: inventario de contenidos, mapa de secciones, auditoria de accesibilidad WCAG y reporte de funcionamiento
- Entrevistas stakeholders, personas, escenarios y tests de usuarios sobre version actual
- Card sorting, tree testing, journey map y conceptualizacion de arquitectura de informacion
- Plan de proyecto, Gantt detallado, definicion de KPIs y presentacion cierre de investigacion


### Fase 1 - Diseno UX/UI y wireframes

- Wireframes low-fi de home, secciones principales y CPTs (10-12 vistas)
- Diseno visual alto detalle alineado a UI Kit Gobierno Digital de Chile (estilos, componentes, layouts)
- Prototipos navegables y test de usuarios de wireframes/diseno
- Documento ERS/especificacion de requerimientos, guia de estilos y handoff a desarrollo


### Fase 2 - Setup WordPress y tema institucional

- Instalacion WordPress LTS + PHP 8.3, MariaDB/MySQL, configuracion multiambiente (dev/QA)
- Adopcion e integracion del tema base institucional del Kit Digital (Bootstrap 5) + child theme
- Configuracion GitLab institucional, CI/CD basico y flujo de despliegue dev-QA-prod
- Recomendaciones de infraestructura AWS auto scaling, CDN, SSL/TLS y documentacion para el area de infra del Ministerio


### Fase 2 - Custom Post Types, taxonomias y estructura de contenidos

- Modelado e implementacion de CPTs: Servicios Online, Noticias, Ruta Energetica, Informacion General, Regiones+SEREMI, Participacion Ciudadana, FAQ, Documentos, Banners, Sitios Relacionados
- Taxonomias, campos personalizados (ACF), relaciones entre CPTs y roles editoriales


### Fase 2 - Migracion de contenidos Drupal 7 a WordPress

- Analisis del modelo de contenido origen (Drupal 7), mapeo campo a campo y estrategia de migracion
- Scripts de exportacion/importacion (WP-CLI, migradores) con preservacion de URLs, redirects 301 y medios
- Validacion post-migracion: chequeo de integridad, enlaces, imagenes, correcciones e iteraciones


### Fase 2 - Modulos funcionales y frontend

- Home: tramites en linea, carruseles, noticias destacadas, redes sociales, ruta energetica, informacion general
- Seccion Ministerio: autoridades, organigrama interactivo, areas de trabajo, mapa del sector energetico
- Seccion Regiones: 16 regiones con SEREMI y SEC, imagen, contacto, descripcion; navegador interactivo
- Noticias: landing con filtros, buscador, galeria multimedia, paginacion
- Buscador avanzado con filtros, FAQ integradas y campo de promocion a buscador
- Participacion Ciudadana + Documentos con categorizacion y paginacion
- Header global (banner de notificaciones, opciones de accesibilidad, buscador, menu) y Footer global (contacto, redes, banners de Gobierno)
- Intranet: panel WordPress paralelo con autenticacion via cuentas Microsoft del Ministerio (OAuth/SSO Azure AD)
- Formularios de contacto y participacion con CAPTCHA, validaciones accesibles
- Paginas de error personalizadas (404, 500) y logs del sistema (>=10.000 registros en BD)


### Accesibilidad WCAG 2.1 AA (Sello Chile Inclusivo)

- Plan de auditoria de accesibilidad y hoja de ruta a WCAG 2.1 AA + criterios WCAG 2.2 pertinentes
- Implementacion de HTML semantico, landmarks, roles ARIA, navegacion por teclado, contraste, foco
- Auditoria con herramientas automaticas (axe, WAVE, Lighthouse) + revision manual con lectores de pantalla (NVDA, JAWS, VoiceOver)
- Correcciones iterativas y preparacion de expediente para postulacion al Sello Chile Inclusivo SENADIS


### SEO, rendimiento y seguridad

- Config SEO: URLs amigables, metadatos por contenido, Open Graph, canonicals, sitemap XML, robots.txt, Schema.org (NewsArticle, GovernmentOrganization, Service)
- Optimizacion de rendimiento: PageSpeed >=80 mobile y >=90 desktop, cache (W3TC/WP Rocket), minificacion, WebP, lazy loading, CDN
- Endurecimiento de seguridad WordPress: proteccion XSS/CSRF/SQLi, CSP, hardening de plugins, auditoria previa al lanzamiento


### Integraciones y analitica

- Integracion con Google Analytics 4 y/o Matomo + dashboard de metricas + informe mensual template
- API REST WordPress para exposicion de contenidos a otras plataformas del Estado + feed RSS
- Preparacion para integracion con Notificaciones Electronicas del Estado (2026) y compatibilidad con ClaveUnica (habilitable a futuro)
- Compatibilidad con Medicion de Satisfaccion Usuaria (MESU) de la SGD


### Fase 3 - QA integral y correcciones

- Plan de pruebas funcionales, casos de prueba y ejecucion sobre modulos y CPTs
- Pruebas de compatibilidad de navegadores (Chrome/FF/Edge/Safari) y responsive 320-2560px + iOS15/Android10
- Pruebas de rendimiento (PageSpeed, Core Web Vitals) y correcciones
- Correccion de errores detectados en QA (bug fixing)


### Fase 4 - Lanzamiento, documentacion y transferencia

- Puesta en produccion coordinada con infraestructura del Ministerio (AWS auto scaling), plan de rollback
- Monitoreo post-lanzamiento, correccion de incidencias, marcha blanca
- Documentacion tecnica completa: arquitectura, base de datos, CPTs, APIs, DRP (aumentada por transferencia de codigo fuente)
- Manual de administracion de contenidos WordPress + manual de instalacion actualizado
- Capacitacion al equipo editorial y tecnico del Ministerio (sesiones + material) - handover formal por transferencia de codigo fuente + IP
- Entrega de codigo fuente final, repositorio GitLab, tags de version y checklist de traspaso


### Gestion de proyecto y coordinacion

- Jefatura de proyecto: coordinacion con contraparte tecnica del Ministerio, reuniones semanales, gestion de riesgos y control de avance por 18 semanas
- Presentaciones semanales de avance, minutas y entregables de gestion (informes por fase)


### Mantencion evolutiva (bolsa 720 HH)

- Bolsa de mantencion evolutiva de 720 HH: nuevas funcionalidades, ajustes, nuevos CPT, integraciones API, mejoras SEO/UX/accesibilidad/seguridad. Composicion referencial 90% Analista Desarrollador WordPress
- Coordinacion, estimacion previa por requerimiento e informe mensual (horas consumidas, disponibles, actividades, riesgos) - 10% Jefe de Proyecto


### Garantia tecnica (6 meses post produccion)

- Reserva para atencion de garantia: correccion sin costo de errores de desarrollo, integracion, configuracion y vulnerabilidades atribuibles - SLA critica 8h, alta 24h, media 72h



## Supuestos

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


## Riesgos

- Alcance amplio en 18 semanas con Fase 1 (investigacion+diseno) de 7 semanas: cualquier demora en validaciones del Ministerio comprime Fase 2 de desarrollo (7 semanas).
- Migracion desde Drupal 7 con estructura de contenidos heredada puede exponer sorpresas de calidad de datos (medios, taxonomias) que requieran re-trabajo.
- Certificacion informal para Sello Chile Inclusivo requiere iteraciones de accesibilidad manual dificiles de estimar con precision.
- SLA de garantia (8h criticos) exige disponibilidad de equipo durante 6 meses post-produccion.
- Integracion SSO con Microsoft/Azure AD del Ministerio depende de colaboracion oportuna del equipo TI.
