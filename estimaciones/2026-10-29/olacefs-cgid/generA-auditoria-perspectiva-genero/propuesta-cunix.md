# CUNIX

## Desarrollo de Software

### PROPUESTA COMERCIAL

### Gener.A — Sistema de Auditoría de Perspectiva de Género

### Octubre 2026

### Versión 3.0 | Confidencial

---

## 1. Introducción

[Espacio reservado para carta de presentación de CUNIX — a completar por el equipo.]

---

## 2. Entendimiento del proyecto

Gener.A es una herramienta metodológica digital diseñada para auditar instituciones y políticas públicas con perspectiva de género en el ámbito de las Entidades Fiscalizadoras Superiores. El sistema permite a los auditores configurar y completar formularios estandarizados basados en los índices metodológicos de OLACEFS/CGID, obtener resultados automáticos con puntajes y niveles de implementación, versionar metodológicamente los cálculos y publicar reportes validados.

La plataforma contempla tres índices de auditoría:

- **IMPGAI Argentina** — Índice de Medición de la Perspectiva de Género en el Ámbito Institucional a nivel Argentina
- **IMPGAI Regional** — Índice de Medición de la Perspectiva de Género en el Ámbito Institucional a nivel Regional
- **IMPGPP** — Índice de Medición de la Perspectiva de Género en las Políticas Públicas

El sistema contará con tres perfiles de usuario diferenciados: **Admin CGID**, **Responsable EFS** y **Auditor de la EF**. La solución se desarrollará como una única aplicación web que integra el panel público de resultados y el sistema privado de carga y gestión de reportes.

Esta propuesta incorpora los nuevos requerimientos del TDR 01/OLACEFS/SE/CGID/2026: versionado metodológico con resultados históricos inalterables, autorregistro de agentes EF con aprobación por mail institucional, bitácora de actividad exportable y prueba piloto formal como producto entregable.

---

## 3. Alcance del proyecto

El presente desarrollo contempla los siguientes módulos:

### Relevamiento y arquitectura

- Kickoff y revisión metodológica con contraparte técnica (AGN Argentina)
- Modelado de base de datos y matriz de permisos (CGID / Responsable EFS / Auditor EF)
- Setup de repositorios, CI/CD y ambientes separados **preprod + prod**

### M1 — Autenticación y gestión de usuarios

- Login con correo electrónico y contraseña
- Recupero de contraseña por email
- Panel del Admin CGID para crear, editar y desactivar usuarios
- Asignación de perfil (Admin CGID / Responsable EFS / Auditor de la EF) y EF específica por usuario
- **Autorregistro de agentes de EF** con aprobación por mail institucional del Admin CGID
- Hardening básico (hashing, rate limit, sesión)
- Límite de 2 usuarios activos por proyecto, segregación de datos por EF

### M2 — Configuración y creación de reportes

- Formulario de configuración: País, EFS, Institución Auditada, Nombre del Proyecto, Período (todos texto libre)
- Selección de índice con 5 opciones cerradas: IMPGAI Argentina, IMPGAI Regional, IMPGAI AR + IMPGPP, IMPGAI Regional + IMPGPP, IMPGPP
- Selección de modalidad condicionada: Auditoría pura (100 % de dimensiones) o por dimensión (1 a 4 dimensiones)
- Múltiples reportes en curso simultáneamente por auditor

### M3 — Formulario de auditoría

- Formulario dinámico según índice y modalidad seleccionados
- Estructura jerárquica: Dimensión → Subdimensión → Indicador
- Opciones de respuesta con puntaje automático: No implementado, En formación, En desarrollo, Optimizado, No aplica
- Cálculo en tiempo real de puntaje por indicador, subdimensión y dimensión
- Advertencia automática cuando los indicadores "No aplica" superan el umbral de la dimensión
- **Versionado metodológico**: cada reporte queda vinculado a la versión de la metodología con la que se calculó; los resultados históricos permanecen inalterables aunque la metodología se actualice posteriormente
- **Simulación / vista preliminar** diferenciada del reporte final aprobado
- Observaciones por indicador (hasta 150 caracteres) y justificación de aplicabilidad
- Guardado de progreso retomable en múltiples sesiones

### M4 — Resultados y exportación

- Pantalla de resultados con puntaje global, nivel de implementación y desglose por dimensión
- Descarga en **PDF** con estilos consistentes a la plataforma y **metadata obligatoria** (fecha, usuario, ID de auditoría, versiones metodológicas)
- Descarga en **Excel** con desglose por eje / nivel / dimensión / subdimensión / indicador y observaciones
- Acción de envío del reporte para iniciar el flujo de validación
- **Bitácora de actividad exportable**: registro de acciones por usuario, fecha, objeto y acción, con filtros y export a Excel

### M5 — Guías, contenidos y panel público

- CMS para publicación de guías metodológicas (título, descripción, versión, fecha, archivo)
- Secciones institucionales: Acerca de Gener.A, FAQ, Novedades
- **Panel público de resultados**: estadísticas agregadas, filtros por EF/período/índice, descarga de reportes validados
- Circuito de validación para exclusión de borradores u observaciones internas en la publicación

### M6 — Prueba piloto formal

Entregable formal del Producto 5 del TDR, que reemplaza el UAT libre del cliente con una prueba acotada en ambiente preprod:

- Pruebas de seguridad (OWASP Top 10 básico, controles de acceso, inyección)
- Pruebas de accesibilidad (WCAG 2.1 AA básico) y compatibilidad cross-browser
- Pruebas de carga / rendimiento básicas
- Validación de respaldo y restauración
- Ajustes derivados del piloto y pase a producción

### Qué NO incluye este alcance

- Infraestructura y hosting (a cargo del cliente en su proveedor cloud)
- Contenido de los índices y matrices de indicadores (provistos por el cliente)
- Documentos PDF de Guías Metodológicas y Criterios (provistos por el cliente)
- Soporte y mantenimiento post-garantía — **cotizado como línea separada** (ver sección 9)

---

## 4. Solución técnica propuesta

CUNIX propone una única aplicación web que integra el panel público y el sistema privado de auditoría, con backend desacoplado y base de datos relacional versionada metodológicamente.

| Capa | Tecnología | Justificación |
|---|---|---|
| Frontend | React / Next.js | Renderizado híbrido, SEO para el panel público, componentes reutilizables |
| UI Components | Bootstrap / Material UI | Agiliza el desarrollo del sistema interno |
| Backend | Node.js / NestJS | API REST escalable, integración con TypeScript |
| Base de datos | PostgreSQL | Relacional, robusto para estructura jerárquica de índices y versionado |
| Autenticación | JWT con refresh tokens | Estándar, seguro, compatible con múltiples perfiles |
| Generación PDF | Puppeteer | Renderiza el PDF con los mismos estilos de la web |
| Generación Excel | ExcelJS | Flexible para desglose detallado y bitácora exportable |
| Emails | SendGrid | Notificaciones transaccionales (recupero y autorregistro) |
| Infraestructura | Docker | Containerizado para deploy en cualquier proveedor cloud |

Stack basado 100 % en software libre, sin licencias restrictivas.

---

## 5. Metodología de trabajo

El proyecto se desarrollará bajo una metodología ágil con sprints de 10 días hábiles (2 semanas calendario), alineada con los sprints virtuales cada 15 días que establece el TDR. La dinámica contempla:

- Sprint planning al inicio de cada ciclo para definir objetivos y tareas
- Reunión semanal de avance con la contraparte técnica (AGN Argentina) para demo de funcionalidades completadas
- Retrospectiva interna al cierre de cada sprint
- Entrega de builds incrementales para validación temprana
- Canal de comunicación directo para consultas y decisiones urgentes

Al finalizar el desarrollo se ejecutará la **Prueba piloto formal** (Producto 5 del TDR) como entregable propio, con una matriz de casos de prueba acordada con el cliente. Los issues detectados durante este período serán resueltos sin costo adicional. Todo requerimiento o cambio que surja posterior al cierre del piloto será cotizado de forma separada.

---

## 6. Equipo de trabajo

| Perfil | Rol en el proyecto |
|---|---|
| Project Manager | Coordinación general, seguimiento de tiempos, comunicación con la contraparte técnica y gestión de riesgos |
| UX/UI Designer | Diseño del panel público, supervisión de consistencia visual del sistema interno |
| Backend Developer | Arquitectura, API REST, lógica de negocio, motor de cálculo, versionado metodológico, generación de PDF/Excel y autenticación |
| Frontend Developer | Implementación de todas las pantallas y flujos del sistema |
| QA Engineer | Testing funcional, casos borde, pruebas de regresión, prueba piloto formal y validación de exportaciones |

---

## 7. Timeline

El proyecto tiene como plazo de ejecución **60 días corridos** desde la firma del contrato, alineado con el requerimiento del TDR. Con inicio inmediato, el timeline estimado es el siguiente:

| Fase | Inicio | Fin | Descripción |
|---|---|---|---|
| Relevamiento y arquitectura | Semana 1 | Semana 2 | Kickoff, revisión metodológica, modelado de base de datos, setup de ambientes |
| M1 — Autenticación | Semana 2 | Semana 3 | Login, perfiles, gestión de usuarios y autorregistro |
| M2 — Configuración reportes | Semana 3 | Semana 4 | Formulario de configuración e índices |
| M3 — Formulario de auditoría | Semana 3 | Semana 6 | Formulario dinámico, puntajes, **versionado metodológico** |
| M4 — Resultados y exportación | Semana 5 | Semana 7 | Pantalla de resultados, PDF, Excel y bitácora |
| M5 — Guías y panel público | Semana 6 | Semana 7 | CMS, guías metodológicas, resultados públicos |
| M6 — Prueba piloto formal | Semana 7 | Semana 8 | Pruebas de seguridad, accesibilidad, carga y backup |
| Pase a producción | Semana 8 | Semana 9 | Deploy en ambiente productivo del cliente |

---

## 8. Inversión

La inversión se presenta como precio cerrado por módulo. Cada módulo incluye el desglose de dedicación por perfil para mayor transparencia del esfuerzo involucrado.

### Relevamiento y arquitectura

| Etapa / Tarea | PM | UX/UI | Backend | Frontend | QA | Precio |
|---|---:|---:|---:|---:|---:|---:|
| Relevamiento y definición funcional | 12 | — | 8 | 8 | — | |
| Arquitectura, modelado de base de datos y setup de ambientes | — | — | 8 | — | — | |
| **Total del módulo** | | | | | | **USD 720** |

### M1 — Autenticación y gestión de usuarios

| Etapa / Tarea | PM | UX/UI | Backend | Frontend | QA | Precio |
|---|---:|---:|---:|---:|---:|---:|
| Login, recupero de contraseña, JWT y hardening | — | — | 10 | 6 | 2 | |
| Panel de gestión de usuarios y autorregistro con aprobación por mail | — | — | 4 | 4 | 2 | |
| **Total del módulo** | | | | | | **USD 560** |

### M2 — Configuración y creación de reportes

| Etapa / Tarea | PM | UX/UI | Backend | Frontend | QA | Precio |
|---|---:|---:|---:|---:|---:|---:|
| Formulario de configuración del análisis | — | — | 6 | 6 | 2 | |
| Selección de índice, modalidad y dimensiones | — | — | 6 | 6 | 2 | |
| **Total del módulo** | | | | | | **USD 560** |

### M3 — Formulario de auditoría

| Etapa / Tarea | PM | UX/UI | Backend | Frontend | QA | Precio |
|---|---:|---:|---:|---:|---:|---:|
| Formulario dinámico por índice y modalidad | — | — | 14 | 14 | 3 | |
| Lógica de puntaje y cálculos en tiempo real | — | — | 16 | 10 | 3 | |
| Versionado metodológico (snapshots inmutables por versión) | — | — | 14 | 6 | 2 | |
| Simulación / vista preliminar y guardado de progreso | — | — | 12 | 12 | 2 | |
| **Total del módulo** | | | | | | **USD 2.160** |

### M4 — Resultados y exportación

| Etapa / Tarea | PM | UX/UI | Backend | Frontend | QA | Precio |
|---|---:|---:|---:|---:|---:|---:|
| Pantalla de resultados y niveles de implementación | — | — | 8 | 6 | 2 | |
| Generación de PDF con metadata obligatoria | — | — | 8 | 4 | 2 | |
| Generación de Excel y bitácora exportable | — | — | 6 | 4 | 2 | |
| **Total del módulo** | | | | | | **USD 840** |

### M5 — Guías, contenidos y panel público

| Etapa / Tarea | PM | UX/UI | Backend | Frontend | QA | Precio |
|---|---:|---:|---:|---:|---:|---:|
| Diseño UX/UI del panel público | — | 8 | — | — | — | |
| CMS de guías metodológicas y secciones institucionales | — | — | 4 | 8 | 2 | |
| Panel público de resultados agregados y descarga | — | — | 6 | 8 | 2 | |
| **Total del módulo** | | | | | | **USD 760** |

### M6 — Prueba piloto formal

| Etapa / Tarea | PM | UX/UI | Backend | Frontend | QA | Precio |
|---|---:|---:|---:|---:|---:|---:|
| Pruebas de seguridad (OWASP) y accesibilidad (WCAG) | — | — | 4 | 4 | 12 | |
| Pruebas de carga / rendimiento y validación de backup | — | — | 4 | 4 | 10 | |
| Ajustes derivados del piloto y pase a producción | — | — | 2 | 2 | 10 | |
| **Total del módulo** | | | | | | **USD 1.040** |

### QA, correcciones y documentación

| Etapa / Tarea | PM | UX/UI | Backend | Frontend | QA | Precio |
|---|---:|---:|---:|---:|---:|---:|
| Testing funcional e integral | — | — | 4 | 4 | 16 | |
| Corrección de bugs post-QA | — | — | 8 | 6 | 4 | |
| Documentación técnica y sesión de transferencia | — | — | 7 | 4 | 4 | |
| **Total del módulo** | | | | | | **USD 1.140** |

### Gestión de proyecto

| Etapa / Tarea | PM | UX/UI | Backend | Frontend | QA | Precio |
|---|---:|---:|---:|---:|---:|---:|
| PM — Coordinación transversal a todo el proyecto | 36 | — | — | — | — | |
| **Total del módulo** | | | | | | **USD 720** |

### Resumen

| Módulo | Precio |
|---|---:|
| Relevamiento y arquitectura | USD 720 |
| M1 — Autenticación y gestión de usuarios | USD 560 |
| M2 — Configuración y creación de reportes | USD 560 |
| M3 — Formulario de auditoría | USD 2.160 |
| M4 — Resultados y exportación | USD 840 |
| M5 — Guías, contenidos y panel público | USD 760 |
| M6 — Prueba piloto formal | USD 1.040 |
| QA, correcciones y documentación | USD 1.140 |
| Gestión de proyecto | USD 720 |
| **TOTAL** | **USD 8.500** |

Todos los precios se expresan en dólares estadounidenses (USD). La inversión contempla el desarrollo llave en mano incluyendo la Prueba piloto formal y sesión de transferencia al equipo técnico interno del cliente.

---

## 9. Condiciones comerciales

### Forma de pago

Alineada con lo establecido en el TDR:

- **80 % al completar los Productos 1 a 4** (Perfiles, Motor de cálculo, Reportes y Repositorio con documentación)
- **20 % al aprobar la Prueba piloto formal** y pase a producción

### Cambios de alcance

Cualquier requerimiento nuevo o modificación fuera del alcance definido en esta propuesta será evaluado y cotizado por separado mediante una solicitud de cambio formal. Los cambios aprobados pueden impactar en el timeline y el presupuesto total.

### Garantía post-lanzamiento

CUNIX otorga un período de garantía de **3 meses calendario** posterior al pase a producción, durante el cual se resolverán sin costo adicional los bugs reproducibles que respondan a errores de desarrollo dentro del alcance acordado.

### Soporte y mantenimiento post-garantía — línea opcional

Al cierre del período de garantía, el cliente puede contratar un **plan mensual de soporte y mantenimiento** que cubra los servicios correctivo, adaptativo, preventivo y evolutivo menor previstos en el TDR, con opción de renovación. Se ofrecen tres planes:

| Plan | Horas incluidas | Precio mensual | Cobertura |
|---|---:|---:|---|
| **Básico** | 8 h / mes | USD 200 | Correctivo + 2 reuniones de seguimiento / mes |
| **Intermedio** *(recomendado)* | 12 h / mes | USD 300 | Correctivo + adaptativo + preventivo |
| **Completo** | 16 h / mes | USD 400 | Correctivo + adaptativo + preventivo + evolutivo menor hasta 4 h / mes |

El plan se contrata por mes adelantado, con compromiso mínimo de 3 meses y posibilidad de cambio, pausa o cancelación con 30 días de aviso.

### Entregables

Al cierre del proyecto se entrega:

- Código fuente completo del proyecto en repositorio Git
- Documentación técnica de arquitectura, API y base de datos
- Documentación operativa (deploy, backup, restore)
- Manual de usuario básico para cada perfil
- Prueba piloto formal con matriz de casos y resultados
- Sesión de transferencia al equipo técnico interno del cliente
- Ambiente de producción configurado y funcional

### Propiedad intelectual

El código fuente, documentación, modelo de datos y derechos patrimoniales se transfieren íntegramente al cliente al cierre del proyecto, sin pago adicional ni restricciones territoriales, en conformidad con la sección XIII del TDR.

### Confidencialidad

CUNIX mantendrá bajo estricta confidencialidad toda la información del cliente, sus procesos y los datos a los que acceda durante el desarrollo, en conformidad con la sección XII del TDR.

---

## 10. Próximos pasos

[Espacio reservado — a completar por el equipo de CUNIX.]
