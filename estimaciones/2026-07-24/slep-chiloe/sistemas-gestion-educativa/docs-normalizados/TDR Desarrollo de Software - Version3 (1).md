---
rol: sustancial
tipo: docx
origen: TDR Desarrollo de Software - Version3 (1).docx
---
DESARROLLO E IMPLEMENTACIÓN DE LOS SISTEMAS DE GESTIÓN EDUCATIVA Y CONTROL DE GESTIÓN PARA EL SERVICIO LOCAL DE EDUCACIÓN PÚBLICA DE CHILOÉ

# ANTECEDENTES Y CONTEXTO INSTITUCIONAL

El Servicio Local de Educación Pública (SLEP) de Chiloé es un servicio público descentralizado creado al amparo de la Ley N°21.040, que administra la educación pública en diez comunas de la provincia de Chiloé: Ancud, Castro, Chonchi, Curaco de Vélez, Dalcahue, Puqueldón, Queilen, Quellón, Quemchi y Quinchao. El territorio es insular, con dispersión geográfica significativa, condiciones de aislamiento estacional y conectividad acotada, lo que impone exigencias específicas de robustez y disponibilidad a las soluciones tecnológicas.

El SLEP administra 179 establecimientos educacionales —que cubren modalidades de Parvularia, Básica, Media Científico-Humanista, Media Técnico-Profesional, Educación Especial, Adultos, Aulas Hospitalarias y Contexto de Cárcel— y 29 jardines infantiles bajo modalidad VTF, con diversidad de tipos, tamaños y fuentes de financiamiento (Subvención General, SEP y PIE). El Programa de Integración Escolar (PIE) se encuentra activo en 99 establecimientos, además de 3 Escuelas Especiales Diferenciales (Chonchi, Castro y Ancud).

Actualmente, procesos críticos de gestión —elaboración de cargas horarias, control de dotación docente y asistente, gestión del PIE y control de gestión institucional— se ejecutan en planillas Excel independientes, repositorios documentales sin flujo de trabajo y verificaciones manuales. Esta situación genera errores, duplicidad de información, falta de trazabilidad y exposición ante auditorías. Para el año 2026 se proyectan más de 400 indicadores de gestión activos, volviendo insostenible la operación manual.

Las presentes Bases Técnicas establecen los requerimientos funcionales, técnicos, de integración, de seguridad y de evaluación que regirán la contratación del desarrollo e implementación de las soluciones digitales descritas en el Alcance del Servicio. Su contenido se construye a partir de los levantamientos funcionales realizados por las unidades técnicas del SLEP Chiloé para cada uno de los sistemas requeridos, los que se adjuntan como Anexos y forman parte integrante del presente proceso licitatorio.

# 2. OBJETIVO DE LA LICITACIÓN

## 2.1 Objetivo General

Contratar el diseño, desarrollo, integración, puesta en producción, capacitación y soporte de un conjunto de sistemas digitales que permitan al SLEP Chiloé centralizar, automatizar y dar trazabilidad a la gestión de cargas horarias, dotación de personal, Programa de Integración Escolar y control de gestión institucional, con validación normativa automatizada e interoperabilidad con plataformas del Estado.

## 2.2 Objetivos Específicos

- Reemplazar las planillas Excel y los procesos manuales por plataformas digitales centralizadas con cálculo automatizado y validación de reglas normativas vigentes.

- Garantizar trazabilidad e inmutabilidad de la información mediante registros de auditoría completos y versionamiento de los datos aprobados.

- Asegurar la interoperabilidad con plataformas del Estado y del Ministerio de Educación (SIGE, FUDEI), así como con el ecosistema Microsoft 365, SharePoint y Power BI.

- Incorporar autenticación mediante Clave Única del Estado y firma electrónica avanzada mediante FirmaGob en los módulos que lo requieran, conforme a la Ley N°19.799 y la Ley N°21.180.

- Entregar reportería consolidada, dashboards e indicadores de gestión que apoyen la toma de decisiones del Nivel Central y de los establecimientos.

- Garantizar la protección de datos personales de funcionarios y datos sensibles de estudiantes, conforme a la Ley N°19.628 y la Ley N°21.719.

- Transferir el código fuente y la propiedad intelectual de la solución al SLEP Chiloé al término del contrato.

# 3. ALCANCE DEL SERVICIO

El servicio contratado comprende el desarrollo, integración y puesta en producción de cuatro componentes funcionales interoperables que conforman la plataforma de gestión del SLEP Chiloé. Aunque se documentan como sistemas diferenciados, deben concebirse como una solución integrada que comparte autenticación, modelo de datos de funcionarios y establecimientos, catálogos comunes (RBD, comunas, cargos, calidades jurídicas) y registros de auditoría unificados. El oferente deberá proponer una arquitectura que permita su operación conjunta y el intercambio de información entre componentes, sin duplicidad de datos.

| N° | Componente | Propósito principal | Integraciones clave |

| --- | --- | --- | --- |

| 1 | Sistema de Administración de Cargas Horarias | Centralizar la elaboración, validación y aprobación de las cargas horarias de los 179 establecimientos, con reglas 65/35 y 60/40 y financiamiento SG/SEP/PIE. | Planes MINEDUC, Módulo PIE, SIGE, Clave Única, FirmaGob |

| 2 | Sistema de Control de Dotación | Mantener actualizada y trazable la dotación docente y asistente, con control cruzado respecto de SIGE y módulos de Reemplazos y Talleristas SEP. | SIGE (Robot RPA), Cargas Horarias, Clave Única, FirmaGob |

| 3 | Módulo PIE y Asistentes de la Educación | Gestionar la Nómina NEE, el Formulario 8162 y la distribución de horas PIE, integrando la plataforma FUDEI del MINEDUC. | FUDEI/SIGE (Robot RPA), Dotación, Clave Única, FirmaGob |

| 4 | Sistema de Control de Gestión (SCG / UPCG) | Administrar 400+ indicadores, medios de verificación, avance ponderado, riesgos y reportería institucional. | Microsoft 365, SharePoint, Power BI, FirmaGob |

⚠ El detalle exhaustivo de reglas de negocio, validaciones, pantallas y catálogos se encuentra en los documentos de levantamiento funcional adjuntos como Anexos 1 a 4. El oferente declara conocerlos y aceptarlos en su totalidad al momento de presentar su oferta.

# 4. RESUMEN EJECUTIVO DE COMPONENTES

A continuación, se presenta una síntesis funcional de cada componente, que resume el alcance, los usuarios principales, las funcionalidades críticas y los indicadores de volumen. El detalle completo se encuentra en los Anexos.

## 4.1 Sistema de Administración de Cargas Horarias

| Dimensión | Descripción |

| --- | --- |

| Propósito | Reemplazar las planillas Excel actuales por una plataforma centralizada que administre el ciclo completo de elaboración, validación técnica y aprobación de las cargas horarias de los 179 establecimientos y 29 jardines VTF del SLEP Chiloé. |

| Usuarios principales | Director/a de establecimiento, Encargado/a UTP, ATPT Comunal, Nivel Central SLEP (SUATP), Gestión de Personas, Administrador del sistema. |

| Establecimientos cubiertos | 179 establecimientos educacionales (Prebásica, Básica, Media HC, Media TP, Especial, Adultos, Hospitalaria, Contexto de Cárcel, Unidocente, Bidocente) y 29 jardines VTF. |

| Interfaces diferenciadas | (1) Módulo Director/a de Establecimiento: elaboración y envío de la carga. (2) Módulo Nivel Central SLEP: revisión, validación técnica y aprobación. |

| Funcionalidades críticas | Registro de información base por RBD (matrícula, prioritarios, NEET/NEEP, programas activos). Asignación obligatoria de profesor/a jefe por curso. Aplicación automática de proporciones 65/35 y 60/40. Reglas específicas para Parvularia con JECD-NT (Decreto N°306/2007). Carga por asignatura con conversión automática HA→HC. Separación de horas de plan de estudio (SG) y horas fuera del plan (SEP, PIE, directivas, CRA). Control de tope de 44 horas por RUT consolidando itinerantes. Vista de horarios con detección de choques. Flujo de 11 etapas con estados controlados. Auditoría inmutable. |

| Proporcionalidad normativa | 65/35 (Arts. 69 y 80 DFL N°1/1996) regla general. 60/40 (Art. Cuarto Transitorio Ley N°20.903) para docentes con reducción por años de servicio. Ajuste diferenciado en establecimientos con más del 80% de estudiantes prioritarios en 1°–4° básico. |

| Integraciones | Planes de estudio MINEDUC (parametrizables). Módulo PIE (horas PIE). SIGE. Clave Única (acceso Director/a). FirmaGob (actas de aprobación y oficios). Microsoft 365 / SharePoint (reportes). |

## 4.2 Sistema de Control de Dotación

| Dimensión | Descripción |

| --- | --- |

| Propósito | Mantener actualizada y trazable la dotación docente y de asistentes de la educación de los 179 establecimientos y 29 jardines infantiles, en concordancia con SIGE (MINEDUC), con control cruzado automático respecto de los sistemas internos (Nuevas Contrataciones, Reemplazos, Carga Masiva, Cargas Horarias). |

| Usuarios principales | Subdirección de Apoyo Técnico Pedagógico (SUATP), Gestión y Desarrollo de Personas (GDP), ATPT Comunal, Director/a de establecimiento, Administrador del sistema, Auditoría. |

| Módulos operativos | (1) Dotación Actual: personal con contrato vigente. (2) Talleristas SEP: personal contratado con cargo a SEP (tope 10 h). (3) Módulo Consolidado: descarga unificada. Ficha única por funcionario con semáforo de estado. |

| Funcionalidades críticas | Identificación automática de itinerantes con validación de tope de 44 h consolidadas. Robot SIGE (RPA): verificación semanal de dotación vs. SIGE con historial de 24 meses. Flujo de discrepancias con tickets foliados, oficio conductor PDF obligatorio y aprobación por SUATP. Modificaciones retroactivas con doble fecha (ingreso y vigencia). Cierre mensual con versiones congeladas. Validación cruzada semanal con reporte de discrepancias por sistema. Alertas de paso a indefinido, bienios, vencimiento de reemplazos y horas extraordinarias. Generación de contratos y resoluciones de nombramiento desde plantillas predefinidas. |

| Reglas de negocio críticas | Tope de 44 h semanales consolidadas por RUT (bloqueante, con excepción autorizable por GDP). Talleristas SEP: máximo 10 h. Coordinador CRA: máximo 15 h. Modificación de establecimientos/jardines requiere oficio conductor PDF. Idoneidad psicológica: alerta bloqueante para Asistentes de la Educación. Acuerdos sindicales: registro de reducción horaria sin modificación de fuente de financiamiento. |

| Integraciones | SIGE (Robot RPA semanal). Sistema de Nuevas Contrataciones (API). Sistema de Reemplazos (API). Sistema de Carga Masiva (archivos). Módulo PIE (bidireccional). Clave Única (portal autoservicio del funcionario). FirmaGob (oficios y documentos laborales). |

## 4.3 Módulo PIE y Asistentes de la Educación

| Dimensión | Descripción |

| --- | --- |

| Propósito | Gestionar el Programa de Integración Escolar (PIE) y el registro de asistentes de la educación, reemplazando los archivos Excel actuales (DISTRIBUCIÓN PIE 2026, Formulario 8162) por un módulo integrado que calcula, valida y genera la documentación oficial para el MINEDUC. |

| Cobertura PIE | 99 establecimientos con PIE activo + 3 Escuelas Especiales Diferenciales (Chonchi, Castro y Ancud) de los 179 establecimientos del SLEP Chiloé. |

| Usuarios principales | Coordinación PIE (Nivel Central), ATPT Comunal, Coordinador/a PIE del establecimiento, Director/a de establecimiento, Equipo de Inclusión Educativa, Gestión de Personas, Administrador. |

| Módulos funcionales | (1) Nómina NEE: registro oficial de estudiantes con NEE por establecimiento y curso. (2) Formulario 8162: distribución oficial de horas PIE con tres bloques (docentes diferenciales, equipo multidisciplinario, trabajo colaborativo). (3) Gestión FUDEI: integración con plataforma ministerial. (4) Módulo de Asistentes de la Educación. |

| Funcionalidades críticas | Nómina NEE con 6 bloques de evaluación por estudiante (identificación, valoración de salud, psicométrica, conducta adaptativa, psicopedagógica, fonoaudiológica). Catálogo de diagnósticos según Decreto 170/2009 sin texto libre. Alerta 2 meses antes del vencimiento de valorización. Robot FUDEI (RPA): consulta de estado (Abierto/Finalizado), descarga de documento FU en PDF. Formulario 8162 con cálculo automático de horas usando tabla de proporcionalidad parametrizable. Validación de 44 h máximas por RUT en todos los establecimientos. Exportación del 8162 en Excel para envío a MINEDUC. PAEC obligatorio para estudiantes con diagnóstico TEA. Trazabilidad de cada carga documental (usuario, fecha y hora). |

| Asistentes de la Educación | Registro diferenciando cargo formal de función real. Vinculación automática de técnicos de educación especial al equipo PIE. Topes: talleristas SEP 10 h, CRA 15 h. Alerta de paso a indefinido y cálculo de bienios. Control de medios de verificación SEP. |

| Integraciones | FUDEI/SIGE (Robot RPA). Sistema de Dotación (bidireccional). Sistema de Cargas Horarias (horas PIE). Clave Única. FirmaGob (Formulario 8162). Microsoft 365 / SharePoint. |

| Volumen estimado | 99 establecimientos con PIE · ~5.000 estudiantes NEE activos (estimado) · catálogo de diagnósticos vigentes. |

## 4.4 Sistema de Control de Gestión (SCG / UPCG)

| Dimensión | Descripción |

| --- | --- |

| Propósito | Centralizar la gestión de más de 400 indicadores institucionales proyectados para 2026, con ciclo controlado de Medios de Verificación (MV), alertas automatizadas, repositorio oficial en SharePoint y modelo de datos para Power BI. Transforma el cumplimiento institucional en un flujo controlado, auditable y reproducible. |

| Instrumentos gestionados | CGE (Convenio de Gestión Educativa), PMG (Programa de Mejoramiento de la Gestión), CDC (Convenio de Desempeño Colectivo), PEL (Plan Estratégico Local 2025-2031), PAL (Plan Anual Local), ADP Establecimientos, ADP Subdirecciones, BGI (Balance de Gestión Integral). |

| Usuarios principales | Coordinadora UPCG, Referente Técnico UPCG, Responsable de indicador (subdirecciones), Referente de establecimiento, Administrador del sistema, Auditoría. |

| Módulos funcionales | M1 Definiciones estratégicas (mapa BSC). M2 Catálogo de instrumentos y fichas de indicadores. M3 Roles, permisos y subrogancias. M4 Calendario y alertas. M5 Gestión de Medios de Verificación. M6 Avance y semáforo operativo. M7 Planes, acciones e hitos. M8 Gestión de riesgos. M9 Generación de informes y cierre oficial. M10 Auditoría y metacontrol. M11 Expedientes SharePoint. M12 Modelo de datos para Power BI. M13 Configuración y administración. |

| Funcionalidades críticas | Flujo MV: carga → revisión (2 días hábiles) → observación → subsanación (3 días hábiles) → aprobación → archivo SharePoint. Checklist de revisión obligatorio (legibilidad, fecha, firmas). Avance reportado vs. avance efectivo (definido por Referente Técnico UPCG). Semáforo: verde (MV aprobado en plazo), amarillo (en revisión a 3 días del límite), rojo (período vencido sin MV o 2 períodos sin MV o 3 rechazos consecutivos). Gestión de riesgos con mitigación obligatoria para nivel medio/alto. Generación de informes DOCX según plantilla oficial UPCG con URLs SharePoint. Cierre con PDF firmado mediante FirmaGob como versión oficial del período. |

| Integraciones | Microsoft 365 (SSO / Azure AD OAuth 2.0). SharePoint como repositorio documental oficial. FirmaGob (informes oficiales, resoluciones). Power BI (modelo de datos normalizado y exportable). Correo institucional y Teams (notificaciones). |

| Migración histórica | Año 2025 completo (todos los instrumentos) y año 2024 (solo PMG). El sistema debe quedar habilitado para migración posterior. |

| Volumen y capacidad | El sistema deberá contemplar una carga inicial estimada superior a 400 indicadores y disponer de capacidad para administrar, como mínimo, 1.500 indicadores activos, 60 instrumentos de gestión y 100 usuarios concurrentes, sin degradación significativa del servicio. |

# 5. REQUERIMIENTOS FUNCIONALES POR COMPONENTE

Los requerimientos que se enumeran a continuación constituyen el mínimo exigible para cada componente. El detalle exhaustivo de reglas de negocio, validaciones, pantallas y catálogos se encuentra en los documentos de levantamiento funcional adjuntos como Anexos 1 a 4 de las presentes Bases. El oferente declara conocerlos y aceptarlos.

## 5.1 Sistema de Administración de Cargas Horarias (ANEXO 1)

- Registro de información base por establecimiento: RBD, cursos, matrícula, prioritarios, preferentes, NEET y NEEP, programas activos (SEP, PIE) y estado del proceso.

- Asignación obligatoria de profesor/a jefe por cada curso activo, con validación bloqueante si algún curso queda sin jefatura antes de enviar a validación técnica.

- Aplicación automática y parametrizable de proporciones 65/35 y 60/40 (Arts. 69 y 80 DFL N°1/1996 y Art. Cuarto Transitorio Ley N°20.903), diferenciando 1°–4° básico del resto en establecimientos con sobre 80% de prioritarios.

- Reglas específicas para Parvularia con JECD-NT (Decreto N°306/2007): dotación mínima por curso NT, registro por períodos pedagógicos y validación de 38 horas semanales de 45 minutos.

- Carga por asignatura que alimenta automáticamente la carga por docente, con conversión de horas de aula (HA) a horas de contrato (HC) según tabla MINEDUC parametrizable de 1 a 44 horas.

- Separación de horas de plan de estudio (financiamiento SG, sujetas a proporcionalidad) y horas fuera del plan (directivas, CRA, convivencia, trabajo colaborativo PIE, SEP) registradas directamente como horas cronológicas de contrato.

- Registro de calidad contractual de las horas (titulares / a contrata) a nivel de asignatura o bloque, vinculado al Sistema de Dotación.

- Registro y clasificación de horas no lectivas por función: planificación, preparación de material, adecuaciones curriculares, evaluación de aprendizajes, trabajo colaborativo, atención de apoderados, consejo de profesores y preparación para Evaluación Docente, entre otras.

- Horas de libre disposición editables por establecimiento para registro de talleres, con validación de que la suma no supere lo contemplado en el plan autorizado. Carga de resolución o solicitud de modificación (oficio) en PDF como respaldo obligatorio para aprobar la distribución de talleres.

- Incorporación de asignaturas de Lengua y Cultura de los Pueblos Originarios Ancestrales (1° a 6° básico) y Lengua Indígena (7° y 8° básico) en el catálogo de asignaturas.

- Registro de función SEP por docente: indicación obligatoria de la función cumplida en horas SEP y desagregación de horas cronológicas en Educación Básica y Educación Media para cálculo de pago.

- Control de tope de 44 horas consolidando todos los establecimientos del docente itinerante, con bloqueo de exceso y flujo de solicitud de excepción con oficio PDF.

- Gestión de planes de estudio MINEDUC y propios, talleres JEC y módulos paralelos, con validación de horas faltantes o sobrantes respecto del plan autorizado.

- Vista de horarios por docente y por curso con detección automática de choques, ventanas y compatibilidad de itinerantes. Configuración de bloques horarios según jornada real del establecimiento (hora de ingreso, salida y recreos).

- Flujo de trabajo de 11 etapas con estados controlados (Borrador / En elaboración / Con errores / En revisión / Observado / Subsanado / Aprobado / Cerrado / otros), validaciones automáticas clasificadas en informativas, advertencias y bloqueantes.

- Auditoría inmutable de cada acción y congelamiento de versiones aprobadas. Reportería consolidada y por establecimiento exportable en Excel y PDF.

- Debe poder extraer datos de todos los módulos generados en esta licitación y los sistemas actuales del SLEP Chiloé.

## 5.2 Sistema de Control de Dotación (ANEXO 2)

- Módulo operativo: Dotación Actual, más módulo consolidado de descarga. Ficha única por funcionario con semáforo de estado y condición de itinerante. Debe integrarse con los módulos actuales de reemplazos, nuevas contrataciones y talleristas SEP.

- Identificación automática de funcionarios itinerantes, consolidando total de horas por RUT y validando límite de 44 horas en todos los establecimientos y jardines.

- Robot SIGE (RPA): proceso automatizado de verificación semanal que extrae la dotación registrada en SIGE y la compara contra las horas contratadas (suma SG + SEP + PIE) por RUT, con historial de ejecuciones de al menos 24 meses.

- Flujo controlado ante discrepancias: tickets con folio único, plazo de 7 días corridos para respuesta del establecimiento, escalamiento a Subdirectora SUATP, oficio conductor PDF obligatorio para aprobar modificaciones.

- Modificaciones retroactivas con doble fecha (ingreso al sistema y vigencia del cambio) y cierre mensual automático con versiones congeladas de la dotación.

- Validación cruzada periódica (semanal) con reporte de discrepancias por sistema, indicando RUT, campo en conflicto, valor en cada sistema y fecha, con estados Pendiente / En revisión / Resuelta.

- Generación de contratos y resoluciones de nombramiento desde plantillas predefinidas, con firma electrónica avanzada mediante FirmaGob.

- Registro de idoneidad psicológica (Sí/No/Pendiente) con alerta bloqueante para Asistentes de la Educación con estado 'No' o 'Pendiente' al activar nuevo contrato, notificando a GDP y al establecimiento.

- Registro de acuerdos sindicales de reducción horaria: fecha inicio/término, horas reducidas y documento de respaldo. La reducción ajusta el tope de 44 h sin modificar la fuente de financiamiento.

- Portal de autoservicio del funcionario para descarga de contratos, nombramientos y documentos laborales, con autenticación mediante Clave Única del Estado.

- Alertas automáticas ante cambio a contrato indefinido, superación de horas máximas, vencimiento de reemplazos y bienios próximos, con parámetros configurables sin reprogramación.

- Debe poder extraer datos de todos los módulos generados y los sistemas actuales del SLEP Chiloé.

## 5.3 Módulo PIE y Asistentes de la Educación (ANEXO 3)

- Nómina NEE: registro oficial de estudiantes con NEE por establecimiento y curso mediante formularios con campos predefinidos y listas desplegables (diagnósticos según Decreto 170/2009), con importación desde Excel validada y 6 bloques de evaluación por estudiante.

- Robot FUDEI (RPA): proceso automatizado que ingresa con claves SIGE a la plataforma FUDEI, consulta el estado (Abierto naranja / Finalizado verde), descarga el documento FU en PDF y lo traslada al sistema, con alerta automática ante error de autenticación.

- Gestión de vigencias: alerta dos meses antes del vencimiento de la valorización de salud. Soporte de diagnósticos combinados. PAEC obligatorio para estudiantes con diagnóstico TEA.

- Formulario 8162: distribución oficial de horas PIE por curso con tres bloques (docentes diferenciales 65/35 o 60/40, equipo multidisciplinario, docentes en trabajo colaborativo 3 horas cronológicas no lectivas). Cálculo automático usando tabla de proporcionalidad PIE parametrizable.

- Validación de que ningún funcionario supere las 44 horas sumando todos los establecimientos. Alerta cuando las horas asignadas no son coherentes con los NEE registrados. Exportación del 8162 en Excel para envío a MINEDUC.

- Módulo de Asistentes de la Educación: registro diferenciando cargo formal de función real, vinculación automática de técnicos de educación especial al PIE, topes (talleristas SEP 10 h, CRA 15 h), alerta de paso a indefinido y bienios.

- Carga de documentos de respaldo por estudiante (Valoración de Salud, FUDEI, PAEC), identificando usuario, fecha y hora de cada carga. Trazabilidad completa de toda acción sobre el registro documental.

- Debe poder extraer datos de todos los módulos generados y los sistemas actuales del SLEP Chiloé.

## 5.4 Sistema de Control de Gestión — SCG / UPCG (ANEXO 4)

- Definiciones estratégicas (mapa BSC), catálogo de instrumentos de gestión y fichas de indicadores con notas técnicas, soportando períodos que no coinciden con el año calendario.

- Roles y permisos por cartera asignada, con múltiples roles por usuario y subrogancias temporales por rango de fechas con revocación automática.

- Calendario institucional y alertas configurables por indicador y plan: recordatorios previos, notificación el primer día hábil del mes y notificación los lunes, por correo institucional y notificación interna.

- Flujo lineal de Medios de Verificación: carga → revisión (2 días hábiles) → observación → subsanación (3 días hábiles) → aprobación → archivo en SharePoint. Checklist de revisión obligatorio (legibilidad, fecha, firmas Elaboró/Validó/Aprobó).

- Avance reportado vs. avance efectivo definido por el Referente Técnico UPCG, con cálculo automático de avance porcentual, acumulado y ponderado, y semáforo operativo por período (verde, amarillo, rojo).

- Gestión de riesgos con activación automática, mitigaciones obligatorias para nivel medio/alto y notificaciones trimestrales.

- Generación de informes Word (DOCX) según plantilla oficial UPCG con URLs cortas de SharePoint, reportes Excel configurables y cierre con PDF firmado mediante FirmaGob como versión oficial.

- Auditoría y metacontrol: log de solo lectura, métricas SLA (tiempo de primera revisión y subsanación) y trazabilidad demostrable.

- Modelo de datos normalizado y exportable para consumo directo en Power BI sin transformaciones adicionales. Migración histórica: año 2025 completo y año 2024 (solo PMG).

- Debe poder extraer datos de todos los módulos generados y los sistemas actuales.

# 6. INTEGRACIÓN CON CLAVE ÚNICA Y FIRMA ELECTRÓNICA DEL ESTADO

La solución deberá incorporar, en los módulos que lo requieran, la integración con los servicios transversales del Estado de Chile: Clave Única como mecanismo de autenticación, y FirmaGob como plataforma de firma electrónica avanzada. Ambas integraciones son requisito obligatorio, conforme a la Ley N°19.799 sobre documentos y firma electrónica, la Ley N°21.180 de Transformación Digital del Estado y los lineamientos de la División de Gobierno Digital (SEGPRES).

## 6.1 Autenticación mediante Clave Única

- La autenticación deberá implementarse mediante el protocolo OpenID Connect / OAuth 2.0 expuesto por Clave Única, solicitando como mínimo los datos de RUN y nombre del titular.

- Clave Única será el mecanismo de acceso obligatorio para el Portal de Autoservicio del Funcionario del Sistema de Dotación.

- Para perfiles institucionales (Nivel Central, ATPT, Director/a, GDP, Coordinación PIE, UPCG) el oferente deberá proponer la combinación de Clave Única y/o autenticación corporativa Microsoft 365 (SSO Azure AD), definiéndose el alcance final con la contraparte técnica antes del desarrollo.

- El sistema deberá mantener un mapeo entre el RUN entregado por Clave Única y el perfil, RBD y permisos del usuario en la plataforma, sin almacenar contraseñas de Clave Única.

- Deberá contemplarse mecanismo de contingencia que permita la operación ante indisponibilidad temporal del servicio Clave Única, sin comprometer la trazabilidad ni la seguridad.

## 6.2 Firma Electrónica Avanzada mediante FirmaGob

- La firma deberá realizarse mediante el servicio de firma electrónica avanzada de FirmaGob (División de Gobierno Digital), a través de su API, con validez conforme a la Ley N°19.799.

- Deberán poder firmarse electrónicamente, al menos: oficios conductores adjuntos a solicitudes de modificación, resoluciones y actos administrativos, actas de aprobación de cargas horarias, el Formulario 8162, los informes oficiales del SCG y los reportes que constituyan versión oficial del período.

- El sistema deberá soportar firma desatendida (automática institucional) y/o firma atendida por el funcionario autorizado, según el tipo de documento.

- Todo documento firmado deberá almacenarse con su sello de firma, código de verificación y constancia de integridad, quedando vinculado al expediente correspondiente y registrado en auditoría.

## 6.3 Matriz de Aplicación por Componente

| Componente / Módulo | Clave Única (autenticación) | FirmaGob (firma avanzada) |

| --- | --- | --- |

| Cargas Horarias — Portal Director/a | Acceso de Director/a y Encargado/a | Acta de aprobación de carga; oficios de solicitud de modificación |

| Cargas Horarias — Nivel Central / ATPT | Opcional (Clave Única o SSO M365) | Resoluciones y aprobaciones formales de carga |

| Sistema de Dotación — Portal Autoservicio del Funcionario | Obligatorio — acceso del funcionario a sus documentos | Documentos laborales y constancias generados por el sistema |

| Sistema de Dotación — Contratos y Resoluciones | Acceso institucional GDP/SUATP | Contratos y resoluciones de nombramiento generados desde plantillas |

| Sistema de Dotación — Modificaciones con oficio | Acceso institucional | Firma del oficio conductor PDF adjunto a la solicitud |

| Módulo PIE — Formulario 8162 | Acceso de Coordinador/a PIE y Director/a | Firma del 8162 validado antes de su envío a MINEDUC |

| SCG / UPCG — Informes oficiales | Acceso vía SSO M365 y/o Clave Única | Firma de Elaboración, Validación y Aprobación de los informes y reportes. |

# 7. PROCESO AUTOMATIZADO DE VERIFICACIÓN SIGE Y FUDEI (ROBOT RPA)

El levantamiento contempla dos procesos automatizados: Robot SIGE, que accede a la plataforma SIGE del MINEDUC para extraer y comparar la dotación por RUT y horas totales (suma SG + SEP + PIE) con ejecución semanal los días lunes; y Robot FUDEI, que accede con las claves SIGE de cada establecimiento a la plataforma FUDEI para descargar formularios del Módulo PIE. Las presentes Bases exigen que el oferente proponga una solución de automatización unificada, segura, resiliente y monitoreable que supere las limitaciones actuales.

| Aspecto | Situación base | Mejora requerida |

| --- | --- | --- |

| Orquestación | Robot SIGE y Robot FUDEI descritos por separado. | Orquestador único con cola de ejecución, gestión centralizada de credenciales y reutilización de sesión de acceso. |

| Periodicidad | Ejecución semanal fija (lunes). | Periodicidad configurable (diaria, semanal, mensual) y ejecución bajo demanda por establecimiento o masiva, sin reprogramación. |

| Credenciales | Mecanismo propuesto por el desarrollador. | Bóveda de credenciales cifrada (secrets vault), rotación de claves, registro de acceso y manejo de captcha y cambios de interfaz ministerial. |

| Resiliencia | Conteo de semanas sin acceso y alerta al ATPT. | Reintentos automáticos con espera incremental, manejo diferenciado de errores, modo degradado que conserva el último dato válido marcado como 'no validado desde [fecha]'. |

| Extracción de datos | RUT, nombre, RBD, horas totales; 'dato no disponible en SIGE' cuando falte. | Extracción ampliada de todos los campos técnicamente accesibles, con snapshots históricos por ejecución. |

| Conciliación | Reporte de discrepancias por RUT y horas, estados Pendiente/En revisión/Resuelta. | Motor de conciliación con clasificación y severidad, conciliación por RUT ante diferencias de nombre, asignación automática al responsable y flujo de subsanación con oficio PDF obligatorio. |

| Monitoreo | Log de ejecución con retención mínima de 24 meses. | Tablero de monitoreo: estado de cada ejecución, tasa de éxito, última sincronización exitosa por establecimiento, errores y tiempos. |

| Notificaciones | Alerta automática ante error de acceso. | Notificaciones configurables por canal (correo institucional M365 y notificación interna) ante fallos, discrepancias críticas y término de ejecución. |

| Escalabilidad | Cobertura de establecimientos con dotación. | Procesamiento eficiente de los 179 establecimientos y 29 jardines VTF, con ejecución paralela controlada y sin degradación. |

# 8. REQUERIMIENTOS TÉCNICOS, DE SEGURIDAD Y PROTECCIÓN DE DATOS

# 8.1 Plataforma Institucional Minga Educativa y de Gestión

# El Servicio Local de Educación Pública Chiloé dispone de una plataforma institucional denominada Minga Educativa y de Gestión, desarrollada para centralizar y digitalizar los procesos administrativos, educativos y de gestión institucional. Esta plataforma constituye el ecosistema tecnológico oficial del Servicio y actualmente integra diversos módulos operativos utilizados por el SLEP Chiloé, tales como gestión de requerimientos internos, soporte TI, nuevas contrataciones, reemplazos, talleristas SEP, recepción conforme y otros procesos institucionales.

# Minga Educativa y de Gestión ha sido desarrollada bajo una arquitectura modular, permitiendo la incorporación progresiva de nuevos sistemas que comparten autenticación, modelo de datos, estándares de desarrollo e identidad visual. Lo anterior permite asegurar la interoperabilidad entre módulos, evitar la duplicidad de información y facilitar la administración, mantenimiento y evolución de la plataforma.

# En consecuencia, los sistemas objeto de la presente contratación deberán desarrollarse como nuevos componentes integrados a la plataforma Minga Educativa y de Gestión, respetando su arquitectura tecnológica, estándares de desarrollo, modelo de datos, identidad visual y mecanismos de integración existentes, garantizando la continuidad operacional y la transferencia tecnológica al SLEP Chiloé.

## 8.2 Arquitectura e Interoperabilidad

La solución deberá ser una aplicación web responsiva, accesible desde navegadores estándar, capaz de operar de forma estable en un territorio con conectividad acotada.

- La solución deberá ser una aplicación web responsiva, accesible desde navegadores estándar (Chrome, Edge, Firefox), capaz de operar de forma estable en un territorio con conectividad acotada.

- Arquitectura modular que permita la operación integrada de los cuatro componentes, compartiendo autenticación, catálogos comunes y registros de auditoría.

- Los componentes objeto de esta contratación deberán desarrollarse como una extensión de la plataforma institucional descrita en el numeral 8.1, respetando su arquitectura, autenticación, modelo de datos, identidad visual y estándares tecnológicos.

- La exigencia de desarrollo sobre la plataforma Minga Educativa y de Gestión y del stack tecnológico definido se fundamenta en la necesidad de asegurar compatibilidad con la arquitectura institucional existente, reutilización de infraestructura, integración con los sistemas actuales, mantenibilidad del código, continuidad operacional y transferencia tecnológica al equipo del SLEP Chiloé.

- Integración con Microsoft 365 (SSO Azure AD / OAuth 2.0), SharePoint como repositorio documental oficial y Power BI para analítica.

- El desarrollo deberá ser compatible con el stack tecnológico institucional basado en PHP, MySQL y tecnologías web complementarias. Podrán incorporarse componentes desarrollados en Node.js cuando ello no afecte la interoperabilidad, mantenibilidad ni continuidad operacional de la plataforma institucional.

- El SLEP Chiloé dispone actualmente de infraestructura desplegada sobre AWS, por lo que la solución deberá ser compatible con dicho entorno.

- Importación y exportación masiva en formato Excel (.xlsx) con validación previa de errores. Exportación de reportes en Excel y PDF.

- Modelo de datos normalizado y documentado, exportable para consumo directo por Power BI sin transformaciones adicionales.

## 8.3 Seguridad y Control de Acceso

El sistema deberá implementar controles de seguridad acordes a las mejores prácticas de la industria y a la naturaleza sensible de la información gestionada.

- Control de acceso basado en roles (RBAC) y asignación de cartera o RBD: cada usuario accede únicamente a la información que su perfil permite.

- Soporte de subrogancias temporales por rango de fechas, con revocación automática al vencimiento y registro en auditoría.

- Cifrado en tránsito (HTTPS/TLS 1.2 o superior) y en reposo, en especial credenciales de integración y datos personales.

- Mitigación de vulnerabilidades según OWASP Top 10. Registro de intentos de acceso no autorizado a información restringida.

- Registro de auditoría inmutable de toda acción de escritura (alta, modificación, carga de documentos, validación, aprobación, exportación), de solo lectura para todos los perfiles, conservado indefinidamente.

- Segregación de información de acceso restringido (fuentes SG/SEP/PIE, personas inhabilitadas, antecedentes sensibles) visible solo a perfiles autorizados.

## 8.4 Protección de Datos Personales

El sistema trata datos personales de funcionarios y datos sensibles de estudiantes (diagnósticos NEE del Módulo PIE). El oferente deberá garantizar su tratamiento conforme a la Ley N°19.628 y a la Ley N°21.719 sobre protección de datos personales, así como a los principios de finalidad, proporcionalidad y seguridad. Tratamiento de datos limitado a las finalidades declaradas en estas Bases; prohibición de uso, cesión o almacenamiento fuera de dichas finalidades.

- Protección reforzada de los datos sensibles de estudiantes NEE (diagnósticos), con acceso restringido a perfiles autorizados y registro de cada consulta.

- Anonimización o seudonimización en ambientes de desarrollo y pruebas; prohibición de utilizar datos reales de producción sin resguardos.

- Cláusulas de tratamiento de datos y obligación de destrucción o devolución al término del contrato.

## 8.5 Disponibilidad, Respaldo y Continuidad

La solución deberá asegurar la continuidad operativa del servicio y la integridad de la información a lo largo del tiempo.

- Disponibilidad mínima en horario laboral extendido (lunes a viernes, 07:00 a 22:00 horas).

- Respaldos periódicos automáticos con procedimiento de restauración probado.

- Generación de respaldo completo e inalterable del expediente oficial al cierre de cada período.

- Plan de contingencia ante indisponibilidad de servicios externos (Clave Única, FirmaGob, SIGE, FUDEI, Microsoft 365) que preserve la operación y la trazabilidad.

- Versionamiento de la información aprobada: toda carga o reporte aprobado queda congelado y cualquier modificación posterior genera una nueva versión, manteniendo el histórico completo.

- El proveedor deberá cumplir los niveles de servicio mínimos establecidos en el numeral 9.3. Cualquier ajuste posterior acordado con la contraparte técnica no podrá reducir dichos niveles mínimos ni afectar las condiciones que sirvieron de fundamento a la adjudicación.

# 9. ENTREGABLES, PLAN DE TRABAJO Y GARANTÍA

## 9.1 Entregables Mínimos del Proveedor

| # | Entregable | Descripción |

| --- | --- | --- |

| E1 | Documento de arquitectura técnica | Tecnologías, base de datos, estructura de capas e integración con Microsoft 365, Clave Única, FirmaGob y procesos SIGE/FUDEI. |

| E2 | Prototipo navegable de módulos críticos | Fichas, flujo de medios de verificación, carga horaria e informes, para validación de la contraparte antes del desarrollo. |

| E3 | Plan de proyecto detallado | Hitos, responsables, criterios de aceptación por módulo y carta Gantt. |

| E4 | Manuales de usuario y administrador | Por rol y por componente. |

| E5 | Modelo de datos documentado | Listo para consumo en Power BI, con diccionario de datos. |

| E6 | Código fuente | Código fuente completamente documentado, junto con scripts de instalación, base de datos, repositorio Git o equivalente, archivos de configuración y documentación técnica necesaria para permitir la mantención y evolución autónoma de la solución por parte del SLEP Chiloé |

| E7 | Plan de capacitación y material de apoyo | Por componente y por perfil de usuario. |

| E8 | Informe de pruebas y certificación | Resultados de pruebas unitarias, de integración y de aceptación por módulo. |

| E9 | Acta de puesta en producción | Firmada por la contraparte técnica institucional. |

## 9.2 Implementación por Fases (MVP)

El proyecto podrá ejecutarse mediante versiones incrementales, prototipos y entregas parciales. No obstante, la totalidad de los requerimientos funcionales, técnicos, integraciones, migraciones y entregables establecidos en las presentes Bases y sus anexos deberá encontrarse implementada, probada, puesta en producción y recibida conforme dentro del plazo contractual máximo de diez meses.

La organización por fases no podrá utilizarse para excluir funcionalidades, reducir el alcance o postergar requerimientos obligatorios para contrataciones posteriores.

## 9.3 Capacitación, Garantía y Soporte

# El oferente deberá contemplar:

# Capacitación al equipo administrador y a los usuarios clave de los cuatro componentes, con material por perfil.

# Garantía post puesta en producción de, al menos, doce meses, contada desde la fecha del acta de recepción conforme.

# Corrección sin costo adicional de errores, fallas o defectos atribuibles al desarrollo, configuración o integración.

# La garantía comprenderá también la corrección de vulnerabilidades detectadas durante dicho período cuando sean atribuibles al desarrollo

# SLA de primera respuesta no superior a cuatro horas hábiles.

# Transferencia tecnológica y entrega de credenciales, repositorios, documentación, accesos, modelo de datos y código fuente.

# La recepción conforme y el pago final no extinguirán las obligaciones de garantía, soporte, seguridad, confidencialidad, propiedad intelectual ni corrección de errores.

# 9.4 Ejecución directa del servicio

# El proveedor adjudicado deberá ejecutar directamente los servicios contratados. No podrá ceder, transferir ni subcontratar total o parcialmente la ejecución del desarrollo, sin perjuicio de la contratación de servicios accesorios que no impliquen transferir a terceros la responsabilidad principal ni el desarrollo objeto de la contratación, cuando ello sea expresamente autorizado y resulte compatible con las Bases del Convenio Marco.

# El equipo presentado en la oferta deberá participar efectivamente en la ejecución del proyecto. Cualquier reemplazo deberá ser previamente autorizado por la contraparte técnica y contar con condiciones de formación y experiencia iguales o superiores a las del profesional reemplazado.

# 9.5 Propiedad Intelectual y Transferencia Tecnológica.

# Todo el software desarrollado específicamente para la presente contratación, incluyendo código fuente, scripts de base de datos, modelos de datos, interfaces de programación (API), configuraciones, documentación técnica, manuales, diagramas, artefactos de desarrollo y demás componentes generados durante la ejecución del contrato, será de propiedad del Servicio Local de Educación Pública Chiloé.

# El proveedor deberá entregar dichos elementos al término del proyecto, sin restricciones para su utilización, modificación, mantenimiento o evolución por parte del SLEP Chiloé, como parte de la transferencia tecnológica comprometida.

# Lo anterior no comprenderá herramientas, librerías o componentes de terceros preexistentes, los que podrán mantenerse sujetos a sus respectivas licencias, siempre que permitan el uso y mantenimiento normal de la solución por parte del SLEP Chiloé.

# 10. CRITERIOS DE EVALUACIÓN DE LAS OFERTAS

10.1 Modalidad de evaluación

La presente contratación utilizará la Modalidad N° 1: Cumplimiento de Requerimientos Técnicos Mínimos, conforme a las Bases del Convenio Marco para la adquisición de Servicios de Desarrollo y Mantención de Software, Servicios Profesionales TI e Infraestructura como Servicio.

La evaluación de las ofertas se efectuará en dos etapas sucesivas:

Evaluación técnica.

Evaluación económica.

La evaluación técnica se realizará mediante la calificación “Cumple” o “No cumple”, sin asignación de puntajes ni ponderaciones.

Para efectos de esta evaluación, los requerimientos técnicos mínimos comprenden la totalidad de las exigencias establecidas en las presentes Bases Técnicas y sus anexos, incluyendo el alcance funcional, la propuesta técnica, la capacidad técnica mínima del oferente, el equipo de trabajo mínimo requerido, la experiencia mínima exigida, el plazo de ejecución, los entregables, la garantía y los niveles de servicio, según corresponda.

La Comisión Evaluadora verificará únicamente el cumplimiento de dichos requisitos mínimos, sin efectuar comparaciones cualitativas entre las ofertas ni asignar puntajes por una mayor experiencia, un mayor número de profesionales o mejores características que las mínimas exigidas.

Solo pasarán a la evaluación económica aquellas ofertas que cumplan íntegramente todos los requerimientos técnicos mínimos establecidos en las presentes Bases Técnicas y sus anexos.

Bajo esta modalidad no se aplicarán criterios técnicos adicionales ni mecanismos de puntuación correspondientes a la Modalidad N.° 2.

10.2 Antecedentes obligatorios de la oferta

El oferente deberá presentar los siguientes antecedentes:

| Anexo | Antecedente |

| --- | --- |

| Anexo N° 5 | Declaración de aceptación y matriz de requerimientos funcionales y técnicos mínimos. |

| Anexo N° 6 | Propuesta técnica. |

| Anexo N° 7 | Capacidad Técnica Mínima del Oferente. |

| Anexo N° 8 | Carta Gantt, entregables, garantía y niveles de servicio. |

| Anexo N° 9 | Oferta económica. |

Los antecedentes complementarios, certificados y documentos de respaldo deberán encontrarse claramente identificados y referenciados en el anexo respectivo.

La omisión de antecedentes esenciales que impida verificar el cumplimiento de un requisito determinará la calificación “No cumple”, sin perjuicio de las aclaraciones formales que resulten procedentes conforme a la normativa vigente, siempre que estas no alteren, modifiquen o mejoren sustancialmente la oferta presentada.

10.3 Requerimientos técnicos mínimos

La Comisión Evaluadora verificará los siguientes requisitos:

| N° | Requerimiento técnico mínimo | Medio de verificación |

| --- | --- | --- |

| 1 | Aceptación íntegra del alcance funcional y de los requerimientos contenidos en las presentes Bases y sus Anexos 1 al 4. | Anexo N° 5 |

| 2 | Cumplimiento de la arquitectura, tecnologías, integraciones, seguridad, migración, pruebas y puesta en producción. | Anexo N° 6 y documentos de Respaldo |

| 3 | Cumplimiento del equipo mínimo y de la experiencia exigida al oferente y a sus profesionales. | Anexo N° 7 y documentación de respaldo. |

| 4 | Cumplimiento del plazo máximo, carta Gantt, entregables, garantía y niveles de servicio. | Anexo N° 8 y documentación de respaldo |

10.3.1 Aceptación íntegra del alcance

El oferente deberá aceptar y comprometer la ejecución completa de los cuatro componentes:

Sistema de Administración de Cargas Horarias.

Sistema de Control de Dotación.

Módulo PIE y Asistentes de la Educación.

Sistema de Control de Gestión.

Asimismo, deberá responder “Sí” en la totalidad de la matriz de requerimientos funcionales y técnicos mínimos.

La respuesta “Sí” significará que el oferente se compromete a analizar, desarrollar, configurar, integrar, probar, implementar y entregar el respectivo requerimiento dentro del precio y plazo ofertados.

No se exigirá que las funcionalidades se encuentren previamente desarrolladas al momento de presentar la oferta.

La respuesta “No”, la omisión de respuesta, el cumplimiento parcial o condicionado, la incorporación de exclusiones, reservas o cobros adicionales determinará la calificación “No cumple”.

10.3.2 Propuesta técnica

El oferente deberá presentar una propuesta técnica que permita verificar la forma en que abordará los siguientes ámbitos:

a) Arquitectura y tecnologías

La propuesta deberá contemplar, como mínimo:

- Aplicación web responsiva y arquitectura modular.

- Operación integrada de los cuatro componentes, compartiendo autenticación, catálogos comunes, modelo de datos y auditoría.

- Uso de PHP y/o Node.js.

- Base de datos MySQL.

- Despliegue en infraestructura AWS.

- Ambientes separados de desarrollo, pruebas y producción.

- Modelo de datos normalizado y documentado.

- Auditoría transversal de las operaciones.

El oferente deberá adjuntar un diagrama general de arquitectura.

b) Integraciones

La propuesta deberá describir el mecanismo general de integración con:

Clave Única.

FirmaGob.

Microsoft 365.

SharePoint.

Power BI.

SIGE.

FUDEI.

Integración con la plataforma Minga Educativa y de Gestión.

c) Seguridad y continuidad

La propuesta deberá considerar, como mínimo:

Control de acceso basado en roles.

Cifrado de comunicaciones y datos sensibles.

Gestión segura de credenciales.

Auditoría y trazabilidad.

Mitigación de vulnerabilidades.

Respaldos y procedimiento de restauración.

Separación de ambientes.

Protección de datos personales y sensibles.

Continuidad ante la indisponibilidad de plataformas externas.

d) Migración, pruebas y puesta en producción

La propuesta deberá describir:

estrategia de migración y validación de información;

pruebas unitarias;

pruebas de integración;

pruebas de seguridad;

pruebas de aceptación de usuarios;

procedimiento de subsanación de observaciones;

puesta en producción;

plan de contingencia o reversa.

La propuesta técnica será calificada como “Cumple” cuando aborde todos los ámbitos señalados, sea compatible con las exigencias institucionales y no contenga exclusiones, reservas, condicionamientos ni costos adicionales.

Será calificada como “No cumple” cuando omita un ámbito obligatorio, proponga una solución incompatible con la arquitectura institucional, excluya una integración requerida o no permita verificar razonablemente cómo se implementará la solución.

No se efectuará una comparación respecto de cuál propuesta es técnicamente mejor. La Comisión Evaluadora únicamente verificará el cumplimiento íntegro del estándar mínimo exigido.

10.4 Capacidad técnica mínima del oferente

10.4.1 Equipo mínimo requerido

El oferente deberá presentar, como mínimo, el siguiente equipo:

| Perfil | Cantidad | Experiencia mínima |

| --- | --- | --- |

| Jefe de proyecto | 1 | Participación como jefe, coordinador o función equivalente en, al menos, dos proyectos de desarrollo o implementación de software. |

| Desarrollador | 2 | Cada profesional deberá acreditar participación en, al menos, dos proyectos de desarrollo de aplicaciones web. |

| Profesional QA/Testing | 1 | Participación en, al menos, un proyecto de pruebas, control de calidad o aseguramiento de calidad de software. |

Los profesionales deberán corresponder a personas distintas y deberán participar efectivamente en la ejecución del proyecto.

Cada profesional deberá presentar:

Currículum.

Copia de título profesional o técnico, cuando corresponda.

Antecedentes verificables que permitan acreditar la experiencia mínima requerida.

La experiencia podrá acreditarse mediante certificados del empleador o mandante, contratos, órdenes de compra, actas de recepción conforme u otros antecedentes que permitan identificar al profesional, el proyecto y la función desempeñada.

El reemplazo de alguno de los profesionales durante la ejecución deberá ser previamente autorizado por la contraparte técnica. El reemplazante deberá acreditar condiciones de formación y experiencia iguales o superiores a las del profesional sustituido.

10.4.2 Experiencia mínima del oferente

El oferente deberá acreditar la ejecución satisfactoria de, al menos, dos proyectos similares, finalizados durante los últimos 48 meses contados desde la fecha de cierre de recepción de ofertas.

Se entenderá por proyecto similar aquel que contemple, al menos, dos de las siguientes características:

Desarrollo de aplicaciones web.

Flujos de trabajo y aprobación.

Gestión educativa, de personas o institucional.

Integración con sistemas o plataformas externas.

Automatización mediante API, servicios web o RPA.

Gestión documental.

Migración de información.

Reportería o inteligencia de negocios.

Auditoría y trazabilidad.

La experiencia deberá acreditarse mediante contratos, órdenes de compra, certificados del mandante, actas de recepción conforme u otros antecedentes verificables.

10.5 Plazo, entregables, garantía y niveles de servicio

El plazo máximo para la ejecución total del proyecto será de diez meses, contado desde la fecha establecida en la orden de compra o en el acta de inicio.

El oferente deberá presentar una carta Gantt que considere, al menos:

análisis y levantamiento;

diseño y arquitectura;

desarrollo de los cuatro componentes;

integraciones;

migración;

pruebas;

capacitación;

puesta en producción;

entrega del código fuente y documentación;

subsanación de observaciones previas a la recepción conforme.

Este requisito será calificado como:

Cumple: presenta un plazo igual o inferior a diez meses y una carta Gantt consistente con el alcance y los entregables.

No cumple: presenta un plazo superior a diez meses, omite la carta Gantt o presenta un cronograma sustancialmente incompatible con el alcance requerido.

El menor plazo ofertado no otorgará puntaje ni preferencia durante la evaluación técnica.

El oferente deberá comprometer, además, las siguientes condiciones mínimas:

| Condición | Mínimo exigido |

| --- | --- |

| Garantía posterior a la recepción conforme | 12 meses. |

| SLA de primera respuesta | Máximo 4 horas hábiles. |

| Corrección de errores atribuibles al desarrollo | Sin costo adicional. |

| Capacitación y transferencia tecnológica | Obligatoria. |

| Entrega de código fuente, repositorios, credenciales, manuales y documentación | Obligatoria. |

La recepción conforme y el pago final no extinguirán las obligaciones asociadas a la garantía, seguridad, confidencialidad, propiedad intelectual ni corrección de errores.

10.6 Resultado de la evaluación técnica

La Comisión Evaluadora utilizará la siguiente matriz:

| Requerimiento evaluado | Cumple | No cumple | Fundamento y referencia de la oferta |

| --- | --- | --- | --- |

| Aceptación íntegra del alcance |  |  |  |

| Propuesta técnica |  |  |  |

| Capacidad técnica mínima del oferente |  |  |  |

| Plazo, entregables, garantía y niveles de servicio |  |  |  |

Será declarada:

Técnicamente admisible: la oferta que obtenga la calificación “Cumple” en los cuatro requerimientos.

Técnicamente inadmisible: la oferta que obtenga la calificación “No cumple” en uno o más requerimientos.

Solo las ofertas técnicamente admisibles pasarán a la evaluación económica.

10.7 Evaluación económica

El oferente deberá presentar su oferta económica mediante el Anexo N° 9, indicando el precio base total por la ejecución íntegra del servicio, incluidos todos los impuestos, costos directos e indirectos.

El precio deberá incluir la totalidad de los costos necesarios para ejecutar el proyecto, incluyendo análisis, diseño, desarrollo, integraciones, migración, pruebas, documentación, capacitación, puesta en producción, soporte, garantía, licencias, traslados y cualquier otro gasto asociado al cumplimiento íntegro del contrato.

La plataforma aplicará al precio base el porcentaje de descuento vigente del proveedor para el tramo correspondiente del Convenio Marco, obteniéndose el precio final.

El único criterio económico será el precio final resultante.

Las ofertas técnicamente admisibles serán ordenadas de menor a mayor precio final y será seleccionada aquella que presente el menor valor.

La oferta económica no tendrá puntaje ni ponderación.

Las ofertas cuyo precio final, una vez aplicado el porcentaje de descuento vigente del Convenio Marco, supere el presupuesto máximo disponible de $60.000.000 (sesenta millones de pesos), IVA incluido, serán declaradas inadmisibles

10.8 Reglas de desempate

En caso de igualdad en el precio final, se aplicarán sucesivamente las siguientes reglas:

Menor precio base total.

Menor plazo total de ejecución ofertado.

Oferta ingresada primero en la plataforma, conforme a la fecha y hora registradas por el sistema.

10.9 Selección de la oferta

Será seleccionada la oferta que:

Cumpla íntegramente todos los requerimientos técnicos mínimos.

No supere el presupuesto máximo disponible.

Presente el menor precio final, después de aplicado el descuento vigente del Convenio Marco.

En caso de que el proveedor seleccionado desista de su oferta, no formalice la contratación o no entregue los antecedentes requeridos, el SLEP Chiloé podrá seleccionar al proveedor ubicado en el lugar siguiente del ranking económico, conforme a las Bases del Convenio Marco.

11. PRESUPUESTO DISPONIBLE

El presupuesto máximo disponible para la presente contratación asciende a la suma de $60.000.000 (sesenta millones de pesos), IVA incluido.

Las ofertas económicas deberán considerar todos los costos necesarios para la correcta ejecución del proyecto, incluyendo, entre otros, análisis, diseño, desarrollo, implementación, integración con sistemas existentes, migración de datos, pruebas, documentación técnica y de usuario, capacitación, soporte durante el período de garantía, licencias (si correspondieren), impuestos, traslados y cualquier otro costo asociado al cumplimiento íntegro del objeto de la contratación.

Las ofertas cuyo precio final, una vez aplicado el porcentaje de descuento vigente del Convenio Marco, supere el presupuesto máximo disponible de $60.000.000 (sesenta millones de pesos), IVA incluido, serán declaradas inadmisibles.

12.- FORMA DE PAGO

El pago del contrato se efectuará de manera parcial, contra la recepción conforme de los entregables comprometidos para cada etapa del proyecto, emitida por la Contraparte Técnica del Servicio Local de Educación Pública Chiloé.

Cada estado de pago estará condicionado a la aprobación de los productos, funcionalidades y documentación comprometidos para el hito correspondiente, de conformidad con la propuesta técnica adjudicada, la carta Gantt aprobada y los requerimientos establecidos en las presentes Bases.

Los pagos se efectuarán en cuatro (4) estados de pago equivalentes al veinticinco por ciento (25%) del valor total adjudicado, de acuerdo con el siguiente esquema:

| Estado de Pago | Entregable asociado | % Pago |

| --- | --- | --- |

| 1 | Plan maestro de ejecución y cronograma detallado; documento de arquitectura y modelo de datos (v1); habilitación de los ambientes de desarrollo y pruebas (QA). Núcleo operativo del sistema; implementación de instrumentos, indicadores, flujo de trabajo básico, autenticación mediante Microsoft 365, integración inicial con SharePoint y OneDrive; módulo de Establecimientos y módulo base correspondiente. | 25% |

| 2 | Implementación del Sistema de Control de Dotación, módulos de Dotación, Reemplazos, Talleristas SEP y Asistentes; integración del robot SIGE en ambiente de pruebas; funcionalidades de gestión de riesgos, avance, SLA, reportería avanzada y modelo para Power BI. | 25% |

| 3 | Implementación de los cuatro componentes en ambiente de pruebas o preproducción; integraciones configuradas; migración inicial; ejecución de pruebas unitarias y de integración; entrega de manuales preliminares y capacitación inicial. | 25% |

| 4 | Implementación completa en producción; migración final; ejecución satisfactoria de pruebas de aceptación y seguridad; subsanación de observaciones; capacitación final; entrega de código fuente, repositorios, credenciales, documentación, modelo de datos y manuales; emisión del acta de recepción conforme por la contraparte técnica e inicio del período de garantía. | 25% |

El último pago se efectuará contra la recepción conforme de la totalidad de la solución. El pago final no extinguirá las obligaciones correspondientes al período de garantía de 12 meses.

# 13. ANEXOS (DETALLE DE CADA MODULO)

| Anexo | Nombre | Descripción |

| --- | --- | --- |

| Anexo 1 | Requerimientos Funcionales — Sistema de Administración de Cargas Horarias | Documento de levantamiento funcional detallado: reglas de negocio, validaciones, vistas, campos, flujos y catálogos del Sistema de Cargas Horarias. |

| Anexo 2 | Requerimientos Funcionales — Sistema de Control de Dotación | Documento de levantamiento funcional detallado: módulos de dotación, robot SIGE, flujo de discrepancias, alertas, perfiles y reglas de negocio. |

| Anexo 3 | Requerimientos Funcionales — Módulo PIE y Asistentes de la Educación | Documento de levantamiento funcional detallado: Nómina NEE, Formulario 8162, robot FUDEI, asistentes de la educación y bases de datos requeridas. |

| Anexo 4 | Especificaciones Funcionales y Técnicas — Sistema de Control de Gestión (SCG) | Documento de levantamiento funcional detallado: instrumentos de gestión, módulos M1–M13, flujo de MV, semáforo, riesgos, informes y modelo de datos. |

ANEXO 1: Cargas Horarias

1. Contexto institucional y alcance

El SLEP Chiloé administra 179 establecimientos educacionales distribuidos en la provincia. Estos establecimientos presentan diversidad en tipo, modalidad, tamaño, condición territorial y fuentes de financiamiento. Actualmente, la gestión de cargas horarias se realiza en planillas Excel independientes, lo que genera errores, duplicidad de información, falta de trazabilidad y dificultad para consolidar reportes.

El Sistema de Administración de Cargas Horarias busca reemplazar ese proceso por una plataforma digital centralizada que automatice cálculos, valide reglas normativas y mantenga historial completo de cambios.

1.1 Tipos de establecimientos cubiertos

| Tipo | Requerimiento / particularidad |

| --- | --- |

| Prebásica (parvularia) | Kínder y Pre-Kínder. Excluida de la regla 60/40 de prioritarios. |

| Básica primer ciclo | 1° a 4° básico. Puede aplicar regla 60/40 si corresponde. |

| Básica segundo ciclo | 5° a 8° básico. |

| Media Científico-Humanista (HC) | 1° a 4° medio modalidad HC. |

| Media Técnico-Profesional (TP) | Especialidades técnicas. Requiere módulos diferenciados. |

| Educación Especial | Escuelas con atención exclusiva a estudiantes con NEE. |

| Aulas Hospitalarias | Funcionamiento en contexto de salud. Condiciones particulares de carga. |

| Educación de Adultos | Planes y jornadas diferenciadas según modalidad. |

| Educación en Contexto de Cárcel | Establecimientos dentro de recintos penitenciarios. |

| Unidocente | Un solo docente a cargo de todos los cursos. |

| Bidocente | Dos docentes para todos los cursos. |

1.2 Fuentes de financiamiento asociadas

| Fuente | Aplicación |

| --- | --- |

| Subvención General | Aplica a todos los establecimientos escolares. |

| SEP | Aplica a establecimientos con porcentaje significativo de estudiantes prioritarios o preferentes. |

| PIE | Aplica a establecimientos con estudiantes NEE registrados. |

2. Información base que debe registrarse por establecimiento

2.1 Identificación y datos generales

| Campo | Descripción |

| --- | --- |

| RBD | Código único del establecimiento, asignado por MINEDUC. Es el identificador principal del sistema. |

| Nombre del establecimiento | Nombre legal completo. |

| Comuna | Debe estar en el listado de comunas de la provincia de Chiloé. |

| Dirección y ubicación | Dirección física. Coordenadas geográficas si están disponibles para mapa comunal. |

| Tipo de establecimiento | Escuela, liceo, especial, hospitalaria, adultos, contexto de cárcel. |

| Modalidad | Científico-humanista, técnico-profesional, diferencial, adultos. |

| Condición especial | Unidocente, bidocente, aislamiento territorial, hospitalaria, cárcel. |

| Niveles que imparte | Listado de niveles educativos que ofrece: Pre-K, K, 1B, ..., 4M. |

| Director/a responsable | Nombre y RUN del director/a a cargo. Vinculado al módulo de funcionarios. |

2.2 Cursos y matrícula

Cursos activos: listado por nivel y letra. El sistema permite cursos combinados y multigrado.

Cursos activos: listado por nivel y letra (ej: 1°A, 1°B, 2°A). Admite cursos combinados y multigrado con justificación obligatoria.

Matrícula por curso: cantidad de estudiantes matriculados en cada curso.

Matrícula total: suma automática de todos los estudiantes por cursos.

Estudiantes prioritarios: cantidad por establecimiento y por curso.

Estudiantes preferentes: cantidad por establecimiento y por curso.

Estudiantes NEET y NEEP: cantidad por curso, se usa la información del módulo PIE

% de prioritarios: cálculo automático o carga desde base de datos para activar regla 60/40.

Profesor/a jefe por curso: cada curso debe permitir asignar un profesor/a jefe desde la nómina de docentes del establecimiento.

Jefatura de curso: campo obligatorio por cada curso activo que indica qué docente ejerce la jefatura. Un docente puede tener jefatura en más de un curso solo en casos justificados (unidocente/bidocente). El sistema debe alertar si un curso no tiene jefatura asignada al momento de enviar a validación.

Tipo de nivel por curso: el sistema diferencia automáticamente cursos de Parvularia (NT1/NT2) de cursos de Básica y Media para aplicar las reglas correspondientes a cada uno.

REGLA DE JEFATURA DE CURSO: Cada curso activo debe tener exactamente un docente asignado como Jefe/a de Curso. La asignación de jefatura es un campo de la ficha del curso, independiente de las horas lectivas. El sistema valida que ningún curso quede sin jefatura antes de permitir el avance a la etapa de validación técnica. Si un docente tiene jefatura de más de un curso, el sistema genera una advertencia (no bloqueante) salvo que el establecimiento sea unidocente o bidocente, en cuyo caso es informativa.

2.3 Programas activos

SEP activo: habilita módulo SEP y permite asignar horas con fuente SEP.

PIE activo: habilita módulo PIE y permite registrar equipo PIE.

Sin programa activo: el sistema bloquea la asignación de horas de esa fuente.

2.4 Estado del Proceso

Cada establecimiento tiene un estado que indica la etapa del proceso de elaboración de cargas horarias. Este estado avanza de manera controlada y solo ciertos perfiles pueden modificarlo

| Estado | Significado | Responsable del cambio |

| --- | --- | --- |

| Sin iniciar | El establecimiento está registrado pero aún no ha comenzado el ingreso. | Sistema |

| En carga | El Director ha comenzado el ingreso de la carga horaria. | Director/a |

| Con errores | El sistema detectó alertas bloqueantes que impiden avanzar. | Sistema automático |

| En revisión | El Director corrigió los errores y envía a revisión del SLEP. | Director/a |

| Observado | El nivel central devolvió con observaciones específicas. | Nivel Central SLEP |

| Subsanado | El Director corrigió las observaciones. | Director/a |

| Validado técnicamente | La UTP/ATPT aprobó la revisión técnica. | ATPT / UTP |

| Aprobado | La autoridad institucional aprobó formalmente. | Nivel Central / Dirección |

| Cerrado | Carga congelada como versión oficial. Cambios generan nueva versión. | Sistema automático |

2.5 Proporcionalidad de Horas (Docentes de Básica y Media)

Las reglas son normas que el sistema aplica automáticamente. Están parametrizadas: el administrador puede actualizarlas cuando cambie la normativa sin necesidad de modificar el sistema completo.

El sistema aplica dos esquemas de proporcionalidad, según la situación del establecimiento, conforme a los Arts. 69 y 80 del DFL N°1/1996 (MINEDUC) y el Art. Cuarto Transitorio de la Ley N°20.903:

| Concepto | Proporción 65/35 (Arts. 69 y 80, DFL N°1/1996) | Proporción 60/40 (Art. Cuarto Transitorio Ley 20.903) |

| --- | --- | --- |

| Cuando aplica | Establecimientos que NO tienen porcentaje suficiente de prioritarios para la regla 60/40. | Establecimientos con porcentaje de estudiantes prioritarios que activa esta regla (según decreto vigente). Solo para el Primer Ciclo (1° a 4° básico) |

| Horas lectivas (ejemplo 44 hrs contrato) | 41 horas pedagógicas en aula (≈ 65%). Las horas de contrato que se transforman en contrato por esta proporción son siempre Subvención General. | 35 horas pedagógicas en aula (≈ 60%). Igual que 65/35, las horas transformadas son Subvención General. |

| Regla SEP/PIE | Las horas SEP y PIE NO pueden ser las horas lectivas generadas por esta proporcionalidad. Son adicionales. | Ídem. Las horas SEP y PIE son adicionales y no corresponden a la proporcionalidad. |

| TABLA DE REFERENCIA: La tabla oficial de proporciones (horas de contrato → horas pedagógicas en aula, horas de colaboración, recreo y totales) para ambos esquemas (65/35 y 60/40) se incorporará como Anexo al presente documento. El sistema debe parametrizarla íntegramente, desde 1 hasta 44 horas de contrato. Fuente: Tabla MINEDUC 2019 entregada por SLEP Chiloé. |

| --- |

2.6 Reglas Específicas para Parvularia con JECD-NT (Decreto N°306/2007)

Cuando un establecimiento tiene cursos NT1 y/o NT2 con Jornada Escolar Completa Diurna (JECD-NT), el sistema activa un conjunto de reglas adicionales, distintas a las de básica y media. Estas reglas se basan en el Decreto N°306/2007 y las Orientaciones de la Subsecretaría de Educación Parvularia (2025).

2.6.1 Dotación mínima obligatoria por curso NT con JECD-NT

Educadora de Párvulos: 1 por curso NT. (NT1 1 educadora hasta 35 niños, NT2 1 Educadora hasta 45 niños) El sistema valida que cada curso NT tenga una Educadora asignada.

Técnico/a en Párvulos: 1 por curso NT. (NT1 1 técnico hasta 35 niños, NT2 1 técnico hasta 45 niños) El sistema valida que cada curso NT tenga un Técnico/a asignado. La ausencia genera alerta BLOQUEANTE.

Cuando el curso es heterogéneo (combinado) la cantidad de personal profesional y técnico será el que corresponda aplicar al niño o niña de menor edad dentro del grupo.

El sistema diferencia el rol de Educadora y Técnico/a en la grilla de carga horaria, con campos específicos para el nivel NT.

2.6.2 Horas semanales JECD-NT

La JECD-NT implica 38 horas semanales de 45 minutos cada una.

La organización del tiempo en NT NO se estructura por asignatura (como en básica/media), sino por PERÍODOS pedagógicos: momentos constantes y variables a lo largo del día.

El sistema NO asigna asignaturas curriculares (Lenguaje, Matemática, etc.) a los cursos NT. En cambio, registra PERÍODOS: 'Juego en sectores/rincones', 'Actividad variable o Proyecto', 'Juego libre', 'Corporalidad y movimiento', 'Almuerzo y hábitos higiénicos', 'Momento de encuentro', 'Momento de despedida', 'Cuenta cuentos u otra estrategia lectora'.

El sistema valida que la suma semanal de períodos no supere ni sea inferior a 38 horas pedagógicas.

2.6.3 Restricciones pedagógicas que el sistema debe resguardar

El Juego es una estrategia central se

Las experiencias deben incorporar convivencia, bienestar integral y lenguajes artísticos (plástico, visual, corporal y musical).

Se debe favorecer la expresión creativa, la sensibilidad y la apreciación estética.

Contribuye a ampliar los recursos comunicativos para la expresión de emociones y sentimientos.

Las experiencias deben vincular el establecimiento con el entorno local, el patrimonio territorial y las tradiciones culturales y familiares.

Potencian habilidades y funciones ejecutivas como la observación, indagación, exploración y resolución de problemas.

Contribuyen a la construcción de ambientes sustentables.

Promover el juego como mecanismo de participación para todos los niños y niñas.

Las actividades lúdicas deben ser accesibles, diversas y respetuosas de la individualidad y ritmos de aprendizaje

Juego estructurado y libre: la jornada debe incluir al menos dos bloques de juego libre distribuidos a lo largo del día. El sistema debe advertir si no están contemplados.

Transiciones fluidas: el sistema sugiere (informativo) que los períodos estén organizados para evitar esperas largas entre un momento y otro.

No fragmentación del juego: los bloques de juego no deben ser menores a 30 minutos continuos. El sistema advierte (no bloquea) si se registran bloques de juego de menos de este tiempo.

Diversidad de experiencias: la jornada debe incluir al menos: un momento de corporalidad/movimiento, un momento al aire libre o de exploración, y un momento de lenguaje artístico o lecto/escritura emergente. (Validación informativa).

Almuerzo: debe estar contemplado como período en la jornada JECD-NT.

Principios pedagógicos BCEP 2018: el sistema incluye en la ficha del curso NT un campo de texto libre para que el Director registre cómo la organización de la jornada visibiliza los principios pedagógicos de Educación Parvularia.

2.6.4 Proporcionalidad de horas para Educadoras de Párvulos

La proporcionalidad de horas de la Educadora de Párvulos se aplica conforme a la normativa vigente para docentes (DFL N°1/1996), utilizando la misma tabla de referencia 65/35 o 60/40 según corresponda. El sistema aplica la tabla MINEDUC según las horas de contrato de la Educadora asignada al curso.

2.6.5 Jefatura de curso en niveles NT

La jefatura de curso en cursos NT recae en la Educadora de Párvulos asignada al curso. El sistema asigna automáticamente la jefatura del curso NT a la Educadora registrada, salvo que se indique explícitamente otra designación con justificación.

2.7 Reglas de Funcionarios e Itinerancia

| Regla | Descripción | Tipo de Alerta |

| --- | --- | --- |

| Detección de itinerancia | Un funcionario se marca automáticamente como itinerante cuando tiene horas en más de un establecimiento. | Informativa |

| Compatibilidad horaria de itinerantes | Un funcionario itinerante NO puede estar asignado al mismo bloque en dos establecimientos distintos. | BLOQUEANTE |

| Desplazamiento territorial | Para establecimientos en aislamiento, el sistema considera tiempo de desplazamiento al validar compatibilidad de itinerantes. | Advertencia |

| Autorización docente / habilitación | Docentes sin título de la especialidad requieren autorización (habilitación). Máximo 3 por año. Alerta al superar 2 años con habilitación. | Advertencia |

| Idoneidad psicológica | El sistema registra si el funcionario tiene certificado vigente (campo sí/no con fecha). | Informativa |

| Bienios y años de servicio | Se actualizan automáticamente. Inciden en bienios y posibles reducciones de jornada. | Informativo |

| Horas sindicales | Los funcionarios con horas sindicales tienen reducción de carga. Se excluyen del cálculo disponible. | Advertencia |

| Docentes con 30 años de servicio | El sistema aplica reducción de horas lectivas cuando corresponde. | Informativo |

| Cursos combinados / multigrado | En establecimientos unidocentes/bidocentes se calculan horas proporcionalmente. Justificación obligatoria. | Informativa |

| Jefatura de curso | Cada curso debe tener exactamente un docente como Jefe/a de Curso. Si un docente tiene más de una jefatura, se genera advertencia (excepción: unidocente/bidocente). | Advertencia / Informativa |

3. Usuarios, permisos y vistas principales

Todas las aprobaciones finales y autorizaciones debe realizarlas la subdirectora de apoyo técnico pedagógico, sin embargo, ella puede derivar las aprobaciones dentro de un listado acotado de personas.

| Perfil | Puede ver | Puede hacer | Restricción |

| --- | --- | --- | --- |

| Administrador/a del sistema | Todo | Eliminar, parametrizar, configurar y administrar usuarios. | Sin restricciones. |

| Nivel Central SLEP | Todos los establecimientos | Aprobar, validar, observar y generar expedientes. | No elimina históricos. |

| UTP / ATPT Comunal | Establecimientos de su zona | Validar técnicamente, observar y subsanar. | No aprueba sin validar. |

| Gestión de Personas | Fichas de funcionarios vinculadas | Registrar y editar funcionarios. | Sin datos de estudiantes. |

| Coordinación PIE | Módulo PIE de establecimientos | Registrar equipo y validar suficiencia. | Sin fichas individuales NEE. |

| Director/a de Establecimiento | Solo su RBD | Ingresar, editar, revisar y enviar carga de su establecimiento. | No aprueba su propia carga. |

| Encargado/a de Establecimiento | Solo su RBD | Ingreso y edición según permiso del establecimiento. | No valida ni aprueba. |

| Usuario de Consulta | Dashboard y reportes públicos | Solo consulta y exportación permitida. | Solo lectura. |

3.1 Matriz de vistas por usuario

| Vista / Pantalla | Usuario principal | Uso |

| --- | --- | --- |

| Dashboard Ejecutivo | Nivel Central SLEP | Ver estado global del proceso, alertas, comunas, establecimientos, fuentes y avance. |

| Mapa Comunal | Nivel Central SLEP | Identificar estado territorial, establecimientos, jardines VTF y alertas por comuna. |

| Vista del Establecimiento | Director/a o Encargado/a | Trabajar el RBD propio: cursos, matrícula, carga, funcionarios, alertas, observaciones y envío. |

| Cursos y Matrícula | Director/a o Encargado/a | Registrar cursos activos, matrícula, prioritarios, preferentes, NEET, NEEP y profesor/a jefe por curso. |

| Plan de Estudio / JEC | Director/a, ATPT, UATP | Seleccionar plan indicativo o propio, modificar módulos y solicitar validación. |

| Carga por Asignatura | Director/a o Encargado/a | Completar la carga que alimenta automáticamente la vista por docente. |

| Carga por Docente | Director/a, Nivel Central, Gestión de Personas | Ver horas por docente, contrato, titularidad, cursos, asignaturas, alertas y disponibilidad. |

| Horario Docente / Curso | Director/a, Nivel Central | Visualizar horario frente a curso, detectar duplicidad, ventanas y disponibilidad. El horario debe considerar el tiempo no lectivo del docente. |

| Reportes | Todos según permiso | Generar reportes por establecimiento, comuna, funcionario, fuente, alertas y anexos. |

3.2. VALIDACIONES Y ALERTAS DEL SISTEMA

El sistema ejecuta validaciones automáticamente en cada momento de ingreso o guardado. Las alertas se clasifican en tres niveles:

| Nivel | Color | Descripción |

| --- | --- | --- |

| AZUL — Informativa | Informativa | El proceso puede continuar. Es un aviso que queda registrado en el expediente. |

| AMARILLO — Advertencia | Advertencia | Hay algo que debe revisarse. El proceso puede avanzar pero queda registrado. El Director debe justificar o confirmar. |

| ROJO — Bloqueante | BLOQUEANTE | Error crítico. El proceso NO puede avanzar al siguiente estado hasta corregirlo. |

3.3 Catálogo de Alertas por Módulo

| Alerta / Situación | Nivel | Acción requerida |

| --- | --- | --- |

| RBD con cursos activos sin jefatura de curso asignada | Rojo — Bloqueante | El establecimiento no puede pasar a validación sin que todos los cursos tengan jefe/a de curso. |

| Curso NT sin Educadora de Párvulos asignada | Rojo — Bloqueante | Todo curso NT con JECD-NT debe tener Educadora asignada. |

| Curso NT sin Técnico/a en Párvulos asignado | Rojo — Bloqueante | La dotación mínima JECD-NT exige Técnico/a por curso NT. |

| Horas lectivas superan el máximo según tabla de proporción | Rojo — Bloqueante | El total de horas pedagógicas en aula supera lo permitido para el contrato declarado. |

| Asignación de horas JUNJI a establecimiento escolar | Rojo — Bloqueante | Esta fuente es exclusiva de jardines VTF. |

| Asignación de horas SEP/PIE sin programa activo | Rojo — Bloqueante | El establecimiento no tiene ese programa habilitado. |

| Funcionario itinerante con choque de horario entre establecimientos | Rojo — Bloqueante | No puede estar en dos lugares al mismo tiempo. |

| Suma semanal de períodos NT diferente a 38 horas pedagógicas | Rojo — Bloqueante | La jornada JECD-NT debe totalizar exactamente 38 horas semanales de 45 min. |

| Docente con jefatura en más de un curso (excepto unidocente/bidocente) | Amarillo — Advertencia | Debe justificarse la doble jefatura. |

| Funcionario itinerante en establecimiento de aislamiento: desplazamiento no considerado | Amarillo — Advertencia | Revisar compatibilidad considerando tiempo de traslado. |

| Docente con habilitación (sin título) en más de 2 años consecutivos | Amarillo — Advertencia | Requiere revisión de la situación habilitante. |

| Docente con 3 o más habilitaciones en el año | Amarillo — Advertencia | Supera el máximo permitido. |

| Horas sindicales no descontadas del cálculo disponible | Amarillo — Advertencia | Pueden generar inconsistencias en el total de horas asignadas. |

| Jornada NT sin bloque de juego libre explícito | Amarillo — Advertencia | La JECD-NT debe incluir momentos de juego libre. |

| Bloque de juego libre menor a 30 minutos | Amarillo — Advertencia | Se recomienda bloques continuos de al menos 30 minutos. |

| Carga sin asignatura CRA (cuando corresponde) | Azul — Informativa | El establecimiento puede tener CRA (máximo 15 horas). Verificar si aplica. |

| Funcionario con idoneidad psicológica vencida | Azul — Informativa | El establecimiento debe gestionar la renovación del certificado. |

| Funcionario marcado como itinerante (primer registro) | Azul — Informativa | Se activan validaciones adicionales de compatibilidad. |

| Excepción de cursos combinados/multigrado activada | Azul — Informativa | El ajuste de cálculo de horas queda registrado en el expediente. |

4. Vista Nivel Central SLEP

4.1 Dashboard ejecutivo

- Debe presentar el estado global del proceso en tiempo real.

- Debe mostrar total de establecimientos, aprobados, observados y pendientes.

- Debe mostrar total de cursos activos y matrícula total desglosada por comuna.

- Debe mostrar cantidad de estudiantes prioritarios, preferentes, NEET y NEEP.

- Debe mostrar cantidad de establecimientos con SEP y PIE.

- Debe mostrar total de horas docentes y asistentes diferenciadas por fuente de financiamiento.

- Debe mostrar cantidad de funcionarios por cargo o estamento.

- Debe mostrar avance porcentual por comuna y por estado.

- Debe mostrar alertas críticas vigentes, tipo y establecimientos afectados.

- Debe incluir gráficos simples, semáforos, mapa comunal, filtros visibles y botón de exportación del resumen ejecutivo.

- Total de establecimientos (179) y jardines VTF (29), con cuántos están en cada estado del proceso.

- Total de cursos activos y matrícula total, desglosada por comuna.

- Cantidad de estudiantes prioritarios, preferentes, NEET y NEEP en el sistema.

- Cantidad de establecimientos con SEP activo y con PIE activo.

- Total de horas docentes y horas asistentes, diferenciadas por fuente de financiamiento.

- Avance porcentual del proceso por comuna y por estado.

- Alertas pendientes de resolución agrupadas por tipo y nivel.

- Establecimientos con cursos NT y estado de completitud de dotación JECD-NT.

- Fila superior: tarjetas de resumen con números grandes. Ejemplos: "179 establecimientos", "87 aprobados", "34 con alertas", "58 pendientes".

- Segunda fila: gráfico de barras con avance por comuna y gráfico de torta con distribución de horas por fuente de financiamiento.

- Botón de exportación del resumen ejecutivo en Excel o PDF.

4.2 Mapa comunal

- Debe mostrar las comunas de Chiloé con colores según porcentaje de avance.

- Al hacer clic en una comuna debe listar establecimientos con estado, matrícula y alertas principales.

- Debe incluir leyenda: verde aprobado, amarillo en proceso, rojo con errores o pendiente.

- Debe indicar establecimientos en aislamiento territorial con ícono especial.

- Debe filtrar por tipo de establecimiento, programa y estado.

4.3 Revisión, observación, validación y aprobación

- El Nivel Central puede revisar la carga de los establecimientos.

- Puede devolver con observaciones específicas.

- UTP/ATPT valida técnicamente planes de estudio, distribución de horas y consistencia pedagógica.

- La autoridad institucional aprueba formalmente la carga validada.

- Toda modificación posterior al cierre genera nueva versión.

- Ver el estado de todos los establecimientos simultáneamente con filtros por estado, tipo, condición especial, programa activo y comuna.

- Acceder a la ficha completa de cualquier establecimiento: datos maestros, cursos, matrícula, jefaturas de curso, dotación NT, carga horaria y alertas.

- Ingresar observaciones específicas a la carga horaria de un establecimiento y devolver a estado 'Observado'.

- Validar técnicamente (perfil ATPT/UTP) la carga horaria revisada.

- Aprobar formalmente la carga horaria validada (perfil Dirección / Nivel Central).

- Editar datos maestros de establecimientos: cursos, matrícula, funcionarios, programas activos.

- Gestionar usuarios del sistema: crear, editar y desactivar usuarios por perfil y por RBD.

- Actualizar parámetros normativos: proporciones, topes de horas, reglas SEP/PIE, planes de estudio MINEDUC.

- Importar o actualizar datos desde Excel con validación previa de errores.

- Ver el historial completo de cambios de cualquier establecimiento (auditoría inmutable).

- Generar reportes consolidados en Excel y PDF .

- Visualizar jefaturas de curso asignadas en todos los establecimientos y alertar sobre cursos sin jefe.

4.4 Perfiles de Usuario del Módulo Nivel Central

| Perfil | Descripción | Acciones principales |

| --- | --- | --- |

| Administrador del Sistema | Acceso total. Configura parámetros, gestiona usuarios, activa el año. | Configuración, parametrización, usuarios |

| ATPT / UTP Comunal | Valida técnicamente cargas de su asignación. Puede observar o aprobar etapa técnica. | Validación técnica, observaciones |

| Profesional Nivel Central | Puede revisar, observar y reportar. Sin permisos de aprobación final. | Revisión, observaciones, reportes |

| Director/a SLEP / Aprobador | Aprobación final de cargas validadas técnicamente. | Aprobación final |

5. Vista del Establecimiento / Director(a)

El módulo del Director/a es una interfaz separada del Módulo Nivel Central, diseñada exclusivamente para que el Director/a de cada establecimiento gestione la carga horaria de su propio RBD. El Director accede con sus credenciales institucionales y solo visualiza y gestiona la información de su establecimiento. No tiene acceso a datos de otros establecimientos.

PRINCIPIO FUNDAMENTAL DEL MÓDULO DIRECTOR: El Director/a es el responsable primario del ingreso, revisión y envío de la carga horaria de su establecimiento. El sistema debe facilitarle un entorno simple, claro y guiado que le permita realizar estas tareas sin ambigüedad, con información completa del estado de su proceso en todo momento.

5.1 Acceso y Autenticación

El Director accede con su correo institucional registrado en el sistema.

Al ingresar, ve únicamente la información de su establecimiento (RBD).

Si un Director es subrogante de más de un establecimiento, el sistema muestra un selector de establecimiento al inicio.

El sistema registra todos los accesos con fecha, hora y perfil.

5.2 Dashboard del Director

La pantalla de inicio del Director muestra, de forma visual y resumida, el estado completo de su establecimiento. Debe ser la primera pantalla que vea al ingresar al sistema.

- Descripción de la pantalla Dashboard del Director

- Nombre y RBD del establecimiento: Encabezado siempre visible. Con tipo de establecimiento, comuna, modalidad y condición especial (si aplica: unidocente, aislamiento, etc.).

- Estado actual del proceso: Indicador visual prominente (chip de color) con el estado actual: Sin iniciar / En carga / Con errores / En revisión / Observado / Subsanado / Validado / Aprobado / Cerrado.

- Etapa siguiente disponible: Indicación clara de cuál es la próxima acción que debe realizar el Director y quién debe hacerla (él o el SLEP).

- Resumen de alertas: Panel con conteo de alertas por nivel: cuántas ROJAS (bloqueantes), AMARILLAS (advertencias) y AZULES (informativas) tiene actualmente su carga. Acceso directo a verlas.

- Resumen de cursos: Tabla compacta: cursos activos, matrícula total, cursos con jefatura asignada vs. cursos sin jefatura. Cursos NT diferenciados.

- Resumen de dotación NT (si aplica): Si el establecimiento tiene cursos NT con JECD-NT: indicador de completitud de dotación (Educadoras y Técnicas asignadas vs. cursos NT activos).

- Resumen de funcionarios: Total de funcionarios ingresados en la carga: docentes, asistentes, itinerantes.

- Historial de observaciones: Panel que muestra las observaciones recibidas del nivel central, pendientes de subsanar, con fecha de recepción.

- Progreso del proceso: Barra de progreso visual mostrando en qué etapa del flujo (1-11) se encuentra el establecimiento.

5.3 Ficha de establecimiento

- Encabezado: RBD, nombre, comuna, tipo y estado actual con semáforo.

- Datos generales: tipo, modalidad, condición especial, director/a y niveles.

- Matrícula: total, por nivel y por curso; cantidad de prioritarios y preferentes.

- Cursos: debe permitir revisar cursos activos, combinados, multigrado y la asignación de profesor/a jefe por curso.

- Carga horaria: acceso a la grilla de carga, resumen de horas por fuente y alertas activas.

- Funcionarios: listado con cargo, horas asignadas y estado.

- SEP: si aplica, indica prioritarios, acciones PME y horas SEP.

- PIE: si aplica, muestra NEET/NEEP, equipo asignado y brecha.

- Alertas y observaciones: lista cronológica de alertas y respuestas.

- Barra de acciones: Editar carga, Observar, Validar y Exportar ficha.

- Indicador de versión y fecha de última modificación.

5.4 Gestión de Cursos y Matrícula (vista Director)

- Registrar o actualizar cursos activos por establecimiento, indicando nivel y letra.

- Registrar matrícula por curso y visualizar total automáticamente.

- Registrar estudiantes prioritarios, preferentes, NEET y NEEP por curso.

- Asignar profesor/a jefe por cada curso desde la nómina de docentes del establecimiento.

- Permitir cursos combinados y multigrado con campo de justificación obligatorio.

- Adaptar la interfaz según cantidad y tipo de cursos del establecimiento.

- Diferenciar cantidad de niveles y matrícula por nivel y por curso.

- Un nivel puede tener más de un curso, ejemplo 1°basico A y 1°básico B.

- Ver el listado de cursos activos con nivel, letra, matrícula, jefatura de curso asignada y tipo (regular / combinado / multigrado / NT).

- Editar la matrícula por curso y actualizar el total automáticamente.

- Registrar o actualizar la cantidad de estudiantes prioritarios, preferentes, NEET y NEEP por curso.

- Asignar jefatura de curso: seleccionar qué docente ejerce la jefatura de cada curso desde un desplegable de funcionarios activos. CAMPO OBLIGATORIO antes de enviar a validación.

- Para cursos NT: asignar la Educadora de Párvulos y el/la Técnico/a en Párvulos (ambos obligatorios con JECD-NT). El sistema asigna automáticamente la jefatura del curso NT a la Educadora.

- Activar cursos combinados o multigrado con campo de justificación obligatorio.

- Visualizar el % de prioritarios calculado automáticamente y si aplica la regla 60/40.

5.5 Ingreso de Carga Horaria (vista Director)

La grilla de ingreso de carga horaria es el núcleo del módulo del Director. Su estructura se adapta automáticamente según el tipo de establecimiento y los niveles activos.

5.5.1 carga para establecimientos de Prebásica, Básica y/o Media

Filas: un funcionario por fila (nombre completo, tipo de contrato T/C, horas de contrato).

Sub-filas: los cursos en que ese funcionario tiene horas asignadas (ej: I° Medio, II° Medio, etc.).

Columnas: asignaturas del plan de estudios correspondiente al tipo y nivel del establecimiento. Las columnas se generan automáticamente según el plan MINEDUC asociado al RBD.

Columnas de totales automáticos: total horas lectivas, horas según proporción (65/35 o 60/40), horas trabajo colaborativo PIE, horas directivas, horas otras funciones (Art. 69), total horas.

Campo 'Especificar horas otras funciones': texto libre para describir el uso de horas Art. 69.

El Director puede importar desde Excel la grilla o ingresar manualmente celda a celda.

La grilla valida en tiempo real que no se supere el tope de horas lectivas según la tabla de proporción.

Botón "Importar Excel": abre el asistente de importación desde planilla.

Botón "Agregar fila": agrega una fila vacía al final de la tabla.

Botón "Guardar": guarda los cambios sin cambiar el estado de la carga.

Botón "Validar": ejecuta todas las validaciones y muestra el informe de alertas.

Botón "Exportar": descarga la grilla en Excel o como reporte PDF.

Filtros en la parte superior: por establecimiento, funcionario, cargo, fuente, estado y alerta.

Buscador rápido por nombre o RUN del funcionario.

5.5.2 carga horaria para cursos NT con JECD-NT

La carga horaria de parvularia es diferente a la de básica/media:

Filas: Educadora de Párvulos y Técnico/a en Párvulos, identificados por curso NT.

Columnas: PERÍODOS de la jornada JECD-NT (no asignaturas), conforme a la estructura sugerida por la Subsecretaría de Educación Parvularia 2025: Juego en sectores/rincones, Momento de encuentro, Actividad variable o Proyecto, Juego libre (dos bloques diferenciados), Corporalidad y movimiento, Hábitos higiénicos y Almuerzo, Cuenta cuentos u otra estrategia lectora, Momento de despedida.

El Director registra la duración en minutos de cada período por día de la semana.

El sistema totaliza automáticamente las horas semanales y valida contra las 38 horas pedagógicas de 45 minutos.

Campo de texto libre: descripción de cómo la organización de la jornada respeta los principios pedagógicos BCEP 2018.

5.5 Alertas y observaciones del establecimiento

El establecimiento revisa alertas informativas, advertencias y bloqueantes.

Debe corregir errores bloqueantes antes de avanzar.

Debe registrar observaciones dentro de cada funcionario cuando corresponda.

Debe responder observaciones del Nivel Central y subsanar dentro del flujo del sistema.

Cuando el director/a presione enviar, debe quedar registrado que es responsable del envío de la información.

El Director tiene acceso a un panel de alertas específico de su establecimiento:

Lista de alertas ordenadas por nivel (ROJAS primero, luego AMARILLAS, luego AZULES).

Cada alerta muestra: descripción del problema, campo o funcionario afectado, y acción requerida para resolverla.

El Director puede hacer clic en cada alerta para ir directamente al campo que debe corregir.

Al corregir una alerta ROJA o AMARILLA, el Director debe registrar una observación explicando la corrección.

El sistema re-ejecuta las validaciones automáticamente después de cada corrección.

Una vez sin alertas ROJAS, el Director puede enviar la carga a revisión del nivel central.

5.6 Respuesta a Observaciones del Nivel Central

Cuando el nivel central devuelve la carga con observaciones (estado 'Observado'), el Director recibe una notificación en su dashboard. Desde su módulo puede:

Ver el listado de observaciones ingresadas por el nivel central, con descripción, campo afectado y fecha.

Ir directamente al campo observado para corregirlo.

Registrar la subsanación: campo de texto obligatorio explicando qué se corrigió y por qué.

Adjuntar documentos de respaldo si se requiere (ej: resolución, oficio).

Una vez subsanadas todas las observaciones, enviar nuevamente al nivel central (estado 'Subsanado').

5.7 Seguimiento del Estado del Proceso

El Director puede ver en todo momento:

Estado actual de su carga horaria (chip de color con nombre del estado).

Historial de estados: cuándo fue cada cambio de estado y quién lo realizó.

Etapa siguiente: indicación de qué acción está pendiente y de quién depende (Director o SLEP).

Historial de versiones: si ya hubo versiones anteriores (modificaciones post-aprobación), puede verlas pero no editarlas.

Registro de todos los cambios realizados a su carga, con fecha, hora y usuario.

5.8 Pantallas del Módulo Director — Descripción Funcional

| Pantalla | Función | Contenido principal |

| --- | --- | --- |

| 1. Dashboard / Inicio | Al ingresar al sistema | Estado del proceso, alertas activas, resumen cursos, jefaturas, dotación NT (si aplica), observaciones pendientes. Acceso directo a cada sección. |

| 2. Mis Cursos | Gestión de cursos | Listado de cursos activos con matrícula, jefatura asignada, tipo de curso. Edición de matrícula, asignación de jefaturas, activación de cursos combinados. Para NT: asignación de Educadora y Técnica. |

| 3. Carga Horaria | Ingreso y edición | Grilla adaptada al tipo de establecimiento. Básica/Media: funcionario + asignatura + curso + totales. NT: Educadora + Técnico + períodos JECD-NT. Importación desde Excel disponible. |

| 4. Horarios | Verificación de horarios | Vista semanal por funcionario. Detección de conflictos de horario. Exportación a PDF. |

| 5. Alertas | Revisión y corrección | Panel de alertas ordenadas por nivel (ROJO, AMARILLO, AZUL). Acceso directo al campo con error. Registro obligatorio de correcciones. |

| 6. Observaciones del SLEP | Respuesta a observaciones | Lista de observaciones del nivel central. Acceso al campo observado. Registro de subsanación y adjunto de respaldo. |

| 7. Estado del Proceso | Seguimiento del proceso | Historial de estados con fechas y responsables. Barra de progreso visual del flujo 1-11. Historial de versiones anteriores. |

| 8. Mis Funcionarios | Gestión de funcionarios | Listado con datos de contrato, horas asignadas, fuente de financiamiento, itinerancia y jefaturas de curso asignadas. |

| 9. Reportes | Reportería propia | Carga horaria consolidada, resumen por funcionario, dotación NT, jefaturas de curso. Exportable en PDF y Excel. |

6. Vista Plan de Estudio, JEC y módulos

Cada establecimiento tiene un plan de estudio particular que define cursos, niveles, cursos combinados o más de un curso por nivel.

El sistema debe asociar planes de estudio MINEDUC que correspondan según niveles y modalidad.

También se puede cargar planes de estudio propios, cursos y niveles (carga masiva)

Debe permitir planes propios autorizados, por ejemplo más horas de inglés, con justificación documentada.

Debe permitir seleccionar plan indicativo y luego modificar módulos.

Debe tener listado de módulos e ir actualizando el plan.

Debe considerar módulos de plan diferenciada de Técnico Profesional por ejemplo y de cualquier otro nivel (rompe estructura de curso; puede haber más de un docente para un mismo curso que funciona en el mismo horario pero en paralelo)

Los planes de estudio se entregarán a la empresa en formato Word, Excel y PDF y deben ser cargados al sistema de cada establecimiento.

El usuario establecimiento puede incorporar más módulos, pero debe validarlos el ATPT y luego ratificarlos la Subdirectora UATP.

La pestaña de plan de estudio por establecimiento debe contener la resolución (archivo), el cual puede actualizarse año a año

El plan de estudio, así como los niveles y cursos pueden ser modificados manualmente, mientras solicite autorización al ATPT y la subdirectora lo aprueba.

Se pueden incorporar más módulos o talleres JEC de forma manual, sin embargo el establecimiento debe solicitarlo mediante la plataforma y como autorización al ATPT y la subdirectora lo aprueba.

Si las horas ingresadas en carga horaria no coinciden con el plan de estudio, debe informar alerta indicando asignatura y error, y no permitir avanzar sin corregir carga o plan.

Si se desea corregir el plan de estudio, debe enviar solicitud al ATPT para validación y autorización final de Subdirectora UATP.

Las horas de plan de estudio siempre son subvención general.

6.1 JEC, talleres y ruptura de estructura de curso

Cada establecimiento debe tener cargada en el sistema su Resolución de aprobación Jornada Escolar Completa

El horario del establecimiento debe cumplir el plan de estudio que incorpora apartado de talleres JEC dentro del período del plan de estudio.

Los talleres JEC pueden romper la estructura de curso: por ejemplo módulos paralelos o distintos profesores haciendo clases en paralelo.

Actividades o talleres extraprogramáticos fuera del plan de estudio generalmente pueden ser SEP.

Las horas fuera del plan de estudio deben poder definir fuente de financiamiento.

Agregar columna de talleres lectivos / módulos diferenciados.

El sistema debe permitir cargar, en formato PDF, la resolución y el oficio de modificación (una o la otra y puede ser ambos) que respalda los talleres de libre disposición declarados en la carga horaria del establecimiento. Este documento es obligatorio para que el registro de talleres quede en estado validado: sin él, el sistema mantendrá los talleres como pendientes de validación. Una vez cargado, un usuario revisor habilitado (ATPT o encargado SUATP) debe verificar manualmente que los talleres y las horas declaradas en el documento coincidan con lo registrado en el sistema, registrando el resultado como Aprobado, Observado o Rechazado. Toda acción queda registrada en auditoría con usuario, fecha y hora.

7. Vista Carga Horaria por Asignatura

El módulo debe indicar “carga por asignatura” y “carga por docente”.

La vista que el establecimiento debe completar o modificar es “carga por asignatura”.

La vista “carga por docente” debe actualizarse automáticamente desde la carga por asignatura.

El formato debe estar dividido por cursos y asignaturas.

Debe separar secciones: plan de estudio, horas otras funciones, horas PIE y horas directivas.

Debe tener tres sumas: plan de estudio, horas extras (SEP, PIE y directivos) y suma total.

Para horas de plan de estudio debe sumar horas pedagógicas y convertir a horas de contrato.

Las horas CRA y otras funciones no van dentro del plan de estudio.

Las horas de otras funciones, PIE y directivas se incorporan como horas de contrato y no requieren conversión 65/35 o 60/40.

La transformación 65/35 o 60/40 aplica solo a horas de plan de estudio. El plan de estudio ingresa horas aula (HA) de 45 minutos, posterior a eso se deben transformar a horas de contrato según tabla de conversión de horas. Para los casos de establecimiento con porcentaje superior a 80% de estudiantes prioritarios, los cursos de 1° básico a 4°básico se calculan con proporción 60-40, todo el resto de los niveles es 65-35.

Las horas pedagógicas deben considerar la columna “Horas Lectivas (HA)” y no “Horas Lectivas (HC)” de la tabla de proporciones.

Para cálculo de horas de contrato debe considerar la columna “Horas Cronológicas de Contrato del Profesor”.

Debe alertar si en algún curso sobran o faltan horas según plan de estudio separado por nivel.

Para horas PIE, debe actualizarse con el módulo PIE; en primera instancia puede cargarse manualmente.

Debe permitir seleccionar docentes desde la lista y también contar con opción “docente requerido” cuando no se cuente con el nombre del docente y se deba contratar a alguien nuevo.

8. Vista Carga Horaria por Docente

El sistema debe permitir registrar la carga horaria de forma diferenciada según el tipo de función desempeñada, contando con módulos específicos para directivos, educadoras de párvulos, docentes de aula y docentes diferenciales, dado que cada estamento tiene responsabilidades y distribuciones horarias distintas.

El sistema debe identificar la calidad contractual de las horas asignadas a cada docente, distinguiendo entre horas titulares y horas a contrata dentro de su carga horaria.

Las horas de libre disposición del plan de estudios deben ser editables, permitiendo que el establecimiento registre el nombre del taller correspondiente y la cantidad de horas asignadas a cada uno.

El sistema debe incorporar la proporcionalidad de horas lectivas y no lectivas que corresponde a cada docente, permitiendo seleccionar la proporción aplicable. Debe considerar especialmente los casos en que el establecimiento supera el 80% de estudiantes prioritarios en primer ciclo, situación que puede modificar la distribución horaria. Para orientar esta selección, el sistema debe mostrar el porcentaje de estudiantes prioritarios en primer ciclo del establecimiento.

El sistema debe contemplar dentro del plan de estudios las asignaturas Lengua y Cultura de los Pueblos Originarios Ancestrales para 1° a 6° año básico, y Lengua Indígena para 7° y 8° año básico, según corresponda al plan de estudios vigente del establecimiento.

El sistema debe permitir registrar si un docente tiene asignada jefatura de curso, vinculando esta función al curso correspondiente dentro de su carga horaria semanal.

Debajo de la carga horaria debe ir un cuadro por docente o funcionario/a con la cantidad de horas de contrato según carga descrita, incluyendo horas actuales titulares/contrata.

Cuando se asignen horas con fuente de financiamiento SEP a un docente, el sistema debe requerir obligatoriamente la indicación de la función que el docente cumple en esas horas, seleccionable desde un catálogo configurable (agregar otra que sea editable). Adicionalmente, el sistema debe registrar la cantidad de horas cronológicas que el docente realiza en Educación Básica y en Educación Media de forma desagregada, dado que esta distinción es necesaria para el cálculo y procesamiento del pago correspondiente.

Debe indicar si el docente es titular o contrata, y las horas actuales 2026 de contrata y titular.

Debe indicar horas aula, horas de contrato, por asignatura, total global y horas titulares.

Debe listar horas por curso.

Debe considerar nombre del profesor, horas titulares de contrato y bloquear cuando se exceda la cantidad de horas titulares (un docente no puede tener más horas que las titulares, a no ser que se solicite autorización al nivel central que siempre es al ATPT y luego a la subdirectora de UATP)

Si se hace clic en botón más (+), debe desplegar asignaturas y horas por curso.

Debe permitir conocer exactamente cuántas horas pedagógicas y de contrato tiene una persona.

Debe permitir saber cuántas horas disponibles tiene una persona para ir a otro establecimiento.

Debe mostrar las ventanas o espacios muertos que tiene.

Debe mostrar las horas PIE de asistentes profesionales y definir si corresponde fuente PIE o SEP.

Debe permitir comentarios u observaciones dentro de cada funcionario.

Debe identificar itinerantes según cantidad de establecimientos.

Debe mostrar horas sindicales, convenios colectivos, horas extra o restricciones con doble clic o despliegue.

Debe registrar horas titulares, horas contrata, titularidad, horas de contrata y uso primero de horas titulares y luego contrata si fuera necesario.

Debe alertar y bloquear aumento de horas de contrato por sobre horas titulares, permitiendo solicitud justificada con oficio PDF para autorización o rechazo de Subdirectora UATP.

Debe considerar quienes están con autorización docente e indicar la cantidad de años que mantiene esta característica. Así mismo debe alertar cuando cuente con 3 o más años con este proceso.

Datos básicos: RUN, nombre, cargo, estamento, calidad jurídica.

Indicador de itinerante si tiene más de un establecimiento asignado.

Tabla de asignaciones: establecimiento, asignatura/función, horas lectivas, horas no lectivas, fuente de financiamiento.

Resumen: total horas contrato, total horas lectivas, total horas no lectivas, proporción actual.

Semáforo de proporción 65/35 o 60-40: verde si está bien, rojo si no cumple.

Los docentes que realicen trabajo en establecimientos con mas de 80% de alumnos prioritarios, tienen una proporción horaria de 60-40 solo de 1°básico a 4° básico, el resto de los cursos (5° hacia arriba) tienen proporción 65-35, por lo que hay que hacer la distinción entre estas horas

Horario semanal en vista tipo calendario: bloques ocupados por día.

Sección de alertas activas del funcionario.

Historial de cambios del registro del funcionario.

Botón "Exportar ficha del funcionario" en PDF.

Además debe tener la cantidad de horas lectivas, horas de contrato, horas titulares y horas de contrata, además un botón donde se pueda hacer clic y se despliegue las horas por asignatura y curso en detalle.

8.1 Ejemplo de despliegue por docente

| Dato | Dato | Dato | Ejemplo | Ejemplo | Ejemplo |

| --- | --- | --- | --- | --- | --- |

| Nombre Completo Docente | Nombre Completo Docente | Nombre Completo Docente | ORDENES MURA GINETTE DEL ROSARIO | ORDENES MURA GINETTE DEL ROSARIO | ORDENES MURA GINETTE DEL ROSARIO |

| Tipo de Contrato | Tipo de Contrato | Tipo de Contrato | Titular | Titular | Titular |

| Horas contrato titulares | Horas contrato titulares | Horas contrato titulares | 42 | 42 | 42 |

| Despliegue (+) | Despliegue (+) | Despliegue (+) | Muestra cursos, asignaturas y horas asociadas. | Muestra cursos, asignaturas y horas asociadas. | Muestra cursos, asignaturas y horas asociadas. |

| Asignatura / Curso | I° Medio A | II° Medio A | II° Medio B | III° Medio C | IV° Medio A |

| Lengua y Literatura | 6 | 6 | 6 |  | 6 |

| Tutoría Académica (Orientación) | 2 |  |  |  |  |

| Filosofía |  |  |  | 4 | 4 |

9. Vista Horarios

Debe existir horario de docente y horario por curso.

Debe permitir autonomía para ingresar horario de clases, considerando que no todas las clases comienzan a las 8:00.

Debe registrar horarios de funcionarios de atención frente a curso.

El horario de funcionarios solicitado es solo frente a curso, no horario de entrada y salida.

Debe hacer coincidir horarios y detectar duplicidad de horas.

Debe facilitar reemplazos.

Debe considerar inicio de clases de los establecimientos.

Debe identificar ventanas y espacios muertos.

En itinerantes, debe revisar que no exista choque de horario entre establecimientos.

Visualizar el horario semanal de cada funcionario: qué días y qué horas está asignado en qué curso/asignatura.

El sistema detecta automáticamente conflictos de horario (dos asignaciones al mismo bloque) y los marca como alertas ROJAS.

Para funcionarios itinerantes: el sistema muestra también las asignaciones en otros establecimientos para verificar compatibilidad.

El Director puede imprimir o exportar el horario de su establecimiento en PDF.

El sistema debe contar con un apartado específico para registrar y clasificar las horas no lectivas de cada docente, permitiendo asociar cada bloque a una función predefinida seleccionable desde un catálogo configurable. Las funciones a considerar son: planificación de clases, preparación de material, adecuaciones curriculares, evaluación de aprendizajes, trabajo colaborativo, atención de apoderados, consejo de profesores y preparación para Evaluación Docente (Dentro del Horario).

Los bloques horarios deben poder configurarse de acuerdo con la jornada real de cada establecimiento, considerando la hora de ingreso, la hora de salida y los recreos definidos internamente.

10. Reglas de cálculo, proporcionalidad y financiamiento

10.1 Proporcionalidad y conversión

| Regla | Descripción | Criticidad |

| --- | --- | --- |

| 65/35 | Todo docente debe destinar al menos 65% a horas lectivas y 35% a horas no lectivas. El sistema calcula y alerta si no se cumple. | Bloqueante |

| 60/40 primer ciclo básico | Cuando el establecimiento supera 80% de estudiantes prioritarios en primer ciclo básico, se ajusta a 60% lectivo y 40% no lectivo. Solo cursos 1° a 4° básico; si tiene horas desde 5° básico hacia arriba aplica 65/35. | Advertencia + ajuste automático + bloqueante |

| Prebásica excluida 60/40 | Pre-Kínder y Kínder nunca están sujetos a regla 60/40 aunque el establecimiento supere 80% prioritarios. | Bloqueante |

| Cursos combinados 60/40 1° a 6° | Establecimientos con cursos combinados con 60/40 de 1° a 6° deben tener la misma proporción cuando el establecimiento tenga mas de 80% de estudiantes prioritarios | A definir / validar |

| Conversión de horas | El usuario ingresa horas pedagógicas; el sistema calcula horas cronológicas y horas de contrato según tabla vigente. | Automático |

| Reducción de horas lectivas | Docentes con más de 30 años de servicio pueden reducir carga horaria cuando existe solicitud y aprobación de GDP. Se ajusta al año siguiente. | Informativa / validar |

| Tope 44 horas | Restricción de no más de 44 horas de contrato para docentes y asistentes, revisando todos los establecimientos. | Bloqueante |

10.2 Financiamiento

La fuente JUNJI nunca puede asignarse a establecimientos escolares; es exclusiva de jardines VTF.

SEP y PIE solo pueden asignarse a establecimientos con esos programas activos.

Las horas SEP y PIE de trabajo colaborativo no pueden ser horas lectivas transformadas por proporcionalidades 60/40 o 65/35.

Son horas subvención general todas las horas lectivas que se transforman en horas de contrato por proporcionalidades 60/40 o 65/35 que están dentro del plan de estudio.

Las horas de docentes diferenciales si aplica el 60/40 y el 65/35, sin embargo estas se calculan en el módulo PIE.

La subvención general está disponible para todos los establecimientos escolares.

El sistema permite que un docente esté en más de un establecimiento, por lo que debe sumar todas sus horas en cada uno de ellos y no supere las 44 horas. Se denomina docente itinerante.

Debe existir opción de agregar columnas de horas SEP con acceso restringido y posterior validación de SUATP.

Debe existir apartado de horas SG, SEP y PIE con acceso restringido.

Debe existir módulo según distribución presupuestaria SG, SEP y PIE con acceso restringido.

11. Validaciones y alertas

| Alerta / Validación | Módulo | Nivel |

| --- | --- | --- |

| Docente con más de 44 horas | Funcionarios / Carga | Bloqueante |

| Funcionario itinerante detectado | Funcionarios | Informativa |

| Choque de horario: mismo funcionario en mismo bloque | Carga horaria / Horarios | Bloqueante |

| Horas aula insuficientes | Carga horaria | Bloqueante |

| Regla 60/40 no aplicada cuando corresponde | SEP / Carga | Bloqueante |

| Regla 60/40 aplicada incorrectamente en prebásica | SEP / Carga | Bloqueante |

| Horas SEP asignadas sin acción PME vinculada | SEP | Bloqueante |

| Horas PIE asignadas sin NEET/NEEP registrados | PIE | Advertencia |

| Asignatura inválida para el nivel declarado | Planes de estudio | Bloqueante – solicita autorización ATT/SUATP |

| Fuente JUNJI asignada a establecimiento escolar | Financiamiento | Bloqueante |

| Fuente SEP/PIE asignada a establecimiento sin programa activo | Financiamiento | Bloqueante |

| Establecimiento con carga incompleta al cerrar período | Carga horaria | Bloqueante |

| Error en importación Excel: columna faltante o formato incorrecto | Importación | Bloqueante |

| RBD no registrado al importar | Importación | Bloqueante |

| Funcionario duplicado en la misma carga horaria | Importación | Advertencia |

| Docente con habilitación por más de 2 años consecutivos | Funcionarios | Advertencia |

| Convenio sindical: carga supera lo permitido | Funcionarios | Advertencia |

| Horas CRA superiores al máximo permitido de 15 horas | Carga horaria | Advertencia |

| Plan propio no justificado | Planes de estudio | Advertencia |

| Curso sin profesor/a jefe asignado | Cursos / Establecimiento | Requerimiento de asignación por curso |

12. Flujo de trabajo

| Etapa | Nombre | Responsable | Descripción |

| --- | --- | --- | --- |

| 1 | Configuración Anual | Administrador del sistema | Activa el año de proceso, fija parámetros normativos (proporciones, topes, reglas SEP/PIE), carga planes de estudio MINEDUC actualizados. Habilita el ingreso para los establecimientos. Resultado: año activo con parámetros fijados. |

| 2 | Actualización de Datos Maestros | Gestión de Personas / Directores | Se actualizan datos base: establecimientos, cursos, matrícula (incluye jefatura de curso), funcionarios, contratos y fuentes de financiamiento. Puede hacerse manualmente o importando desde Excel. Resultado: datos maestros completos y validados. |

| 3 | Ingreso de Carga Horaria | Director/a de establecimiento | El Director ingresa su carga horaria anual desde su módulo: qué funcionario, en qué curso/período, cuántas horas pedagógicas, de qué fuente de financiamiento. En NT: ingresa períodos de jornada en vez de asignaturas. Puede importarse desde Excel o ingresarse directamente. Resultado: estado 'En carga'. |

| 4 | Validación Automática | Sistema (automático) | Al guardar, el sistema ejecuta todas las validaciones configuradas: proporción 65/35 o 60/40, tope de horas, regla 60/40 SEP, horas SEP con PME, horas PIE con NEE, compatibilidad horaria, dotación NT, jefaturas de curso. Resultado: alertas clasificadas en informativas, advertencias y bloqueantes. |

| 5 | Revisión y Corrección | Director/a de establecimiento | El Director revisa alertas, corrige errores y registra observación por cada corrección. Si hay alertas BLOQUEANTES no puede avanzar. Resultado: estado 'En revisión'. |

| 6 | Observación desde Nivel Central | UTP / Nivel Central SLEP | El nivel central revisa y puede devolver el expediente con observaciones específicas. Resultado: estado 'Observado'. El Director recibe notificación en su módulo. |

| 7 | Subsanación | Director/a de establecimiento | El Director corrige las observaciones y registra la subsanación desde su módulo. Resultado: estado 'Subsanado'. |

| 8 | Validación Técnica (ATPT/UTP) | ATPT / UTP | La UTP revisa en detalle: planes de estudio, distribución de horas, consistencia pedagógica, jefaturas de curso, dotación NT. Toda modificación de aumento/reducción de horas pasa por el ATPT comunal. Resultado: estado 'Validado técnicamente'. |

| 9 | Aprobación Final | Nivel Central SLEP / Dirección | La autoridad institucional aprueba formalmente la carga horaria validada. Resultado: estado 'Aprobado'. |

| 10 | Cierre y Congelamiento | Sistema (automático) | La carga queda congelada como versión oficial. Cualquier cambio posterior genera una nueva versión. Resultado: expediente oficial generado. Estado 'Cerrado'. |

| 11 | Modificaciones durante el año | Director/a → ATPT → Nivel Central | Si se necesita modificar la carga, el Director solicita la modificación por plataforma (queda trazabilidad). El ATPT valida. Se crea nueva versión manteniendo la anterior como histórico. |

13. Reportes

| Reporte | Descripción | Formato |

| --- | --- | --- |

| Reporte institucional general | Resumen de todos los establecimientos: estado, horas, funcionarios y alertas. | Excel / PDF |

| Reporte por comuna | Establecimientos, matrícula, horas y avance agrupados por comuna. | Excel / PDF |

| Ficha por establecimiento | Carga horaria completa, funcionarios, alertas y estado de un RBD. | Excel / PDF |

| Reporte de matrícula | Matrícula por establecimiento, nivel y curso. | Excel |

| Reporte estudiantes prioritarios | Cantidad y porcentaje por establecimiento y nivel. | Excel |

| Reporte de alertas | Todas las alertas activas: establecimiento, tipo, criticidad y estado. | Excel / PDF |

| Reporte comparativo anual | Comparación de horas, funcionarios y matrícula entre dos años. | Excel |

| Reporte por fuente de financiamiento | Distribución de horas entre subvención general, SEP y PIE por establecimiento. | Excel / PDF |

| Reporte de horas por cargo | Horas directivas, UTP, convivencia escolar, inspectoría general. | Excel |

| Reporte de funcionarios por cargo | Cantidad de funcionarios por tipo de cargo en cada establecimiento. | Excel |

| Reporte de observaciones y subsanaciones | Historial de observaciones y correcciones. | Excel / PDF |

| Anexo oficial por establecimiento | Documento para expediente formal de carga horaria. | PDF |

| Reporte de profesor/a jefe por curso | Listado de cursos y profesor/a jefe asignado por establecimiento. | Excel / PDF |

Listado de reportes disponibles, agrupados por categoría: institucional, por establecimiento, por programa, por funcionario, comparativo.

Filtros específicos para cada reporte: año, comuna, RBD, fuente de financiamiento, cargo, estado.

Vista previa del reporte antes de exportar.

Botones: "Generar", "Exportar Excel", "Exportar PDF", "Ver en dashboard".

Historial de reportes generados por el usuario en la sesión.

13.1 Reportes del Módulo Nivel Central (acceso consolidado)

Resumen general del proceso: establecimientos por estado, avance porcentual por comuna.

Reporte consolidado de cargas horarias: todos los establecimientos, todos los funcionarios, horas por fuente de financiamiento.

Reporte de dotación NT: cursos NT por establecimiento, Educadoras y Técnicas asignadas, completitud JECD-NT.

Reporte de jefaturas de curso: listado de jefaturas asignadas por establecimiento y cursos sin jefatura.

Reporte de alertas pendientes: alertas agrupadas por nivel y por establecimiento.

Reporte de itinerantes: funcionarios con asignaciones en más de un establecimiento.

Reporte SEP: establecimientos con SEP activo, horas asignadas con fuente SEP, verificación con PME.

Reporte PIE: establecimientos con PIE activo, equipo PIE registrado, horas de trabajo colaborativo.

Ficha completa de un establecimiento exportada en PDF (para expediente).

Reporte de auditoría: historial de cambios por establecimiento o por funcionario.

13.2 Reportes del Módulo Director (acotados a su RBD)

Carga horaria consolidada de su establecimiento.

Resumen por funcionario: horas lectivas, horas no lectivas, fuente de financiamiento, jefatura de curso.

Horario semanal por funcionario o por curso (exportable en PDF).

Dotación NT: cursos NT, Educadoras y Técnicas asignadas, períodos JECD-NT.

Jefaturas de curso asignadas en su establecimiento.

Estado del proceso e historial de versiones.

14. Auditoría y trazabilidad

El sistema registra cada acción realizada sobre los datos del establecimiento.

El registro es inmutable: nadie puede editarlo ni eliminarlo.

Registra usuario, fecha, hora, tipo de acción, campo modificado, valor anterior, valor nuevo, motivo, estado anterior/nuevo y versión anterior/nueva.

Toda carga aprobada queda congelada como versión oficial y no puede sobreescribirse.

Cualquier modificación posterior genera nueva versión.

El historial se mantiene indefinidamente, incluso después del cierre del año.

Se registran accesos fallidos y exportaciones realizadas.

Toda solicitud de modificación post-aprobación debe ingresarse por plataforma con oficio conductor adjunto.

Usuario que realizó la acción (nombre y perfil activo).

Fecha y hora exacta de la acción.

Tipo de acción: creación, edición, validación, aprobación, rechazo, exportación.

Campo específico modificado (ej: matrícula, estado, fuente de financiamiento, jefatura de curso).

Valor anterior y valor nuevo.

Motivo del cambio (obligatorio para cambios en cargas aprobadas).

Estado anterior y estado nuevo del registro.

Número de versión antes y después del cambio.

Toda carga aprobada queda congelada como versión oficial y no puede ser sobreescrita.

Cualquier modificación posterior genera automáticamente una nueva versión, manteniendo la anterior como histórico.

Los registros de auditoría son de solo lectura. Nadie puede editarlos ni eliminarlos.

El historial de auditoría se mantiene indefinidamente, incluso después del cierre del año.

El sistema registra también los accesos fallidos y todas las exportaciones realizadas.

Al cierre de cada año, el sistema genera un respaldo completo del expediente oficial. Este respaldo es permanente e inalterable.

Toda solicitud de modificación post-aprobación debe ingresarse por plataforma con oficio conductor adjunto.

15. Bases de datos requeridas

Listado de 179 establecimientos: RBD, nombre, comuna, tipo, modalidad, condición especial, director/a, matrícula, programas activos.

Catálogo de cursos por establecimiento: niveles, letras, combinados, multigrado y profesor/a jefe por curso.

Matrícula vigente por nivel y curso, diferenciando prioritarios, preferentes, NEET y NEEP.

Planes de estudio MINEDUC vigentes por tipo de enseñanza, nivel y modalidad.

Planes propios y JEC: elaborar formato para cargar.

Catálogo maestro de asignaturas por tipo de enseñanza.

Catálogo de tipos de funciones para talleristas y asignaciones especiales.

BBDD de funcionarios.

Base de datos de titularidad, horas titulares y contrata.

Asistentes con contrato indefinido.

BD con coordinador CRA y horas.

BD equipo directivo

BD de convenios con disminución de horas.

Listado de establecimientos con SEP activo y porcentaje de prioritarios actualizado.

Listado de establecimientos con PIE activo y cantidad de NEET/NEEP por curso.

Excepciones autorizadas: cursos combinados, multigrado, planes propios aprobados.

BD con docentes con 30 años de servicio.

BD de bienios.

BD de funcionarios que tienen idoneidad psicológica.

BD de docentes con habilitaciones vigentes, fecha de inicio y establecimiento.

Usuarios del sistema por establecimiento: RUN, nombre, correo institucional y perfil asignado.

Usuario de Priscilia: usuarios que no van actualizando el SIGE.

16. TABLA COMPARATIVA: MÓDULO NIVEL CENTRAL VS. MÓDULO DIRECTOR

| Aspecto | Módulo Nivel Central SLEP | Módulo Director/a de EE |

| --- | --- | --- |

| Alcance de datos visibles | Todos los establecimientos (179 RBD + 29 VTF) | Solo su propio establecimiento |

| Dashboard | Visión consolidada: avance por estado, comunas, alertas globales | Visión acotada: estado propio, alertas propias, jefaturas, dotación NT |

| Ingreso de carga horaria | No ingresa. Solo revisa, observa y aprueba. | Sí. Es el responsable del ingreso, edición y envío a validación. |

| Jefatura de curso | Puede ver y reportar jefaturas de todos los establecimientos. Puede editar en casos excepcionales. | Asigna la jefatura de curso de cada curso activo de su establecimiento. |

| Dotación NT | Ve completitud de dotación NT de todos los EE con JECD-NT. | Asigna Educadora y Técnica/o a cada curso NT de su establecimiento. |

| Alertas | Ve todas las alertas de todos los establecimientos. Puede resolver bloqueantes de nivel central. | Ve solo las alertas de su establecimiento. Resuelve las que le corresponden. |

| Observaciones | Genera observaciones y las envía al Director. | Recibe observaciones del SLEP y las subsana desde su módulo. |

| Validación técnica | ATPT/UTP valida técnicamente la carga. | No puede validar. Solo puede subsanar y reenviar. |

| Aprobación final | Nivel Central / Dirección SLEP aprueba la carga. | No puede aprobar. Recibe notificación cuando su carga es aprobada. |

| Reportes | Reportes consolidados de todos los establecimientos. | Reportes solo de su propio establecimiento. |

| Auditoría | Puede ver el historial completo de auditoría de cualquier establecimiento. | Puede ver el historial de cambios de su propio establecimiento. |

| Gestión de usuarios | Administrador: gestiona todos los usuarios del sistema. | No gestiona usuarios. Solo puede ver su propio perfil. |

| Modificaciones post-cierre | Gestiona y autoriza las solicitudes de modificación. | Solicita modificaciones por plataforma. Requiere aprobación del SLEP. |

17. GLOSARIO DE TÉRMINOS

| Término / Sigla | Definición |

| --- | --- |

| ATPT | Asesor Técnico Pedagógico Territorial. Profesional del SLEP que valida técnicamente las cargas horarias. |

| BCEP 2018 | Bases Curriculares de Educación Parvularia, año 2018. Marco curricular para NT1 y NT2. |

| CRA | Centro de Recursos de Aprendizaje. Máximo 15 horas asignables según estándares MINEDUC. |

| DFL N°1/1996 | Decreto con Fuerza de Ley N°1 de 1996 (MINEDUC). Establece el Estatuto Docente. |

| DFL N°2/1998 | Decreto con Fuerza de Ley N°2 de 1998 (MINEDUC). Establece normas sobre subvención del Estado. |

| EE | Establecimiento Educacional. |

| HC | Humanístico-Científico. Modalidad de enseñanza media. |

| JECD-NT | Jornada Escolar Completa Diurna para Niveles de Transición de Educación Parvularia. 38 horas semanales de 45 minutos. Regulada por Decreto N°306/2007. |

| Jefatura de Curso | Responsabilidad formal asignada a un docente para ejercer como profesor/a jefe de un curso específico. Campo obligatorio por curso activo en el sistema. |

| Ley N°20.903 | Ley de Desarrollo Profesional Docente. Artículo Cuarto Transitorio establece la proporción 60/40. |

| NEET | Necesidades Educativas Especiales Transitorias. Base para cálculo de dotación PIE. |

| NEEP | Necesidades Educativas Especiales Permanentes. Base para cálculo de dotación PIE. |

| NT1 | Primer Nivel de Transición de Educación Parvularia (Pre-Kínder). |

| NT2 | Segundo Nivel de Transición de Educación Parvularia (Kínder). |

| PIE | Programa de Integración Escolar. Fuente de financiamiento y programa de apoyo a estudiantes NEE. |

| PME | Plan de Mejoramiento Educativo. Instrumento de planificación estratégica vinculado al uso de horas SEP. |

| Proporción 65/35 | Esquema de proporcionalidad donde el 65% de las horas de contrato corresponden a horas lectivas en aula y el 35% a horas no lectivas. |

| Proporción 60/40 | Esquema donde el 60% son horas lectivas y el 40% horas no lectivas (Art. Cuarto Transitorio Ley N°20.903, aplica a establecimientos con porcentaje suficiente de prioritarios). |

| RBD | Rol Base de Datos. Identificador único de cada establecimiento educacional en Chile. |

| SEP | Subvención Escolar Preferencial. Fuente de financiamiento para establecimientos con alumnos prioritarios. |

| SLEP | Servicio Local de Educación Pública. |

| TP | Técnico-Profesional. Modalidad de enseñanza media con especialidades técnicas. |

| UTP | Unidad Técnica Pedagógica. Área de gestión curricular de un establecimiento o del SLEP. |

| VTF | Vía de Transferencia de Fondos. Modalidad de jardines infantiles administrados por el SLEP bajo financiamiento JUNJI. |

18. Formalización de requerimientos complementarios provenientes del levantamiento interno

Durante el proceso de levantamiento funcional se identificaron diversos comentarios adicionales que contienen requerimientos relevantes para el Sistema de Administración de Cargas Horarias. Algunos de estos elementos se encontraban inicialmente registrados como notas, ideas preliminares o aspectos pendientes de revisión; sin embargo, por su impacto en la gestión de dotación, carga horaria, validaciones y trazabilidad, deben ser formalizados dentro del documento maestro como requerimientos funcionales o como materias pendientes de validación institucional.

Estos requerimientos complementarios no reemplazan las reglas principales del sistema, sino que las amplían, precisan y permiten que la plataforma responda de mejor manera a situaciones reales de los establecimientos educacionales del SLEP Chiloé.

Requerimientos complementarios a formalizar

El sistema deberá considerar, al menos, los siguientes elementos:

Confianza legítima y continuidad laboral
El sistema deberá permitir identificar funcionarios que se encuentren próximos a cumplir condiciones asociadas a continuidad laboral, tales como 4 años continuos o 6 años discontinuos, según el criterio que defina Gestión de Personas y la normativa aplicable. Esta información deberá operar como alerta informativa o preventiva, sujeta a validación jurídica e institucional.

Reemplazos
El sistema deberá contemplar incluir los antecedentes de reemplazos asociados a licencias médicas, permisos, ausencias u otras situaciones que afecten la continuidad del servicio educativo. La vinculación de reemplazos con la carga horaria deberá ser mediante el sistema de reemplazos.

Personas inhabilitadas para trabajar
El sistema deberá permitir registrar o consultar, según disponibilidad institucional, información relativa a personas inhabilitadas o con restricciones para desempeñarse en establecimientos educacionales. Esta funcionalidad deberá contar con acceso restringido y validación de la unidad competente, dada la sensibilidad de la información.

Licencias médicas y cobertura inmediata
El sistema deberá considerar que, ante licencias médicas, especialmente aquellas que afecten la continuidad del servicio educativo, debe existir trazabilidad de la necesidad de cobertura. Se deberá definir si el sistema solo alertará la ausencia o si también permitirá iniciar el proceso de reemplazo.

Convenios colectivos y disminuciones horarias
El sistema deberá registrar funcionarios que cuenten con convenios colectivos, acuerdos internos u otras condiciones que reduzcan o modifiquen su disponibilidad horaria. Estas restricciones deberán ser consideradas al momento de calcular horas disponibles, horas asignadas y eventuales alertas de sobreasignación.

Horas sindicales
El sistema deberá permitir identificar funcionarios con horas sindicales asignadas, diferenciándolas de las horas lectivas, no lectivas, directivas u otras funciones. Estas horas deberán descontarse de la disponibilidad horaria efectiva del funcionario, según las reglas que defina Gestión de Personas.

Habilitaciones o autorizaciones docentes
El sistema deberá registrar docentes o profesionales que ejerzan funciones docentes mediante habilitación o autorización. Deberá considerar, al menos, fecha de inicio, asignatura o función habilitada, establecimiento, cantidad de años en dicha condición y número de habilitaciones otorgadas. Las alertas por límite de años, renovaciones o número máximo de habilitaciones deberán quedar parametrizadas y sujetas a validación normativa por Gestión de Personas.

Titularidad, contrata y uso de horas disponibles
El sistema deberá diferenciar claramente horas titulares, horas contrata y horas disponibles de cada funcionario. Al momento de asignar carga horaria, deberá priorizarse el uso de horas titulares disponibles y, cuando corresponda, utilizar horas contrata. Si se requiere aumentar horas por sobre la disponibilidad registrada, el sistema deberá generar una solicitud formal con justificación y respaldo documental.

NT1, NT2 y niveles heterogéneos
El sistema deberá diferenciar los niveles NT1 y NT2, así como cursos o niveles heterogéneos. En el caso de niveles combinados, deberá permitir aplicar las reglas que correspondan según el nivel de menor edad o el criterio normativo que defina la unidad técnica competente. Estas reglas deberán quedar parametrizadas y sujetas a validación institucional.

Tratamiento en el sistema

Cada uno de estos elementos deberá clasificarse dentro del sistema según corresponda:

Como dato maestro del funcionario.

Como restricción horaria.

Como alerta informativa, advertencia o bloqueante.

Como antecedente requerido para validación.

Como regla parametrizable.

Como información de acceso restringido.

Como materia pendiente de validación normativa.

COMPLEMENTO FUNCIONAL DETALLADO

A. Alcance el módulo

El módulo de Establecimientos Educacionales debe funcionar como núcleo operativo de la carga horaria. Desde este módulo se deben alimentar las vistas de plan de estudio, carga por asignatura, carga por docente, horario, funcionarios, alertas, reportes y expediente final. La plataforma debe permitir que los establecimientos trabajen con una lógica familiar, similar a Excel, pero con validaciones y trazabilidad institucional.

| Principio rector: El establecimiento debe completar la carga por asignatura/curso. El sistema debe generar automáticamente la carga por docente, validar contra contrato y plan de estudio, y entregar alertas específicas antes de permitir el envío a validación técnica. |

| --- |

Precisión sobre cálculo de horas de plan de estudio y horas fuera del plan

Para efectos del sistema, se deberá distinguir claramente entre dos bloques de registro y cálculo:

Horas del plan de estudio

Horas fuera del plan de estudio

Las horas del plan de estudio corresponden a las horas pedagógicas de aula asociadas a las asignaturas, módulos o talleres que forman parte del plan oficial o autorizado del establecimiento. Estas horas deberán ingresarse como horas aula y serán las únicas sujetas a conversión mediante la tabla de proporcionalidad 65/35 o 60/40, según corresponda.

Al finalizar el listado de asignaturas, módulos o talleres del plan de estudio, el sistema deberá mostrar un subtotal con:

total de horas aula registradas;

total de horas de contrato equivalentes;

proporción aplicada: 65/35 o 60/40;

fuente de financiamiento asociada, que para el plan de estudio será Subvención General.

Para realizar esta conversión, el sistema deberá utilizar la columna correspondiente a horas cronológicas de contrato del profesor, expresada en números enteros, de acuerdo con la tabla de proporcionalidad vigente. El cálculo no deberá realizarse sobre columnas de horas cronológicas con decimales, ya que estas no representan directamente el total de horas de contrato que debe registrarse para el funcionario.

Una vez calculadas las horas del plan de estudio, el sistema deberá permitir registrar, en un bloque separado y posterior, las horas que se encuentran fuera del plan de estudio. Estas horas se incorporan directamente como horas de contrato, por lo que no deben ser sometidas nuevamente a conversión 65/35 o 60/40.

En este segundo bloque deberán registrarse, entre otras, las siguientes funciones:

horas directivas: Director/a, Inspector/a General, UTP u otras funciones directivas, generalmente financiadas por Subvención General;

horas de Encargado/a de Convivencia Escolar;

horas CRA;

horas de trabajo colaborativo PIE;

horas PIE;

horas SEP;

otras funciones o asignaciones fuera del plan de estudio que correspondan a la realidad del establecimiento.

Estas horas podrán tener fuente de financiamiento SG, SEP o PIE, según corresponda. El sistema deberá permitir que cada establecimiento incorpore las filas necesarias para registrar funciones adicionales, siempre diferenciando si corresponden o no al plan de estudio.

Tratamiento de horas fuera del plan de estudio:

Las horas que no forman parte del plan de estudio deberán registrarse en un bloque separado, ubicado posteriormente al total de horas del plan de estudio. Estas horas no deberán ser consideradas dentro del cálculo de proporcionalidad 65/35 o 60/40, ya que corresponden directamente a horas de contrato y no a horas aula del plan de estudio.

En primer lugar, el sistema deberá calcular las horas asociadas al plan de estudio. Para ello, al finalizar el listado de asignaturas por curso y nivel, deberá mostrar un subtotal con la cantidad de horas aula registradas y, debajo de este, la cantidad de horas de contrato correspondientes, según la columna HC de la tabla de proporcionalidad. Este cálculo deberá realizarse utilizando exclusivamente la columna HC, que contiene números enteros de horas de contrato. El sistema no deberá calcular las horas de contrato utilizando columnas de horas cronológicas con decimales.

Una vez calculadas las horas del plan de estudio, que corresponden a Subvención General, el sistema deberá permitir incorporar un bloque posterior de horas fuera del plan de estudio. Estas horas se registran directamente como horas de contrato, sin aplicar conversión ni proporcionalidad 65/35 o 60/40.

Dentro de este bloque deberán considerarse, entre otras, las siguientes funciones:

horas directivas, tales como Director/a, Inspector/a General y UTP, las cuales corresponderán a Subvención General;

horas de Encargado/a de Convivencia Escolar;

horas de trabajo colaborativo PIE;

horas SEP;

horas PIE;

otras funciones o asignaciones fuera del plan de estudio que correspondan según la realidad del establecimiento.

Estas horas podrán tener fuente de financiamiento SG, SEP o PIE, según corresponda. El sistema deberá permitir que cada establecimiento incorpore las filas necesarias para registrar funciones adicionales, de acuerdo con su estructura interna, programas activos y características particulares.

Ajustes al plan de estudio y estructura de asignaturas

El plan de estudio será cargado inicialmente de forma masiva en el sistema, de acuerdo con los antecedentes entregados por el SLEP Chiloé. Sin perjuicio de ello, cada establecimiento deberá poder ajustar su estructura interna de asignaturas, módulos o talleres, especialmente cuando existan módulos paralelos, talleres JEC, asignaturas diferenciadas, religión en distintas opciones, especialidades técnico-profesionales o cursos con estructura particular.

No obstante, el sistema deberá resguardar que las asignaturas y horas mínimas precargadas en el plan de estudio se cumplan íntegramente por curso y nivel. Si el establecimiento modifica módulos, agrega asignaturas paralelas o redistribuye horas, el sistema deberá validar que no falten ni sobren horas respecto del plan autorizado.

Cuando exista diferencia entre la carga horaria ingresada y el plan de estudio asociado, el sistema deberá generar una alerta específica, indicando curso, nivel, asignatura o módulo afectado, cantidad de horas esperadas, cantidad de horas ingresadas y diferencia detectada.

Si el establecimiento requiere modificar el plan de estudio base, deberá ingresar una solicitud en la plataforma, la cual deberá ser revisada por el ATPT y contar con autorización final de la Subdirectora UATP antes de ser aplicada como válida en el sistema.

Si bien el plan de estudio será cargado inicialmente de forma masiva en el sistema, cada establecimiento deberá poder modificar o ajustar la cantidad de asignaturas, módulos o talleres, de acuerdo con su estructura interna y organización pedagógica.

No obstante, el sistema deberá resguardar que las asignaturas precargadas en el plan de estudio cumplan, como mínimo, con la totalidad de horas exigidas por curso y nivel. En caso de que un establecimiento modifique la estructura de asignaturas, agregue módulos internos o distribuya horas de manera distinta, el sistema deberá verificar que no se reduzcan ni omitan las horas mínimas correspondientes al plan de estudio base.

Cuando la modificación afecte el cumplimiento del plan de estudio, el sistema deberá generar una alerta, indicando el curso, nivel, asignatura o módulo donde exista diferencia, y no deberá permitir avanzar en el proceso hasta que la inconsistencia sea corregida o cuente con la validación correspondiente del nivel central.

B. Requerimientos funcionales ampliados

| Requerimiento | Descripción | Responsable |

| --- | --- | --- |

| Crear ficha de establecimiento | Registrar RBD, nombre, comuna, localidad, tipo, modalidad, condición especial, director/a, correo institucional, jornada y programas activos. | Administrador / Nivel Central |

| Editar ficha con trazabilidad | Todo cambio debe registrar usuario, fecha, valor anterior, valor nuevo y motivo si afecta una versión aprobada. | Sistema |

| Importar establecimientos | Permitir carga masiva desde Excel, validando RBD duplicado, comuna, tipo y campos obligatorios. | Administrador |

| Registrar cursos activos | Nivel, letra, matrícula, tipo de curso, JEC, multigrado, combinado, jefatura y plan asociado. | Director / Nivel Central |

| Asignar jefatura | Cada curso activo debe tener jefe/a de curso. Doble jefatura genera advertencia salvo unidocente/bidocente. | Director |

| Registrar matrícula diferenciada | Matrícula total, prioritarios, preferentes, NEET, NEEP y matrícula proyectada del año siguiente. | Director / Nivel Central |

| Calcular porcentaje prioritarios | Calcular prioritarios/matrícula y activar regla 60/40 cuando corresponda. | Sistema |

| Seleccionar plan indicativo | Permitir seleccionar plan MINEDUC según nivel, modalidad, JEC, TP, lengua indígena, prebásica y adultos. | Director / ATPT |

| Cargar plan propio | Permitir cargar plan propio o modificado con resolución, vigencia, justificación y aprobación. | Director / ATPT / UATP |

| Administrar módulos paralelos | Permitir asignaturas paralelas o módulos internos del curso, como religión, TP, JEC o talleres. | Director |

| Cargar por asignatura | Ingreso principal por curso, asignatura/módulo, horas pedagógicas, docente y fuente. | Director |

| Actualizar carga por docente | Generar automáticamente horas por docente desde la carga por asignatura. | Sistema |

| Visualizar detalle + | Botón desplegable que muestre cursos, asignaturas, horas por curso y alertas del docente. | Todos según permiso |

| Registrar docente NN | Permitir registrar requerimientos sin funcionario asignado, con estado pendiente. | Director / Nivel Central |

| Distribuir asignatura entre docentes | Permitir que dos o más docentes cubran una asignatura del mismo curso, repartiendo horas. | Director |

| Romper estructura de curso | Permitir paralelos dentro del curso para módulos JEC, religión, TP u otras configuraciones aprobadas. | Director con aprobación |

| Calcular horas de contrato | Convertir horas pedagógicas de plan de estudio según tabla 65/35 o 60/40 parametrizada. | Sistema |

| Separar horas de plan y no plan | Distinguir plan de estudio, horas JEC del plan, otras funciones, directivas, SEP y PIE. | Sistema |

| Registrar horas directivas | Director/a, UTP, inspectoría, convivencia, CRA, coordinaciones y otras responsabilidades. | Director / Nivel Central |

| Controlar horas CRA | Permitir coordinador CRA y alertar si supera máximo parametrizado. | Sistema |

| Controlar horas titulares | Bloquear asignación sobre horas titulares salvo solicitud formal con oficio PDF. | Sistema |

| Usar horas titulares primero | Alertar si se asignan horas contrata existiendo horas titulares disponibles. | Sistema |

| Registrar horas contrata | Diferenciar horas titulares y contrata vigentes, actuales y propuestas. | GDP / Nivel Central |

| Detectar exceso 44 horas | Sumar horas de todos los establecimientos y bloquear exceso. | Sistema |

| Detectar itinerancia | Marcar funcionario con horas en más de un establecimiento. | Sistema |

| Validar choques horarios | Detectar asignaciones simultáneas por día/bloque en uno o más EE. | Sistema |

| Considerar desplazamiento | Para aislamiento o itinerancia, advertir si no hay tiempo de traslado razonable. | Sistema |

| Registrar horarios por curso | Permitir horarios por curso con inicio de jornada configurable por EE. | Director |

| Registrar horario funcionario | Registrar solo horas frente a curso y funciones relevantes, no necesariamente entrada/salida laboral. | Director / Nivel Central |

| Identificar ventanas | Mostrar bloques libres del funcionario para apoyo a reemplazos o itinerancia. | Sistema |

| Registrar horas sindicales | Descontar horas sindicales y convenios de horas disponibles. | GDP |

| Registrar convenios colectivos | Identificar disminuciones de horas por acuerdo y alertar incompatibilidades. | GDP |

| Controlar habilitaciones | Registrar autorización docente, asignatura, año, establecimiento y alertas por renovación. | GDP / Nivel Central |

| Alertar habilitación prolongada | Alertar más de 2 años con habilitación o límites institucionales definidos. | Sistema |

| Registrar idoneidad psicológica | Campo sí/no, fecha de certificado y alerta de vencimiento si aplica. | GDP |

| Registrar 30 años de servicio | Marcar docentes con rebaja aprobada y aplicar al año siguiente. | GDP / Sistema |

| Registrar reemplazos | Preparar vínculo futuro con reemplazos y licencias médicas. | Fase 2 |

| Controlar fuente SG | Todas las horas de plan convertidas por proporcionalidad se consideran SG. | Sistema |

| Controlar fuente SEP | Horas SEP requieren programa activo y acción PME cuando corresponda. | Sistema |

| Controlar fuente PIE | Horas PIE requieren programa activo y datos del módulo PIE o carga manual inicial. | Sistema |

| Bloquear JUNJI en EE | JUNJI solo puede usarse en módulo VTF. | Sistema |

| Registrar excedentes | Identificar horas excedentes y registrar uso o justificación. | Director / Nivel Central |

| Generar observaciones | Nivel Central puede observar por campo, funcionario, curso, plan o fuente. | Nivel Central |

| Subsanar observaciones | Director responde, corrige y adjunta respaldo. | Director |

| Cerrar versión oficial | Aprobada la carga, congelar y generar expediente. | Sistema |

| Crear nueva versión | Toda modificación posterior genera nueva versión con trazabilidad. | Sistema |

| Exportar reporte EE | Exportar ficha, carga por asignatura, carga por docente, horarios, alertas y expediente. | Todos según permiso |

| Dashboard EE | Mostrar avance, alertas, matrícula, cursos, funcionarios, fuentes y estado. | Director |

C. Especificación de pantallas ampliada

| Pantalla | Función | Componentes visuales |

| --- | --- | --- |

| Dashboard del establecimiento | Primera pantalla del director. Debe mostrar estado actual, alertas, próxima acción, cursos sin jefatura, funcionarios, fuentes y avance. | Tarjetas, barra de progreso, semáforos, botones Editar carga / Enviar / Exportar. |

| Ficha del establecimiento | Concentra datos maestros, programas, cursos, matrícula, condiciones especiales y módulos vinculados. | Encabezado fijo con RBD, nombre, comuna, tipo, estado y versión. |

| Cursos y matrícula | Permite crear/editar cursos, matrícula y jefaturas. | Tabla por curso; campos prioritarios, preferentes, NEET, NEEP; alerta si falta jefatura. |

| Plan de estudio | Permite seleccionar plan indicativo, cargar plan propio, modificar módulos y adjuntar resolución. | Grilla por nivel/curso/asignatura; botón Solicitar modificación; estado ATPT/UATP. |

| Carga por asignatura | Pantalla principal de llenado. El usuario ingresa horas por curso y asignatura. | Grilla tipo Excel, totales por curso, plan esperado, horas ingresadas, docente, fuente, alerta. |

| Carga por docente | Resumen automático por funcionario. | Nombre, RUN, contrato, titular, contrata, horas aula, contrato, otras funciones, disponibilidad, botón +. |

| Detalle docente desplegable | Subvista de carga por docente. | Cursos, asignaturas, horas, fuente, alertas, horario y disponibilidad. |

| Horario por curso | Permite ver si la distribución semanal cumple el plan. | Calendario semanal con bloques y asignaturas; inicio de jornada configurable. |

| Horario por funcionario | Muestra horas frente a curso, ventanas, choques y asignaciones en otros EE. | Calendario por docente/asistente; alertas de choque e itinerancia. |

| Funcionarios | Listado maestro del RBD. | RUN, cargo, estamento, titularidad, contrata, habilitación, idoneidad, convenios, horas sindicales. |

| Solicitudes | Solicitud de aumento contractual, modificación de plan, excepción de curso o modificación post-cierre. | Formulario con motivo, adjunto PDF, flujo de aprobación y estado. |

| Alertas | Panel de errores y advertencias. | Orden por severidad; botón Ir al campo; acción sugerida; registro de corrección. |

| Observaciones SLEP | Respuesta a observaciones del nivel central. | Lista de observaciones, responsable, fecha, campo observado, respuesta y adjunto. |

| Reportes | Generación de anexos y reportes. | Filtros, vista previa, exportar Excel/PDF, historial de exportaciones. |

| Auditoría propia | Historial del establecimiento. | Cambios, estados, versiones, usuario, fecha y exportaciones. |

D. Catálogo ampliado de validaciones y alertas

| Situación | Nivel | Acción esperada |

| --- | --- | --- |

| RBD inexistente al importar | Bloqueante | No permite guardar importación. |

| Curso sin matrícula | Advertencia | Permite avanzar solo con justificación. |

| Curso sin jefe/a | Bloqueante | Debe asignar jefatura antes de enviar. |

| Plan de estudio no asociado | Bloqueante | Debe seleccionar o cargar plan. |

| Horas faltantes respecto del plan | Bloqueante | Indicar curso/asignatura y diferencia. |

| Horas sobrantes respecto del plan | Bloqueante | Indicar curso/asignatura y diferencia. |

| Asignatura no corresponde al nivel | Advertencia | Requiere modificación de plan o corrección. |

| Módulo paralelo sin autorización | Advertencia/Bloqueante | Depende del estado del proceso. |

| Docente supera horas titulares | Bloqueante | Permite solicitud con oficio. |

| Funcionario supera 44 horas | Bloqueante | Mostrar total por EE. |

| Choque de horario | Bloqueante | Indicar día, bloque y establecimientos. |

| Itinerancia detectada | Informativa | Activa validaciones adicionales. |

| Traslado no considerado | Advertencia | Especialmente en aislamiento. |

| 60/40 no aplicado cuando corresponde | Bloqueante | Mostrar % prioritarios. |

| 60/40 aplicado a prebásica | Bloqueante | Prebásica queda excluida. |

| Docente con cursos 1°-4° y 5°+ sin diferenciación | Bloqueante | Separar 60/40 y 65/35. |

| SEP sin acción PME | Bloqueante | Vincular acción o cambiar fuente. |

| PIE sin datos NEET/NEEP | Advertencia | Cargar módulo PIE o justificar manual. |

| JUNJI asignado a EE | Bloqueante | Fuente exclusiva VTF. |

| CRA supera máximo | Advertencia | Mostrar máximo parametrizado. |

| Habilitación próxima a vencer | Advertencia | Indicar año y asignatura. |

| Habilitación prolongada | Advertencia | Revisar situación contractual. |

| Idoneidad psicológica no registrada | Informativa | Completar BD si aplica. |

| Horas sindicales no descontadas | Advertencia | Recalcular disponibilidad. |

| Convenio colectivo no considerado | Advertencia | Revisar restricción. |

| Solicitud de rebaja 30 años pendiente | Informativa | Mostrar estado de aprobación. |

| Fuente restringida visible a perfil no autorizado | Bloqueante de seguridad | Ocultar y registrar intento. |

| Carga aprobada modificada sin versión | Bloqueante | Debe crear nueva versión. |

| Exportación masiva sin permiso | Bloqueante | No permite exportar. |

| Observación sin subsanar | Bloqueante para aprobación | Debe responder cada observación. |

E. Plantillas de importación requeridas

| Plantilla | Columnas mínimas | Responsable |

| --- | --- | --- |

| Plantilla EE | RBD, nombre, comuna, localidad, tipo, modalidad, condición, director, correo, jornada, SEP, PIE. | Administrador |

| Plantilla cursos | RBD, nivel, letra, matrícula, prioritarios, preferentes, NEET, NEEP, jefatura, combinado, multigrado. | Director/Nivel Central |

| Plantilla plan de estudio | RBD, año, nivel, curso, asignatura, módulo, horas plan, JEC, resolución, vigencia. | ATPT/Director |

| Plantilla funcionarios | RUN, nombre, cargo, estamento, calidad jurídica, horas titular, horas contrata, habilitación, idoneidad. | GDP |

| Plantilla carga por asignatura | RBD, curso, asignatura/módulo, horas pedagógicas, docente/RUN, fuente, acción PME, observación. | Director |

| Plantilla horarios | RBD, curso, día, bloque, hora inicio, hora término, asignatura, docente. | Director |

| Plantilla restricciones | RUN, horas sindicales, convenio, rebaja 30 años, habilitación, inhabilidad, observación. | GDP |

F. Criterios de aceptación del módulo

El director puede completar la carga por asignatura y ver automáticamente la carga por docente sin digitarla dos veces.

El sistema no permite enviar a validación una carga con horas faltantes o sobrantes respecto del plan.

El sistema muestra, por docente, horas aula, horas contrato calculadas, horas titulares, horas contrata, horas disponibles y detalle por curso.

El sistema bloquea superar horas titulares y ofrece flujo formal de solicitud con adjunto PDF.

El sistema separa visualmente plan de estudio, otras funciones, directivas, SEP y PIE.

Toda alerta muestra mensaje específico y permite navegar al campo afectado.

La versión aprobada queda congelada y las modificaciones posteriores generan nueva versión.

Los reportes pueden exportarse en Excel y PDF, quedando registrada la exportación en auditoría.

ANEXO 2: DOTACIÓN P02

1. INTRODUCCIÓN Y ALCANCE

Este documento especifica los requerimientos funcionales y reglas de negocio del Sistema de Control de Dotación del Servicio Local de Educación Pública (SLEP) de Chiloé. El sistema tiene como propósito mantener actualizada y trazable la información de dotación docente y asistentes de la educación, en concordancia con la plataforma SIGE del Ministerio de Educación, y servir de mecanismo de control cruzado respecto de otros sistemas internos.

Este sistema es complementario al Sistema de Cargas Horarias y se relaciona, además, con el Sistema de Carga Masiva, el Sistema de Reemplazos y el Sistema de Nuevas Contrataciones.

1.1 Objetivos del Sistema

Mantener actualizado el registro de dotación en concordancia con SIGE.

Centralizar y consolidar la información de Dotación Actual, Reemplazos y Talleristas SEP.

Generar alertas automáticas ante situaciones críticas (cambio a contrato indefinido, superación de horas máximas, vencimiento de reemplazos, bienios próximos).

Garantizar la trazabilidad documental de toda modificación a la dotación.

Establecer validación cruzada periódica con los sistemas de Cargas Horarias, Carga Masiva, Reemplazos y Nuevas Contrataciones.

1.2 Definiciones y Siglas

| Término | Tipo | Definición |

| --- | --- | --- |

| SIGE | — | Sistema de Información General de Estudiantes (MINEDUC). |

| ATPT | — | Asesor/a Técnico Pedagógico Territorial. |

| SG / SEP / PIE | — | Subvención General / Subvención Escolar Preferencial / Programa de Integración Escolar — fuentes de financiamiento de horas contratadas. |

| SUATP | — | Subdirección de Apoyo Técnico Pedagógico. |

| GDP / SGDP | — | Gestión y Desarrollo de Personas (subdirección). |

| RUT / RUN | — | Identificador único de cada funcionario/a. |

| Robot SIGE | — | Proceso automatizado (RPA) que extrae información de dotación desde la plataforma SIGE. |

| Tallerista SEP | — | Persona contratada con cargo a recursos SEP para impartir talleres extracurriculares, con tope de 10 horas semanales. |

| HC / HP | — | Horas Cronológicas / Horas Pedagógicas. |

| DXA | — | Unidad de medida de documentos Office (1 pulgada = 1440 DXA). |

1.3 Alcance Institucional

El sistema considerará, en su primera versión, la dotación asociada a:

Establecimientos educacionales del SLEP Chiloé (todos los RBD activos).

Jardines infantiles administrados por el SLEP Chiloé.

ℹ Los jardines infantiles se incorporan exclusivamente para efectos de registro, seguimiento y control de funcionarios. El sistema no incorporará reglas específicas propias de JUNJI. El sistema diferenciará claramente entre establecimiento educacional y jardín infantil en todos los reportes, filtros, vistas, descargas y validaciones.

1.4 Sistemas Relacionados

La relación entre el Sistema de Dotación y los demás sistemas operativos del SLEP es bidireccional, con validación cruzada periódica. Ningún sistema se considera 'maestro' absoluto.

| Sistema | Relación con el Sistema de Dotación |

| --- | --- |

| Sistema de Cargas Horarias | Cruce periódico de horas por RUT y establecimiento. Discrepancias generan alerta a GDP. |

| Sistema de Carga Masiva | Cruce de registros masivos de contratación/modificación cargados; valida que cada carga masiva quede reflejada en Dotación. |

| Sistema de Reemplazos | Alimenta la pestaña 'Reemplazos'. Cruce de fechas de inicio/fin y horas asociadas. Identifica a quién se reemplaza. |

| Sistema de Nuevas Contrataciones | Alimenta la pestaña 'Dotación Actual' y 'Talleristas SEP'. Cruce de nuevas incorporaciones. |

| SIGE (MINEDUC) | Fuente de verificación externa. El robot SIGE extrae datos para comparar contra el Sistema de Dotación (ver sección 3). |

| Módulo PIE | El personal registrado como equipo PIE en el módulo PIE alimenta automáticamente al sistema de dotación. |

⚠ La validación cruzada periódica se realiza semanalmente y genera un reporte de discrepancias por sistema comparado, indicando RUT, campo en conflicto, valor en cada sistema y fecha de detección. Toda discrepancia detectada debe quedar registrada con estado Pendiente / En revisión / Resuelta, y no se resuelve automáticamente.

2. ARQUITECTURA GENERAL DEL SISTEMA

2.1 Estructura de Módulos (Pestañas)

El sistema está compuesto por tres módulos principales más un módulo consolidado de descarga:

| Módulo / Pestaña | Descripción |

| --- | --- |

| Módulo 1: Dotación Actual | Personal con contrato vigente (docentes y asistentes), excluyendo reemplazos y talleristas SEP. Se alimenta desde el Sistema de Nuevas Contrataciones. |

| Módulo 2: Reemplazos | Personal contratado para cubrir ausencias de otros funcionarios. Identifica a quién reemplaza. Se alimenta desde el Sistema de Reemplazos. |

| Módulo 3: Talleristas SEP | Personal contratado con cargo a recursos SEP para talleres extracurriculares. Tope de 10 horas. Se alimenta desde Sistema de Nuevas Contrataciones. |

| Módulo Consolidado / Descargas | Vista y descarga unificada de los tres módulos anteriores. Permite descargas por módulo o consolidadas. |

2.2 Bases de Datos Requeridas

| Base de Datos | Descripción |

| --- | --- |

| BD de funcionarios activos | RUN, nombre, cargo, estamento, calidad jurídica, horas, establecimiento, fuente de financiamiento. |

| BD de establecimientos y jardines | RBD, nombre, tipo (establecimiento / jardín), comuna, ATPT asignado. |

| Claves SIGE por establecimiento | Para acceso del robot. Acceso restringido y cifrado. |

| BD de idoneidad psicológica | RUN, estado (Sí/No/Pendiente), fecha del certificado. |

| BD de bienios | RUN, fecha de antigüedad, fecha próximo bienio. |

| BD de acuerdos sindicales | RUN, horas reducidas, fecha inicio/término, documento de respaldo. |

| BD de talleristas SEP | Con horas máximas (10h) y descripción de funciones. |

| BD de asistentes de educación | RUN, nombre, cargo, función real, establecimiento, horas, calidad jurídica. |

| BD de excepciones (44 horas) | RUN, horas autorizadas, motivo, resolución, fecha inicio/término, usuario que autoriza. |

| Log de auditoría | Usuario, fecha/hora, módulo, campo, valor anterior, valor nuevo, acción. |

| Log del robot SIGE | Fecha, hora, resultado, discrepancias detectadas, errores de acceso. Retención mínima: 24 meses. |

| Historial de versiones contractuales | Estado, fechas, horas, fuente, establecimiento, usuario que modificó, motivo. |

3. PROCESO AUTOMATIZADO DE VERIFICACIÓN SIGE (ROBOT SIGE)

3.1 Descripción General

Un proceso automatizado ('robot' / RPA) accede a SIGE, extrae la información de dotación registrada por MINEDUC y la compara contra las horas de contratación ingresadas en el Sistema de Dotación y Módulo de Reemplazos

La comparación se realiza por RUT y horas totales contratadas (suma SG + SEP + PIE), dado que SIGE no desagrega por fuente de financiamiento.

Periodicidad de ejecución: semanal, todos los lunes.

El sistema debe almacenar un historial/log de cada ejecución del robot (fecha, hora, resultado, cantidad de discrepancias detectadas, errores de acceso) con un período de conservación mínimo de 24 meses.

El sistema debe extraer desde SIGE todos los datos disponibles y técnicamente accesibles: RUT, nombre del funcionario, establecimiento, RBD, cargo o función si está disponible, horas totales, tipo de contrato o calidad jurídica si está disponible, estado del registro, fecha de actualización o extracción, y cualquier otro campo que permita comparar la información ministerial con la dotación interna.

Cuando SIGE no entregue algún campo requerido, el sistema indicará expresamente 'dato no disponible en SIGE', sin asumir información.

El mecanismo de almacenamiento, cifrado, protección y administración de credenciales SIGE deberá ser propuesto por el desarrollador y validado por la contraparte técnica institucional antes de la puesta en producción.

3.2 Vista de Estado SIGE por Establecimiento

Mientras el robot no tenga acceso a SIGE, el sistema mostrará la última fecha de actualización válida por establecimiento y marcará visualmente los datos como 'no validados desde [fecha]'. No se elimina ni oculta la última información obtenida.

3.3 Flujo ante Discrepancias de Horas

Cuando el robot detecta una diferencia entre las horas registradas en SIGE y las horas contratadas en el Sistema de Dotación:

| Paso | Acción | Responsable |

| --- | --- | --- |

| 1 | El sistema genera automáticamente un correo electrónico al establecimiento, detallando: nombre del funcionario, RUT, horas según SIGE, horas según Sistema de Dotación, y diferencia (en más o en menos). El correo incluye nota indicando que, si la información en SIGE es correcta, el establecimiento debe informar a su ATPT la justificación, período y motivo/autorización. | Sistema (automático) |

| 2 | El establecimiento revisa y responde indicando una de dos opciones: (a) corrige la información en SIGE, o (b) confirma que la información en SIGE es correcta y la diferencia está justificada/autorizada (debe indicar motivo, período y respaldo). | Director/a de establecimiento |

| 3 | Si la opción es (b), el establecimiento informa a su ATPT la justificación, indicando período y motivo de la diferencia. | Director/a + ATPT |

| 4 | Si la diferencia requiere ajuste en el Sistema de Dotación, el ATPT comunal informa al responsable del sistema en la SGDP. El requerimiento de ajuste puede iniciarse desde la plataforma generando un ticket/solicitud con folio único, adjuntos y registro de fecha. | ATPT comunal |

| 5 | El responsable del sistema genera la modificación solicitada en estado 'pendiente de validación’, para subdirector SGDP y subdirectora UATP | Responsable del sistema SGDP |

| 6 | La Subdirectora de SUATP valida (aprueba o rechaza) la modificación y pasa a última validación de subdirector SGDP. | Subdirectora UATP |

| 7 | El Subdirector de SGDP valida (aprueba o rechaza conforme glosa/ley de presupuesto) la modificación. Solo después se ve reflejado el cambio en el sistema. | Subdirector SGDP |

⚠ Toda modificación solicitada por un establecimiento debe llevar adjunto un oficio conductor en formato PDF. El sistema no permite aprobar (paso 6 y 7) una modificación de origen 'establecimiento' sin oficio conductor adjunto.

3.4 Flujo ante Error de Acceso a SIGE

| Hito | Acción | Responsable | Plazo |

| --- | --- | --- | --- |

| Día 1 (detección) | El sistema envía correo electrónico diario al ATPT del establecimiento afectado, informando el error de acceso y solicitando coordinar la actualización de la clave. | Sistema → ATPT | Diario hasta resolución |

| Días 1-7 (semana 1) | El ATPT coordina con el establecimiento la entrega de la clave de comunidad escolar vigente. | ATPT ↔ Establecimiento | 7 días corridos |

| Al recibir la clave | El ATPT envía la nueva clave al responsable de soporte del sistema para actualizar el acceso del robot. | ATPT → Soporte | Sin demora |

| Semana 3 (días 15-21 sin resolución) | Si no se ha actualizado la clave, el sistema envía correo de escalamiento al encargado de sistema y a la Subdirección SUATP. | Sistema (automático) | Desde día 15 |

ℹ El conteo de 'semanas sin acceso' se calcula desde la fecha del primer error detectado para ese establecimiento, de forma continua, y se reinicia solo cuando el robot logra un acceso exitoso.

4. MÓDULO 1: DOTACIÓN ACTUAL

Registra a todo el personal con contrato vigente (docentes, asistentes de la educación, equipos directivos, profesionales PIE, asistentes profesionales), excluyendo reemplazos y talleristas SEP, que tienen módulos propios.

4.1 Vista General del Módulo

Lista filtrable de todos los funcionarios activos con columnas configurables.

Filtros disponibles: RUT, Fecha Nacimiento, Edad, Ficha, tipo de contrato, fecha de inicio y término contrato, estatuto, nombre completo, categoría, cargo, tramo, asignación de responsabilidad, horas básica y media, fuente de financiamiento (horas SG, SEP, PIE, VTF), carga horaria, itinerantes, estado del contrato, beneficiaria(o) convenio colectivo, rebaja de horas por convenio, RBD, establecimiento, jardín infantil, comuna.

Columnas seleccionables dinámicamente por el usuario.

Agrupación por mes: nuevas incorporaciones y modificaciones del período.

Semáforo de estado por funcionario (vigente / Permiso sin goce de remuneración, renuncia, término de contratación, próximo a indefinido / indefinido).

Indicador visual de funcionarios itinerantes.

Botón de descarga a .xlsx del consolidado visible según filtros activos.

4.2 Ficha Única por Funcionario

Cada funcionario dispone de una ficha individual consolidada con las siguientes secciones:

| Sección de la ficha | Contenido |

| --- | --- |

| Identificación | RUN, nombre completo, cargo, estamento, calidad jurídica. |

| Asignación institucional | Establecimiento(s) o jardín(es) asociados, condición de itinerante. |

| Contratos vigentes | Contrato actual con horas, cargo, fuente de financiamiento, fechas de inicio y término, establecimiento/jardín infantil, estatuto, tipo de contrato |

| Historial de contratos | Todas las versiones anteriores con estado, fechas, horas, fuente, usuario que modificó. |

| Reemplazos | Reemplazos activos o históricos asociados a este funcionario (como reemplazante o reemplazado, y motivo de reemplazo). |

| Horas consolidadas | Total por módulo (Dotación Actual + Reemplazos + Talleristas SEP), por fuente (SG/SEP/PIE) y por nivel (Básica/Media). Estado respecto del límite de 44h. |

| Alertas activas | Alertas vigentes asociadas al funcionario. |

| Excepciones autorizadas | Excepción al límite de 44h, si aplica (motivo, resolución, vigencia). |

| Documentos asociados | Contratos, nombramientos, oficios y documentos cargados. |

| Historial de modificaciones | Log de cambios con fecha, usuario, campo, valor anterior y nuevo. |

| Tickets vinculados | Tickets de discrepancia abiertos o cerrados asociados al funcionario. |

| Condiciones especiales | Idoneidad psicológica, bienios, acuerdos sindicales, contrataciones próximas a ser indefinidas. |

4.3 Campos del Registro de Dotación Actual

| Campo | Tipo | Descripción / Validación |

| --- | --- | --- |

| RUT | Texto validado | Identificador único. Valida formato y dígito verificador. |

| Nombre completo | Texto | Extraído desde Sistema de Nuevas Contrataciones. |

| Establecimiento / Jardín | Lista (selección) | Catálogo de establecimientos y jardines del SLEP Chiloé. Diferencia tipo. |

| Cargo / función | Lista (selección) | Docente, Asistente de la Educación, Profesional de apoyo, Directivo, etc. |

| Función real | Texto libre | Descripción de la función que realmente desempeña (ej: cargo dice 'auxiliar', función es 'chofer'). |

| Estamento | Lista (selección) | Docente / Asistente de la educación / Personal directivo / Profesional. |

| Tipo de contrato | Lista (selección) | Plazo fijo / Indefinido / Reemplazo (referencial). |

| Calidad jurídica | Lista (selección) | Titular / Contrata / Honorarios / Reemplazante / Indefinido. |

| Fecha de inicio de contrato | Fecha | Obligatorio. Permite fechas retroactivas. |

| Fecha de término de contrato | Fecha (opcional) | Vacío si es indefinido. |

| Horas — Educación Básica | Numérico | Diferenciadas por nivel educativo. |

| Horas — Educación Media | Numérico | Diferenciadas por nivel educativo. |

| Horas — SG | Numérico | Fuente de financiamiento: Subvención General. |

| Horas — SEP | Numérico | Fuente de financiamiento: Subvención Escolar Preferencial. |

| Horas — PIE | Numérico | Fuente de financiamiento: Programa de Integración Escolar. |

| Total horas contrato | Calculado | Suma SG+SEP+PIE. Valida contra tope de 44h consolidado por RUT. |

| Horas extraordinarias | Numérico (opcional) | Con fecha de inicio y fin propias. Ver regla RN-DOT-09. |

| Bienios reconocidos | Numérico | Calculado según fecha de antigüedad definida por GDP. |

| Fecha próximo bienio | Calculado | Alerta con N días de anticipación (parámetro configurable). |

| Idoneidad psicológica | Sí / No / Pendiente | Genera alerta si es No o Pendiente al activar un contrato nuevo. |

| Acuerdo sindical de reducción horaria | Sí/No + detalle | Fecha inicio/término, horas reducidas, documento de respaldo adjunto. |

| Estado del contrato | Calculado / Alerta | Vigente / Próximo a indefinido / Indefinido. |

| Fuente del dato | Automático | Sistema de Nuevas Contrataciones / Carga masiva / Ingreso manual. |

| Última fecha de actualización | Fecha/hora (automático) | Trazabilidad. Diferencia fecha de vigencia vs. timestamp de ingreso. |

4.4 Funcionarios Itinerantes

Cuando una persona tiene horas asignadas en más de un establecimiento educacional y/o jardín infantil, el sistema la identifica automáticamente como funcionario/a itinerante.

Esta condición no constituye un error, sino una clasificación informativa.

Al marcarse como itinerante, el sistema activa validaciones adicionales: total consolidado de horas por RUT, cumplimiento del límite de 44h, distribución por fuente de financiamiento, vigencia de cada asignación.

La ficha única del funcionario mostrará claramente su condición de itinerante, indicando todos los establecimientos y/o jardines donde registra horas, el total por cada uno y el total consolidado institucional.

El sistema permitirá filtrar y reportar funcionarios itinerantes a nivel general, por comuna, establecimiento, jardín, fuente de financiamiento y tipo de funcionario.

4.5 Modificaciones Retroactivas y Cierre Mensual

El sistema permite registrar modificaciones con fecha de vigencia retroactiva, diferenciando claramente: fecha real de ingreso al sistema (timestamp) y fecha de vigencia del cambio.

Toda modificación retroactiva debe registrar: usuario que ingresó, motivo, documento de respaldo y reporte mensual afectado.

El sistema debe enviar un reporte de dotación (con fecha modificable de cierre) a responsable SGDP o correo de encargada de remuneraciones.

El sistema permite realizar un cierre mensual de dotación, generando una versión congelada del estado de dotación de cada mes, descargable desde responsable SGDP.

Las modificaciones retroactivas posteriores al cierre mensual se registran como ajuste retroactivo. Se mantiene la versión cerrada originalmente.

Los reportes del mes cerrado deben mostrar el estado original del cierre y permitir visualizar también los ajustes retroactivos posteriores.

4.6 Asistentes de la Educación sin Idoneidad Psicológica Vigente

El sistema genera advertencia de AAEE sin registro de idoneidad psicológica vigente.

Encargado de sistema en SGDP envía notificación al establecimiento, para recabar antecedentes y actualizar información.

Establecimiento informa mediante oficio a encargado sistema SGDP y Subdirector SGDP.

Si no se cuenta con antecedentes, encargado sistema SGDP solicita regularizar situación en un plazo de 20 días. En caso de no informar estado en el plazo, Subdirector SGDP puede determinar término de contrato.

Si cuenta con antecedentes, encargado sistema SGDP actualiza la información del sistema.

5. MÓDULO 2: REEMPLAZOS

Registra al personal contratado para cubrir ausencias de otros funcionarios (licencias médicas, permisos, comisiones de servicio, etc.), identificando a quién reemplazan.

5.1 Vista General del Módulo

Lista filtrable de todos los reemplazos activos e históricos.

Filtros: establecimiento, jardín, comuna, estado del reemplazo, motivo, ATPT, período.

Indicador visual de reemplazos próximos a finalizar (parámetro configurable, sugerido 5 días hábiles).

Vista de historial de reemplazos asociados a una persona reemplazada (ej. múltiples reemplazos sucesivos por una misma licencia prolongada).

5.2 Campos del Registro de Reemplazos

| Campo | Tipo | Descripción / Validación |

| --- | --- | --- |

| RUT reemplazante | Texto validado | Persona contratada para el reemplazo. |

| Nombre reemplazante | Texto | Extraído desde Sistema de Reemplazos. |

| RUT reemplazado/a | Texto validado | Persona cuya ausencia se cubre. |

| Nombre reemplazado/a | Texto | Para visualización rápida. |

| Motivo del reemplazo | Lista (selección) | Licencia médica, permiso, comisión de servicio, etc. |

| Establecimiento / Jardín | Lista (selección) | Diferencia tipo. |

| Cargo / función | Lista (selección) | Del reemplazante. |

| Fecha de inicio del reemplazo | Fecha | Obligatorio. Permite fechas retroactivas. |

| Fecha de término del reemplazo | Fecha (opcional al inicio) | Puede actualizarse si se extiende. Historial de cambios de fecha. |

| Horas — Educación Básica / Media | Numérico | Aplica también aquí. |

| Horas — SG / SEP / PIE | Numérico | Distribución por fuente. |

| Total horas reemplazo | Calculado | Sujeto a tope de 44h consolidadas por RUT. |

| Estado del reemplazo | Calculado | Vigente / Próximo a finalizar / Finalizado. |

| Historial de extensiones | Registro automático | Fecha original, fecha nueva, fecha del cambio, usuario que modificó. |

⚠ Las horas de reemplazo se consideran en SIGE: si un docente aumenta horas por reemplazo temporal, dicho aumento temporal queda reflejado en el total de horas a verificar contra SIGE durante el período del reemplazo.

6. MÓDULO 3: TALLERISTAS SEP

Registra al personal contratado con cargo a recursos SEP para impartir talleres extracurriculares. Máximo 10 horas de contrato por funcionario en este rol.

6.1 Campos del Registro

| Campo | Tipo | Descripción / Validación |

| --- | --- | --- |

| RUT | Texto validado | Identificador único. |

| Nombre completo | Texto | Extraído desde Sistema de Nuevas Contrataciones. |

| Establecimiento / Jardín | Lista (selección) | Diferencia tipo. |

| Taller / actividad | Texto + lista | Descripción de la actividad. Seleccionable desde lista o texto libre. |

| Descripción de funciones | Texto | Descripción detallada de las funciones del tallerista. |

| Medios de verificación SEP | Adjunto (PDF) | Planificación, plan de trabajo y respaldos documentales. |

| Fecha de inicio | Fecha | Obligatorio. |

| Fecha de término | Fecha (opcional) | Puede actualizarse. |

| Horas semanales | Numérico | Tope 10 horas. Bloqueante si se supera. |

| Fuente de financiamiento | Fijo: SEP | No editable. |

| Asignación de responsabilidad | Calculado | Según cargo del tallerista. |

ℹ Las horas de tallerista SEP se incluyen en el total consolidado por RUT para la validación de las 44 horas máximas. Una persona puede tener 36h docentes + 8h tallerista SEP (total 44h, válido), pero no 40h + 10h (50h, bloqueado).

7. MÓDULO CONSOLIDADO Y DESCARGAS

7.1 Descarga Consolidada

El sistema permite descargar un archivo consolidado que incluye los tres módulos (Dotación Actual, Reemplazos, Talleristas SEP) en una sola planilla, con una hoja por módulo.

También permite la descarga independiente de cada módulo por separado.

Los archivos de descarga se generan en formato .xlsx, con fecha y hora de generación en el nombre del archivo (ej. Dotacion_Consolidado_2026-06-12.xlsx).

Las descargas respetan los permisos del usuario: un usuario con acceso restringido a un establecimiento solo puede descargar los registros correspondientes a su(s) establecimiento(s) asignado(s).

7.2 Filtros de Descarga

Por período (año, mes, rango de fechas).

Por establecimiento educacional o jardín infantil.

Por comuna.

Por funcionario (RUT o nombre).

Por fuente de financiamiento (SG, SEP, PIE, VTF).

Por tipo de registro (Dotación Actual / Reemplazos / Talleristas SEP).

Por módulo individual o consolidado.

Por cargo.

Por Estatuto.

Por Categoría.

Por Asignación de Responsabilidad.

Por Itinerancia.

Por Estado.

⚠ Los reportes mensuales no se envían automáticamente por correo. El sistema los mantiene disponibles para descarga cuando los usuarios autorizados lo requieran.

7.3 Portal de Autoservicio del Funcionario

El sistema permite que cada funcionario descargue sus propios contratos, nombramientos y documentos laborales (hoja de vida del funcionario).

El acceso de los funcionarios al sistema deberá definirse junto a GDP/SUATP antes del desarrollo (autenticación por RUT + clave o integración con Clave Única del Estado).

Los documentos descargables pueden ser los cargados como adjuntos al sistema o generados dinámicamente por el sistema (a definir con GDP).

8. REGLAS DE NEGOCIO GENERALES

8.1 Tabla Maestra de Reglas

| Regla | Descripción | Criticidad |

| --- | --- | --- |

| Comparación semanal con SIGE | El sistema compara la dotación interna con SIGE cada lunes. Las diferencias se notifican automáticamente al establecimiento. | Automático |

| Validación cruzada periódica con sistemas internos | El sistema valida semanalmente contra Cargas Horarias, Carga Masiva, Reemplazos y Nuevas Contrataciones. Las discrepancias generan ticket con folio único. | Automático |

| Máximo 44 horas por RUT (consolidado) | Ningún funcionario puede superar las 44 horas semanales totales sumando Dotación Actual + Reemplazos + Talleristas SEP en todos sus establecimientos y jardines. Bloqueante salvo excepción autorizada. | Bloqueante |

| Talleristas SEP: máximo 10 horas | Los talleristas SEP tienen un máximo de 10 horas de contrato en este rol. El sistema bloquea si se supera. | Bloqueante |

| Alerta de paso a indefinido | Cuando un funcionario pasa a calidad jurídica indefinida, el sistema alerta a GDP, Subdirectora y ATPT. | Advertencia |

| Modificación retroactiva con fecha | Toda modificación debe registrar fecha de vigencia (inicio y fin del cambio) y timestamp de ingreso. El timestamp no es editable. | Automático |

| Oficio conductor obligatorio | Toda modificación originada en un establecimiento requiere oficio conductor digital adjunto en PDF. El sistema no permite aprobar la modificación sin este documento. | Bloqueante |

| Robot SIGE con escalamiento de alerta | Si el robot no accede a SIGE, alerta diaria al ATPT. A la tercera semana, alerta también a la Subdirectora SUATP. | Automático |

| PIE alimenta dotación | El personal registrado como equipo PIE en el módulo PIE alimenta automáticamente al sistema de dotación. | Automático |

| Notificación a GDP y SUATP | Cada modificación de horas, fuente o contratación genera notificación automática a GDP y SUATP. | Automático |

| Técnicos PIE desde asistentes | Los técnicos de educación especial del equipo PIE se vinculan automáticamente desde el módulo de asistentes de la educación. | Automático |

| Acuerdos sindicales ajustan tope | Mientras un acuerdo sindical esté vigente, el total de horas máximas permitido para esa persona se ajusta restando las horas reducidas del tope de 44. | Automático |

| Idoneidad psicológica: informativa, no bloqueante | Si el estado es 'No' o 'Pendiente' al activar un contrato nuevo, el sistema genera alerta pero NO bloquea el registro. La decisión de contratar queda en GDP. | Advertencia |

| Coordinador CRA: máximo 15 horas | El coordinador CRA tiene máximo 15 horas semanales. El sistema alerta si se supera. | Advertencia |

| Reemplazos en SIGE | Los reemplazos temporales deben reflejarse en SIGE durante el período en que estén vigentes. | Advertencia |

| Historial de versiones contractuales | El sistema registra el historial completo de versiones de un contrato/registro. La ficha del funcionario permite visualizar versión vigente y versiones anteriores. | Automático |

| Excepción al límite de 44h | Solo autorizadas por GDP. Requieren: RUT, nombre, motivo, horas autorizadas, fecha inicio/término obligatoria, PDF de respaldo, usuario que autoriza, unidad. Al vencer, el sistema desactiva la excepción o genera alerta. | Bloqueante |

| Discrepancia: ningún sistema es automáticamente válido | Cuando existe diferencia entre cualquiera de los sistemas comparados, ningún dato se considera automáticamente válido. El sistema genera un ticket y solicita respuesta formal del establecimiento. | Automático |

| Plazo de respuesta a discrepancias | El establecimiento tiene una semana para responder una discrepancia. Sin respuesta en el plazo, el sistema activa escalamiento automático hacia la Subdirectora SUATP y el ATPT de la comuna. | Automático |

8.2 Parámetros Configurables del Sistema

Los siguientes valores son parámetros que el rol Administrador/Aprobador puede modificar sin reprogramación del sistema:

| Parámetro | Valor por defecto sugerido | Responsable de definir |

| --- | --- | --- |

| Meses para paso a contrato indefinido | 24 meses continuos | Gestión de Personas (GDP) |

| Días de alerta previa a indefinido | 30 días hábiles | SUATP |

| Días de alerta previa a término de reemplazo | 5 días hábiles | SUATP |

| Días de alerta previa a bienio próximo | 30 días calendario | GDP |

| Tope de horas por funcionario | 44 horas semanales | Fijo normativo (solo GDP puede aprobar excepción) |

| Tope de horas tallerista SEP | 10 horas semanales | Fijo normativo |

| Tope de horas Coordinador CRA | 15 horas semanales | Fijo normativo |

| Periodicidad robot SIGE | Lunes de cada semana | SUATP |

| Semanas sin acceso SIGE para escalar a Subdirectora | 3 semanas (día 15-21) | SUATP |

| Período de retención del log del robot SIGE | 24 meses | Administrador del sistema |

8.3 Reglas de Negocio: Cambio a Contrato Indefinido

El sistema calcula automáticamente la fecha en que un funcionario/a alcanzaría la condición de contrato indefinido, en base a la fecha de inicio de su(s) contrato(s) a plazo fijo de forma continua. El criterio es un PARÁMETRO CONFIGURABLE del sistema (valor por defecto sugerido: 24 meses).

El sistema genera la alerta 'Próximo a indefinido' cuando falten N días (parámetro configurable) para alcanzar dicho umbral.

El sistema genera la alerta 'Cambio a indefinido confirmado' al superar el umbral.

⚠ PENDIENTE DE GDP: La definición formal del criterio (tipo de funcionario al que aplica, tipo de contrato considerado, meses continuos o acumulados, interrupciones que cortan continuidad, tratamiento de reemplazos y cambios de establecimiento). Mientras no esté formalizada, el sistema dejará el criterio como parámetro configurable sin aplicar regla definitiva.

8.4 Reglas de Negocio: Bienios

El sistema calcula y almacena la fecha del próximo bienio para cada funcionario/a (docente o asistente de la educación), en base a su fecha de antigüedad/ingreso a la dotación.

⚠ PENDIENTE DE GDP: La fecha base para el cálculo (fecha del contrato más antiguo registrado vs. fecha de ingreso a la dotación municipal/SLEP) debe ser definida por GDP antes del desarrollo.

El sistema genera alerta 'Bienio próximo' cuando falten N días (parámetro configurable, sugerido 30 días) para la fecha calculada.

8.5 Reglas de Negocio: Acuerdos Sindicales — Reducción Horaria

El sistema permite registrar, por RUT, la existencia de un acuerdo sindical de reducción horaria, indicando: fecha de inicio, fecha de término (si aplica), horas reducidas, y documento de respaldo (acta/resolución, cargado como adjunto PDF).

Mientras el acuerdo esté vigente, el total de horas máximas permitido para esa persona (RN-DOT-03) se ajusta restando las horas reducidas del tope de 44.

9. GESTIÓN DE TICKETS Y DISCREPANCIAS

9.1 Creación de Tickets

Toda discrepancia detectada (ya sea por el robot SIGE o por la validación cruzada entre sistemas internos) genera automáticamente un ticket con folio único.

El ticket incluye: folio único, fecha/hora de creación, tipo de discrepancia, sistema(s) involucrado(s), RUT afectado, campo en conflicto, valor en cada sistema, estado inicial (Pendiente).

La creación, edición, revisión y cierre de tickets está a cargo de la SUATP. Los establecimientos pueden responder tickets y adjuntar antecedentes, pero la administración formal del flujo es responsabilidad de la SUATP.

Todo requerimiento de ajuste puede iniciarse desde la plataforma (no solo por correo), garantizando trazabilidad completa del proceso.

9.2 Estados de los Tickets

Las discrepancias pueden tener los siguientes estados. El sistema registra automáticamente cada cambio de estado:

| Estado | Significado operativo | ¿Quién puede ejecutar la transición? |

| --- | --- | --- |

| Pendiente | Discrepancia detectada, sin respuesta del establecimiento. | Sistema (automático) |

| En revisión | El establecimiento o SUATP está analizando la discrepancia. | SUATP / Establecimiento |

| Observada | SUATP ha emitido una observación formal al establecimiento. | SUATP |

| Subsanada | El establecimiento ha respondido y tomado acción correctiva. | Establecimiento / SUATP |

| Aprobada | SUATP ha validado la corrección como suficiente. | Aprobador (Subdirectora SUATP) |

| Rechazada | SUATP ha rechazado la respuesta o corrección del establecimiento. | Aprobador (Subdirectora SUATP) |

| Resuelta | La discrepancia fue aclarada y los datos son consistentes. | SUATP |

| Cerrada | El ticket fue cerrado con o sin resolución formal. | SUATP |

| Vencida | El establecimiento no respondió dentro del plazo (1 semana). | Sistema (automático) |

| Escalada | Sin respuesta o resolución; escalada a Subdirectora SUATP y ATPT. | Sistema (automático) |

⚠ Un ticket 'Rechazado' puede reabrirse. La transición entre estados debe seguir el diagrama de flujo definido por SUATP. La SUATP puede cerrar un ticket sin respuesta del establecimiento solo cuando exista justificación registrada.

9.3 Adjuntos y Documentos de Respaldo

Los directores/as pueden adjuntar documentos en los tickets de discrepancia.

El formato permitido para documentos de respaldo es PDF.

El oficio del establecimiento es obligatorio únicamente para modificaciones del Sistema de Dotación (ajustes de horas, fuente de financiamiento, contrato, fecha de inicio o término, establecimiento o jardín asociado, reemplazos, cambios retroactivos u otros ajustes que modifiquen la dotación oficial).

No es obligatorio oficio para respuestas simples a discrepancias cuando no impliquen modificación del sistema.

10. SISTEMA DE ALERTAS

10.1 Panel de Alertas

Todas las alertas son visibles en un panel/dashboard de alertas. Las alertas con notificación por correo se envían adicionalmente a los responsables definidos. Toda alerta queda registrada con fecha de generación, fecha de resolución (si aplica) y usuario que la resolvió.

| Alerta | Condición de disparo | Severidad | Notifica a |

| --- | --- | --- | --- |

| Próximo a indefinido | Antigüedad del contrato alcanza el umbral configurable menos N días | Advertencia | GDP + Subdirectora + ATPT |

| Cambio a indefinido confirmado | Antigüedad del contrato supera el umbral configurable | Advertencia | GDP + Subdirectora + ATPT |

| Exceso de 44 horas (RUT consolidado) | Suma de horas por RUT > 44 (sin excepción autorizada) | Bloqueante | Usuario que ingresa el registro |

| Exceso de 10 horas tallerista SEP | Horas tallerista > 10 | Bloqueante | Usuario que ingresa el registro |

| Exceso de 15 horas Coordinador CRA | Horas CRA > 15 | Bloqueante | Usuario que ingresa el registro |

| Reemplazo próximo a finalizar | Fecha término reemplazo - hoy ≤ parámetro (def. 5 días hábiles) | Advertencia | ATPT del establecimiento |

| Bienio próximo | Fecha próximo bienio - hoy ≤ parámetro (def. 30 días) | Advertencia | GDP |

| Error de acceso a SIGE | Robot retorna error de autenticación | Advertencia | ATPT (diario) → Encargado sistema + Subdirectora (semana 3) |

| Discrepancia SIGE vs. Dotación | Diferencia de horas detectada por el robot | Advertencia | Establecimiento → ATPT (según flujo sección 3) |

| Idoneidad psicológica pendiente | Campo 'idoneidad psicológica' = Pendiente o No al activar contrato nuevo | Advertencia | GDP |

| Discrepancia validación cruzada | Diferencia detectada entre Dotación y Cargas Horarias / Carga Masiva / Reemplazos / Nuevas Contrataciones | Advertencia | GDP + SUATP |

| Excepción 44h próxima a vencer | Fecha de término de excepción autorizada ≤ 15 días | Advertencia | GDP + Aprobador |

| Sin datos SIGE desde [fecha] | Datos de un establecimiento no validados por el robot en más de 7 días | Advertencia | ATPT + encargado sistema |

| Discrepancia no respondida (vencida) | Establecimiento no respondió ticket en el plazo de 1 semana | Advertencia | Subdirectora SUATP + ATPT comunal |

11. USUARIOS, ROLES Y PERMISOS

11.1 Usuarios Identificados

ℹ Usuarios identificados en el levantamiento inicial: Felipe Armijo y Rosita Águila (SUATP / GDP). La matriz de roles propuesta debe ser validada y completada por la SUATP antes del desarrollo, incorporando los nombres/cargos definitivos de cada rol.

11.2 Matriz de Roles y Permisos

| Rol | Dotación Actual | Reemplazos | Talleristas SEP | Configuración |

| --- | --- | --- | --- | --- |

| Administrador/a del sistema | Lectura/Escritura total | Lectura/Escritura total | Lectura/Escritura total | Lectura/Escritura (todos los parámetros) |

| Aprobador (Subdirectora SUATP) | Lectura + Aprobación/Rechazo de modificaciones | Lectura + Aprobación/Rechazo | Lectura + Aprobación/Rechazo | Lectura/Escritura (umbrales, parámetros) |

| GDP (Gestión de Personas) | Lectura + solicitud de modificación | Lectura + modificación | Lectura + modificación | Puede solicitar modificación a SUATP. Autoriza excepciones de 44h. |

| ATPT Comunal | Lectura (su(s) comuna(s)/establecimiento(s)) | Lectura + creación de solicitudes | Lectura | Sin acceso |

| Director/a de establecimiento | Lectura (su establecimiento) + respuesta a discrepancias | Lectura (su establecimiento) | Lectura (su establecimiento) | Sin acceso |

| Encargado/a UTP | Lectura (su establecimiento) | Lectura (su establecimiento) | Lectura (su establecimiento) | Sin acceso |

| Consulta (solo lectura general) | Lectura | Lectura | Lectura | Sin acceso |

| Auditor/a | Lectura + historial completo | Lectura + historial completo | Lectura + historial completo | Sin acceso. No modifica nada. |

11.3 Condiciones Generales de Permisos

Toda acción de escritura (alta, modificación, aprobación) queda registrada en un log de auditoría con: usuario, fecha/hora, RUT afectado, campo modificado, valor anterior, valor nuevo, motivo.

Solo el rol 'Aprobador' puede habilitar excepciones al límite de 44 horas y modificar los parámetros configurables del sistema.

Solo GDP puede autorizar excepciones al límite de 44 horas (firma la excepción).

Los establecimientos educacionales y jardines infantiles solo pueden descargar reportes asociados a su propio establecimiento o jardín.

12. CARGA INICIAL Y ACTUALIZACIÓN DE DATOS

12.1 Carga Masiva Inicial

La carga inicial del Sistema de Control de Dotación se realizará mediante una planilla Excel institucional. El sistema debe:

Permitir carga masiva inicial con validación previa de errores.

Identificar registros duplicados (mismo RUT y establecimiento).

Detectar RUT inválidos (formato y dígito verificador).

Generar reporte de inconsistencias antes de confirmar la carga definitiva (validación interactiva).

Diferenciar entre datos cargados inicialmente y datos actualizados posteriormente por sistemas integrados, manteniendo trazabilidad de la fuente de origen de cada dato.

Permitir edición manual de datos cargados masivamente. Toda edición queda registrada en auditoría.

⚠ PENDIENTE: La plantilla Excel institucional para la carga inicial debe ser definida por GDP antes del desarrollo. Igualmente, el número aproximado de registros de dotación actual debe ser informado para dimensionar el proceso de carga.

12.2 Actualización Continua

Toda nueva contratación (Dotación Actual, Reemplazos o Talleristas SEP) genera notificación automática a GDP y SUATP.

El sistema se actualiza automáticamente con los datos provenientes del Sistema de Nuevas Contrataciones y del Sistema de Reemplazos, sin reingreso manual.

Cuando la edición manual afecte horas, fuente de financiamiento, contrato, vigencia, establecimiento asociado u otro dato crítico, se activa el flujo de modificación correspondiente.

13. AUDITORÍA Y TRAZABILIDAD

13.1 Alcance de la Auditoría

El sistema mantiene auditoría completa de las siguientes acciones:

| Tipo de acción auditada | Observaciones |

| --- | --- |

| Modificaciones de datos de dotación | Campo, valor anterior, valor nuevo, motivo, usuario. |

| Alta y baja de registros de funcionarios | Fecha, usuario, documento de respaldo. |

| Creación, edición y cierre de tickets | Incluye cambios de estado y comentarios. |

| Aprobación o rechazo de solicitudes | Usuario aprobador, fecha, motivo. |

| Carga y descarga de documentos | Tipo de documento, módulo, usuario. |

| Generación y descarga de reportes | Tipo de reporte, filtros aplicados, usuario. |

| Cambios de permisos y roles | Usuario administrador que realizó el cambio. |

| Ejecución del robot SIGE | Fecha, hora, resultado, discrepancias, errores de acceso. |

| Accesos fallidos al sistema | Usuario, IP, fecha/hora. |

| Actualización de credenciales SIGE | Usuario que actualizó, fecha, establecimiento afectado. |

| Autorización de excepciones al límite de 44h | GDP, motivo, resolución, período. |

⚠ PENDIENTE: Definir si la auditoría incluirá también lectura simple de registros o solo descargas, modificaciones y acciones críticas. Esta decisión afecta el diseño de base de datos y debe tomarse antes del inicio del desarrollo.

13.2 Campos del Registro de Auditoría

Usuario (RUN + nombre + rol).

Fecha y hora (timestamp del servidor).

Acción realizada (tipo de operación).

Módulo afectado.

Campo modificado (cuando corresponde).

Valor anterior.

Valor nuevo.

Documento asociado (si aplica).

Motivo de la acción.

IP del cliente (para accesos fallidos).

14. REPORTES

| Reporte | Contenido | Frecuencia / Disparo | Formato / Destinatarios |

| --- | --- | --- | --- |

| Reporte de actividades por establecimiento | Modificaciones, altas, bajas y discrepancias gestionadas por establecimiento en el período | Semanal (alineado al ciclo del robot SIGE) | .xlsx / GDP, SUATP, ATPT respectivo |

| Reporte de nuevas incorporaciones | Listado de altas del mes con parámetros completos | Mensual, disponible para descarga | .xlsx / GDP, SUATP |

| Reporte de modificaciones del mes | Listado de modificaciones ingresadas en el mes | Mensual, disponible para descarga | .xlsx / GDP, SUATP |

| Reporte consolidado de dotación | Dotación Actual + Reemplazos + Talleristas SEP | A demanda + mensual disponible para descarga | .xlsx / GDP, SUATP |

| Reporte de discrepancias SIGE | Diferencias detectadas por el robot, estado de resolución | Semanal, disponible para descarga | .xlsx / GDP, SUATP |

| Reporte de validación cruzada | Discrepancias entre Dotación y Cargas Horarias / Carga Masiva / Reemplazos / Nuevas Contrataciones | Semanal, disponible para descarga | .xlsx / GDP, SUATP |

| Reporte de alertas críticas | Cambios a indefinido, excesos de horas bloqueados, idoneidad pendiente | A demanda + alerta inmediata | Dashboard + correo / .xlsx / GDP, SUATP |

| Reporte de funcionarios itinerantes | Funcionarios con asignaciones en más de un establecimiento o jardín | A demanda | .xlsx / GDP, SUATP, ATPT |

| Reporte de excepciones autorizadas | Excepciones vigentes al límite de 44h con detalle de autorización | A demanda | .xlsx / GDP |

| Reporte de cierre mensual | Estado congelado de dotación al cierre del mes, con ajustes retroactivos posteriores indicados | Mensual (al ejecutar cierre) | .xlsx / GDP, SUATP |

| Hoja de vida del funcionario | Ficha individual con historial de contratos, documentos y modificaciones | A demanda | .xlsx o PDF / GDP, SUATP, Director/a, propio funcionario |

15. FUNCIONALIDADES MÍNIMAS DE LA VERSIÓN 1.0 (MVP)

La versión 1.0 deberá considerar todas las funcionalidades críticas identificadas para el control inicial de dotación. Las funcionalidades listadas a continuación constituyen el alcance mínimo esperado:

| # | Funcionalidad | Prioridad | Módulo |

| --- | --- | --- | --- |

| 1 | Gestión de Dotación Actual (CRUD completo con validaciones) | Crítica | Módulo 1 |

| 2 | Gestión de Reemplazos (CRUD completo con validaciones) | Crítica | Módulo 2 |

| 3 | Gestión de Talleristas SEP | Crítica | Módulo 3 |

| 4 | Comparación semanal automatizada con SIGE (robot) | Crítica | Integración SIGE |

| 5 | Alertas automáticas (todos los tipos definidos en sección 10) | Crítica | Transversal |

| 6 | Reportes descargables en .xlsx | Crítica | Reportes |

| 7 | Sistema de tickets de discrepancia con folio único | Crítica | Tickets |

| 8 | Log de auditoría completo | Crítica | Auditoría |

| 9 | Carga masiva inicial con validación previa | Crítica | Carga de datos |

| 10 | Integración con Sistema de Nuevas Contrataciones | Crítica | Integración |

| 11 | Integración con Sistema de Reemplazos | Crítica | Integración |

| 12 | Cálculo de 44 horas consolidadas por RUT | Crítica | Reglas de negocio |

| 13 | Control de excepciones autorizadas por GDP | Crítica | Reglas de negocio |

| 14 | Ficha única por funcionario | Crítica | Vistas |

| 15 | Identificación y validaciones de funcionarios itinerantes | Crítica | Módulo 1 |

| 16 | Cierre mensual de dotación con versión congelada | Alta | Módulo 1 |

| 17 | Registro de modificaciones retroactivas | Alta | Transversal |

| 18 | Descarga de reportes consolidados con filtros | Alta | Reportes |

| 19 | Gestión de idoneidad psicológica, bienios y acuerdos sindicales | Alta | Módulo 1 |

| 20 | Diferenciación establecimiento educacional / jardín infantil en todos los módulos | Alta | Transversal |

| 21 | Portal de autoservicio del funcionario para descarga de documentos propios | Media | Módulo 1 |

| 22 | Integración con Módulo PIE (alimentación automática de dotación) | Alta | Integración |

16. REQUERIMIENTOS NO FUNCIONALES

Los siguientes requerimientos son aplicables a todo el sistema y deben ser considerados en el diseño arquitectónico y la propuesta técnica:

16.1 Seguridad

Autenticación de usuarios: mínimo usuario + contraseña con política de contraseñas seguras. Se recomienda integración con Active Directory / Microsoft 365 o Clave Única del Estado.

Control de acceso basado en roles (RBAC) estricto según la matriz definida en la sección 11.

Todas las comunicaciones deben ir sobre HTTPS (TLS 1.2 o superior).

Las credenciales SIGE deben almacenarse cifradas. El mecanismo de cifrado debe ser propuesto por el desarrollador y validado por la contraparte técnica institucional.

Los documentos adjuntos (PDF de oficios, resoluciones) deben almacenarse de forma segura con control de acceso.

16.2 Disponibilidad y Performance

El sistema debe estar disponible en horario laboral extendido (lunes a viernes, 07:00 a 22:00 horas). La disponibilidad fuera de este horario es deseable pero no mandatoria.

El tiempo de respuesta de las consultas principales (lista de dotación, ficha de funcionario) no debe superar 3 segundos bajo carga normal.

El robot SIGE debe ejecutarse sin afectar la disponibilidad del sistema para los usuarios.

16.3 Compatibilidad

El sistema debe ser accesible desde navegadores web modernos (Chrome, Edge, Firefox) sin instalación de software adicional.

Los archivos descargables en .xlsx deben ser compatibles con Microsoft Excel 2016 o superior.

El sistema debe ser usable en dispositivos móviles (diseño responsive o aplicación móvil).

16.4 Mantenibilidad

El código fuente debe ser entregado al SLEP Chiloé junto con su documentación técnica (arquitectura, modelo de datos, manual de administración).

Los parámetros configurables definidos en la sección 8.2 deben ser modificables desde la interfaz de administración sin necesidad de reprogramación.

La tabla de proporcionalidad PIE y los catálogos de diagnósticos deben ser actualizables por el administrador del sistema sin reprogramación.

ANEXO 3: MÓDULO PIE

1. NOTA INTRODUCTORIA Y ALCANCE

Este documento describe los requerimientos funcionales de tres módulos complementarios del Sistema de Administración de Cargas Horarias del SLEP Chiloé: el Módulo PIE (Programa de Integración Escolar y Escuelas Especiales), el Módulo de Asistentes de la Educación y el Sistema de Dotación.

Estos tres módulos comparten información: el PIE alimenta al sistema de dotación con el personal profesional, los asistentes de educación se vinculan con el PIE cuando corresponde, y el sistema de dotación compara y sincroniza con SIGE. Por eso se documentan conjuntamente.

El documento está escrito en lenguaje de proceso y no contiene código fuente ni instrucciones de programación. Está dirigido a directivos, equipos de gestión, coordinadores/as PIE y Equipos multidisciplinarios en general.

1.1 Relación entre Módulos

| Módulo | Rol y relación |

| --- | --- |

| Módulo PIE | Registra estudiantes NEE, equipo de docentes especialistas y profesionales PIE y distribución de horas (Formulario 8162). Alimenta al Sistema de Dotación con el personal profesional PIE. |

| Módulo de Asistentes de la Educación | Registra a todos los funcionarios de apoyo no docente. Los técnicos de educación especial que forman parte del equipo PIE se registran aquí y se vinculan automáticamente al Módulo PIE. |

| Sistema de Dotación | Recibe información de personal desde el Módulo PIE. Controla el tope de 44 horas consolidadas por RUT en todos los módulos y sincroniza con SIGE. |

| SIGE / FUDEI (MINEDUC) | El módulo PIE interactúa con SIGE y con la plataforma FUDEI a través de un proceso automatizado (robot) que accede con claves SIGE de cada establecimiento. |

1.2 Definiciones y Siglas

| Término | — | Definición |

| --- | --- | --- |

| PIE | — | Programa de Integración Escolar. |

| NEE | — | Necesidades Educativas Especiales. |

| NEET | — | Necesidades Educativas Especiales de carácter Transitorias. Máximo 5 por curso. Vigencia hasta 2 años. Requieren reevaluación. |

| NEEP | — | Necesidades Educativas Especiales de carácter Permanentes. Máximo 2 por curso en postulación regular e indefinido para el proceso de postulación Excepciona, el cual se revisa caso a caso según características de cada establecimiento educacional que cuenta con PIE. |

| FUDEI | — | Formulario Único de Diagnóstico e Ingreso. Plataforma ministerial MINEDUC. Acceso con claves SIGE. |

| 8162 | — | Formulario MINEDUC de distribución oficial de horas PIE por establecimiento. |

| HC | — | Horas Cronológicas. |

| HP / HA | — | Horas Pedagógicas / Horas de Aula. |

| 65/35 | — | Proporción de horas lectivas/no lectivas. Arts. 69 y 80 DFL Nº1/1996. Regla general. |

| 60/40 | — | Proporción alternativa. Art. Cuarto Transitorio Ley 20.903. Docentes con reducción de carga por años de servicio. |

| ATPT | — | Asesor/a Técnico Pedagógico Territorial. |

| RBD | — | Rol Base de Datos de establecimiento educacional (código MINEDUC). |

| PAEC | — | Plan de Acompañamiento Emocional y Conductual (obligatorio para estudiantes con diagnóstico TEA). |

2. CONTEXTO NORMATIVO Y TIPOS DE NEE

2.1 Tipos de Necesidades Educativas Especiales

| Categoría | Descripción |

| --- | --- |

| NEET — Transitorias | Máximo 5 estudiantes con NEET por curso. La valoración de salud tiene vigencia de 2 años. El sistema alerta 2 meses antes del vencimiento. |

| NEEP — Permanentes | Máximo 2 estudiantes con NEEP por curso en postulación regular. Solo para NEEP existe postulación por excepcionalidad. La fecha de reevaluación se asigna manualmente por diagnóstico. Vigencias de 2, 3 o 5 años según diagnóstico. En el caso de las escuelas rurales/multigrado para el proceso de postulación regular PIE no existe límite en cuanto a la cantidad, al momento de postular a estudiantes NEEP. |

| Postulación Regular | Proceso de postulación para incorporar estudiantes con diagnóstico NEET y NEEP al PIE de cada establecimiento. |

| Postulación por Excepcionalidad | Solo para estudiantes con NEEP. Responde a las necesidades particulares de cada establecimiento. |

2.2 Tabla de Diagnósticos PIE y Vigencias de Valoración (Anexo 1 y 2)

El sistema utiliza el catálogo de diagnósticos PIE según normativa MINEDUC (Decreto 170/2009). Los diagnósticos se seleccionan desde lista desplegable; no se ingresan por texto libre.

| Emisor del diagnóstico | Necesidad Educativa Especial (NEE) | Glosa PIE | NEET/NEEP | Vigencia en Años (FUDEI) |

| --- | --- | --- | --- | --- |

| Fonoaudiólogo/a | Trastorno Específico del Lenguaje | TEL | NEET | Cada 2 años. |

| Educador/a Diferencial | Dificultades Específicas de  Aprendizaje | DEA | NEET | Cada 2 años. |

| Neurólogo/a – Médico  Familiar y/o Pediatra | Trastorno de Déficit Atencional  con o sin hiperactividad | TDA o TDAH | NEET | Cada 2 años. |

| Psicólogo/a | Funcionamiento Intelectual Limítrofe | FIL | NEET | Cada 2 años. |

| Psicólogo/a | Discapacidad Intelectual Leve Discapacidad Intelectual Moderada | DIL DIM | NEEP | Cada 2 años. |

| Neurólogo/a | Retraso Global del Desarrollo | RGD | NEEP | Cada 2 años. |

| Oftalmólogo/a Neurólogo/a | Discapacidad visual incluye  baja visión | Disc. Visual | NEEP | De 3 a 5 años. |

| Otorrino/a Neurólogo/a | Discapacidad Auditiva incluye  hipoacusia | Disc. Auditiva | NEEP | De 3 a 5 años. |

| Psicólogo/a | Discapacidad Intelectual Severa  Discapacidad Intelectual Profunda | DIS-DIP | NEEP | De 3 a 5 años. |

| Neurólogo/a Oftalmólogo/a Fisiatra u Otorrino/a | Discapacidad múltiple y sordoceguera | Disc. Múltiple | NEEP | De 3 a 5 años. |

| Neurólogo/a | Trastorno del Espectro Autista | TEA | NEEP | De 3 a 5 años. |

| Neurólogo/a | Disfasia Severa | Disfasia | NEEP | De 3 a 5 años. |

| Neurólogo/a | Graves Alteraciones de la  Relación y la Comunicación | GARC | NEEP | De 3 a 5 años. |

| Neurólogo/a | Síndrome de Down | S. Down | NEEP | De 3 a 5 años. |

Anexo 1: Tabla de Diagnósticos PIE, emisor y vigencias FUDEI.

Anexo 2: Antigüedad máxima de diagnóstico.

⚠  El sistema debe alertar 2 meses antes del vencimiento de la valoración de salud de cada estudiante. La alerta aplica independientemente de la vigencia definida por normativa para cada diagnóstico.

2.3 Proporción de Horas Lectivas y No Lectivas

| Proporción | Descripción y ejemplo |

| --- | --- |

| Tabla 65/35 (Arts. 69 y 80 DFL Nº1/1996) | Regla general. El 65% de las horas de contrato son horas lectivas (en aula). El 35% son horas no lectivas (planificación, coordinación, trabajo colaborativo). Ejemplo con 44h: → 38 horas lectivas + recreo + 12,5 horas no lectivas. |

| Tabla 60/40 (Art. Cuarto Transitorio Ley 20.903) | Aplica a docentes con 30 o más años de servicio o con reducción de carga por norma. El 60% son lectivas. El 40% no lectivas. Ejemplo con 44h: → 35 horas lectivas + recreo + 14,75 horas no lectivas. Impacta en la distribución de horas PIE del docente diferencial. |

ℹ  Las tablas completas de proporcionalidad están disponibles en el archivo 'Proporcionalidad de horas PIE.xlsx' (hoja TABLA PROPORCION HRS). Estas tablas son parámetros configurables del sistema, actualizables por el administrador sin reprogramación.

3. PLATAFORMA FUDEI E INTEGRACIÓN CON SIGE

3.1 Descripción del FUDEI

El FUDEI (Formulario Único de Diagnóstico e Ingreso) es una plataforma ministerial de MINEDUC que el SLEP debe usar para la postulación anual de estudiantes al PIE. El acceso se realiza con las claves SIGE de cada establecimiento.

3.2 Estados del FUDEI

| Estado | Color | Significado operativo |

| --- | --- | --- |

| Abierto | 🟠 Naranja | El establecimiento está en proceso de postulación activa. NO se puede postular estudiantes al PIE mientras el FUDEI esté en estado “ABIERTO”. |

| Finalizado | 🟢 Verde | Si el FUDEI se encuentra en estado FINALIZADO, cumple el criterio para proceder a la postulación, tanto del proceso regular como excepcional del PIE. |

3.3 Vista de Estado FUDEI por Establecimiento

Al seleccionar un establecimiento, el sistema muestra el listado de cursos con su estado FUDEI. A continuación, se ilustran los elementos principales de la interfaz:

Vista: Listado de establecimientos con PIE — sincrónico a SIGE

Vista: Cursos del establecimiento con estado FUDEI.

⚠  ELIMINAR las columnas 'Habilitado Subv.' y 'JECD' de la vista de establecimientos con PIE.

3.3.1 Íconos de navegación

Al presionar el ícono de “Alumnos”, se despliega la nómina de estudiantes NEE acorde al curso:

Ícono de expansión de curso — despliega nómina NEE

Vista: Nómina de estudiantes NEE por curso. Columnas 'POSTULADO' (manual) y 'Tipo NEE' (automático) según diagnóstico.

Al presionar el ícono de “Personal de apoyo”, se despliega la vista del curso, en el cual tendrán que ingresar rut correspondiente a cada personal y las horas de apoyo cronológicas correspondiente a cada docente y profesional de apoyo:

Ícono VER — accede a cursos del establecimiento

Vista: Nómina de “profesor de educación especial diferencial” y profesionales de apoyo por curso con NEET y NEEP según necesidad correspondiente a cada curso, acorde a la normativa vigente Decreto Supremo 170/2010.

3.4 Proceso Automatizado (Robot FUDEI)

El sistema ejecuta un proceso automatizado (robot/RPA) que ingresa con las claves SIGE de cada establecimiento a la plataforma FUDEI.

El robot consulta el estado del FUDEI por establecimiento (Abierto / Finalizado).

El robot descarga el documento FU (archivo PDF) y lo traslada a la plataforma PIE del sistema.

Si el robot no puede ingresar con la clave (error de autenticación), envía alerta automática al coordinador PIE del establecimiento, al profesional del Equipo de Inclusión Educativa y al ATPT acorde a cada comuna de apoyo.

El sistema registra la fecha de emisión diagnóstica y la fecha de reevaluación integral de cada estudiante según su FUDEI actual.

El sistema alerta cuando no se puede postular a un estudiante por dos razones posibles: (1) el FUDEI está abierto, o (2) la vigencia de la valoración de salud caducó.

El sistema siempre muestra el mensaje del error y cuál es la inconsistencia detectada.

3.5 Cursos Combinados

El sistema identifica y marca los cursos combinados según lo informado por cada establecimiento, el cual debe estar debidamente indicado igualmente en SIGE:

EJEMPLOS:

CURSO COMBINADO: 1° básico y 2° básico.

CURSO COMBINADO: 7° básico y 8° básico.

CURSO COMBINADO: 1° básico a 4° básico.

CURSO COMBINADO: 1° básico a 6° básico.

Cada establecimiento indica sus cursos combinados al configurar el sistema.

3.6 Simbología de Colores

El sistema aplica la misma simbología de colores en todos sus módulos (rojo, naranja, verde):

Simbología de colores: rojo (crítico), naranja (advertencia), verde (conforme)

4. NÓMINA DE ESTUDIANTES NEE (NÓMINA NEE)

La Nómina NEE es el registro oficial de todos los estudiantes con Necesidades Educativas Especiales del establecimiento. Es el documento base del Módulo PIE: sin estudiantes registrados, no hay equipo PIE que calcular ni horas que asignar.

ℹ  Su estructura actual se gestiona en el archivo 'DISTRIBUCIÓN PIE 2026', hoja 'NOMINA NEE 2026'. El sistema debe replicar y mejorar su funcionamiento, manteniendo la posibilidad de importar desde Excel con la misma estructura.

4.1 Vista de la Nómina NEE

Vista: Nómina NEE por establecimiento y curso. Columnas filtrables por diagnóstico y tipo NEE. Ícono de carga de documentos por estudiante.

4.2 Estructura de la Nómina NEE

El sistema registra la información de cada estudiante en los siguientes bloques, usando formularios con campos predefinidos y listas desplegables. No se ingresa por texto libre, salvo donde se indica.

4.2.1 Bloque: Identificación del Estudiante

| Campo | Tipo | Descripción / Validación |

| --- | --- | --- |

| Curso y letra | Lista (selección) | Ej: 1° Básico, Pre-kinder. El sistema identifica cursos combinados. |

| RUN y dígito verificador | Texto validado por SIGE | Validación de formato y dígito verificador. |

| Nombre completo | Texto validado por SIGE | Apellidos y nombres del estudiante. |

| Diagnóstico | Lista desplegable | Seleccionable desde el catálogo de diagnósticos PIE (Decreto 170/2009). Ver Anexo 1. Puede ser combinado (ej: TL/FIL/DI). |

| Tipo NEE | Calculado automático | NEET o NEEP, determinado automáticamente según el diagnóstico seleccionado. |

| Condición de postulación | Lista (selección) | Nuevo / En continuidad. |

| Estado de Postulación | Sí / No (manual) | Selección manual que indica si el estudiante fue postulado al PIE. |

| Observaciones del caso | Texto libre | Para condiciones especiales: 'Postulación excepcional 2026', 'Repitente 2025', cambio de establecimiento, etc. |

4.2.2 Bloque: Valoración de Salud

| Campo | Tipo | Descripción / Validación |

| --- | --- | --- |

| Especialidad médica | Lista (selección) | Ej: Neuróloga, Pediatra y/o Médico Familiar. |

| Nombre y RUN del profesional | Selección desde BD | Completado desde la base de datos del formulario de valoración de salud |

| Número de registro profesional | Texto | Registro de la entidad correspondiente. |

| Fecha de aplicación de la valoración | Fecha (dd.mm.aaaa) | Obligatoria. Editable manualmente por el administrador del sistema. |

| Fecha de reevaluación de la valoración de salud | Fecha (dd.mm.aaaa) | Editable manualmente por el administrador del sistema. |

| Informe de diagnóstico | Adjunto PDF | Archivo del informe según diagnóstico NEE. Cargado por el equipo del establecimiento; descargable por el Equipo de Inclusión Educativa del SLEP. |

| Formulario de Valoración de Salud | Adjunto PDF | Cargado por el establecimiento; descargable por el Equipo de Inclusión Educativa. Actualización anual de fechas. |

| FUDEI del estudiante | Adjunto PDF | Descargado por el robot o cargado por el equipo del establecimiento. Actualización anual en casos de reevaluación o cambio de diagnóstico. |

| PAEC (Plan de Acompañamiento Emocional y Conductual) | Adjunto PDF | OBLIGATORIO para estudiantes con diagnóstico TEA. Cargado por el equipo del establecimiento; descargable por el Equipo de Inclusión Educativa. |

4.2.3 Bloque: Evaluación Psicométrica

| Campo | Tipo | Descripción / Validación |

| --- | --- | --- |

| Nombre y RUN del profesional evaluador | Selección desde BD | Completado desde la base de datos de profesionales. |

| Instrumento de evaluación | Lista (selección) | WISC-V, WAIS (agregar calculo según edad-SIGE) |

| Puntaje CIT | Numérico | Cociente Intelectual Total. automatico |

| Fecha de emisión del diagnóstico / fecha de evaluación | Fecha emisión | Fecha |

| Fecha de reevaluación | Fecha reevaluación | Calculada según vigencia del diagnóstico (ver Anexo 1). Editable manualmente. |

4.2.4 Bloque: Evaluación de Conducta Adaptativa

| Campo | Tipo | Descripción / Validación |

| --- | --- | --- |

| Instrumento utilizado | Lista (selección) | ICAP, Vineland, ABAS II. |

| Dificultades en habilidades conceptuales. | Sí / No | Indicador por dimensión. |

| Dificultades en habilidades sociales. | Sí / No | Indicador por dimensión. |

| Dificultades en habilidades practicas. | Sí / No | Indicador por dimensión. |

4.2.5 Bloque: Evaluación Psicopedagógica

| Campo | Tipo | Descripción / Validación |

| --- | --- | --- |

| Nombre y RUN del profesional | Selección desde BD |  |

| Instrumento utilizado | Lista (selección) | EVALÚA N°XX, TabulaTest, Prueba informal, etc. |

| Fecha de emisión | Fecha |  |

| Fecha de reevaluación psicopedagógica | Fecha | Editable manualmente. |

4.2.6 Bloque: Evaluación Fonoaudiológica

| Campo | Tipo | Descripción / Validación |

| --- | --- | --- |

| Nombre y RUN del profesional | Selección desde BD | ESPECIFICAR ACORDE A LA PLATAFORMA DE POSTULACIÓN PIE |

| TEPROSIF — Puntaje y percentil/DS | Selección (5 campos) | Instrumento de evaluación fonoaudiológica. |

| TECAL — Puntaje y percentil/DS | Selección (5 campos) |  |

| STSG-R — Puntaje y percentil/DS | Selección (5 campos) |  |

| STSG-E — Puntaje y percentil/DS | Selección (5 campos) |  |

| IDETEL — Puntaje y percentil/DS | Numérico (2 campos) | (agregar calculo según edad-SIGE) |

| Fecha de evaluación | Fecha |  |

4.3 Funcionalidades de la Nómina NEE

Registrar estudiantes NEE por establecimiento, curso y diagnóstico usando formularios con campos predefinidos y listas desplegables. El diagnóstico no puede ingresarse por texto libre.

Importar nómina desde Excel con validación automática: detecta RUT inválidos, fechas en formato incorrecto, diagnósticos no reconocidos.

Actualizar anualmente la nómina: marcar estudiantes que cambian de curso, que se retiran o que cambian de establecimiento.

Cargar historial de estudiantes PIE.

Cargar los documentos de respaldo de cada estudiante (valorización de salud, FUDEI, PAEC) desde el equipo del establecimiento.

Cada carga de información debe identificar a la persona que la realizó (usuario del sistema, fecha y hora).

Desde el Equipo de Inclusión Educativa del SLEP Chiloé se puede descargar todos los archivos cargados.

Actualizar anualmente las fechas de valoración de salud y sus fechas de reevaluación.

Generar alerta cuando la valoración de salud de un estudiante vence y el FUDEI aún está activo para ese estudiante.

Generar alerta cuando un estudiante cumple los años máximos en PIE y debe salir o cambiar de modalidad.

Generar alerta cuando se retira un estudiante (permanente o transitorio), sincronizado con SIGE.

Modificar manualmente la fecha de reevaluación FUDEI cuando corresponda.

El horario de profesionales de apoyo con estudiante o grupo de estudiantes de intervención debe ser registrable.

Ver en una sola pantalla el listado de todos los estudiantes NEE del establecimiento con columnas filtrables por curso, diagnóstico y tipo (NEET/NEEP).

Mostrar resumen por establecimiento: total NEET, total NEEP, total NEE, cantidad por diagnóstico.

5. DISTRIBUCIÓN DE HORAS PIE — FORMULARIO 8162

El Formulario 8162 es la distribución oficial de horas PIE por establecimiento (formulario MINEDUC con ese número). Actualmente se gestiona en Excel (hoja '8162' del archivo DISTRIBUCIÓN PIE 2026). El sistema reemplaza este Excel con un módulo integrado que calcula, valida y genera el formulario automáticamente.

5.1 Estructura General del Formulario 8162

| Bloque | Descripción |

| --- | --- |

| Bloque 1: Docentes Diferenciales | Personal principal del equipo PIE. Sus horas se distribuyen por curso según el número de NEET y NEEP. Aplica proporción 65/35 o 60/40 según corresponda. Para cada curso: columna NEET y columna NEEP. |

| Bloque 2: Equipo Multidisciplinario | Profesionales del equipo PIE (psicólogo, terapeuta ocupacional, fonoaudiólogo, psicopedagogo, técnico en educación especial, trabajador social, kinesiólogo). Sus horas se distribuyen por curso sin distinción NEET/NEEP. |

| Bloque 3: Docentes en Trabajo Colaborativo | Docentes regulares con 3 horas de contrato (cronológicas) asignadas específicamente a un curso. Son horas NO lectivas, fuera del horario lectivo. Se registran separadas de los bloques anteriores. |

5.2 Vista del Formulario 8162 en el Sistema

Vista: Detalle de horas por curso con columnas 'Horas Equipo PIE' y 'Horas Trabajo Colaborativo Docente Regular'

ℹ  La columna 'Personal de Apoyo' debe renombrarse a 'Horas Equipo PIE'. Se debe agregar columna 'Horas Trabajo Colaborativo Docente Regular' a la derecha de la columna de horas del equipo PIE.

5.3 Bloque 1: Docentes Diferenciales

| Campo | Tipo | Descripción / Validación |

| --- | --- | --- |

| Nombre completo y RUN | Selección desde BD | Completado desde la base de datos de funcionarios del SLEP. |

| Horas asignadas por curso — NEET | Numérico | Columna NEET por curso (Pre-kinder, Kinder, 1°, 2°... hasta 4°TP según establecimiento). |

| Horas asignadas por curso — NEEP | Numérico | Columna NEEP por curso. |

| Total de Horas de Aula (HA) | Calculado | Suma de todas las horas pedagógicas asignadas. |

| Horas de Contrato | Numérico | Total de horas contratadas. Puede incluir nota '(Reducción)' si aplica Art. Transitorio Ley 20.903. |

| Proporción aplicada | 65/35 o 60/40 | Definida por establecimiento (un solo valor para todos los docentes diferenciales del mismo establecimiento). |

| Nota de reducción | Texto (opcional) | Ej: '44 horas con Reducción' para docentes con beneficios por años de servicio. |

| Horario de permanencia | Registro | Lunes a viernes: ingreso, salida, cursos asignados, trabajo colaborativo. |

⚠ La proporción (65/35 o 60/40) aplica a nivel de establecimiento: todos los docentes diferenciales del mismo establecimiento usan la misma proporción. El administrador del sistema la configura por establecimiento.

5.4 Bloque 2: Equipo Multidisciplinario

| Profesional | Características de distribución de horas |

| --- | --- |

| Psicólogo/a | Atiende por niveles (Básica y/o Media). Horas distribuidas por curso según NEE. |

| Terapeuta Ocupacional | Horas distribuidas por curso. Puede tener baja carga en cursos superiores. |

| Fonoaudiólogo/a | Horas distribuidas por curso. Mayor carga en niveles iniciales (Pre-kinder, Kinder, 1°). |

| Psicopedagogo/a | Horas distribuidas por curso cuando corresponde al perfil del establecimiento. |

| Técnico/a en Educación Especial | Horas de apoyo por curso. Se registran en este bloque y se vinculan al Módulo de Asistentes de la Educación. |

| Trabajador/a Social | Horas según diagnósticos de tipo psicosocial. |

| Kinesiólogo/a | Cuando corresponde por diagnósticos de tipo motor. |

| Campo | Tipo | Descripción / Validación |

| --- | --- | --- |

| Nombre completo y RUN | Selección desde BD |  |

| Horas asignadas por curso | Numérico | Una sola columna de horas (sin distinción NEET/NEEP para el equipo multidisciplinario). |

| Total de horas de contrato | Numérico | Validación de tope de 44h consolidadas sumando todos los establecimientos donde trabaja. |

| Condición de itinerante | Calculado | Si el profesional tiene horas en más de un establecimiento, el sistema lo identifica automáticamente como itinerante. |

| Horario de permanencia | Registro | Horario de atención por estudiante o grupo de estudiantes de intervención. |

5.5 Bloque 3: Docentes en Horas de Trabajo Colaborativo

El trabajo colaborativo es una instancia obligatoria donde los docentes de aula regular y el equipo PIE planifican juntos. Este bloque tiene características únicas que el sistema debe manejar correctamente:

Son 3 horas cronológicas que debe tener cada curso de manera obligatoria, acorde a la normativa vigente (Decreto Supremo N° 170)

NO son horas pedagógicas: se registran como horas cronológicas de colaboración, fuera del horario lectivo (Decreto Supremo N° 170: planificación, monitoreo, elaboración de planes de trabajo individualizados).

Por eso van FUERA de la carga horaria pedagógica del docente; el sistema las diferencia claramente del bloque de docentes diferenciales y del equipo multidisciplinario.

Cada docente en trabajo colaborativo tiene exactamente  horas asignadas a uno o más cursos específico (su curso de jefatura o donde hace más horas), respondiendo a una estrategia de apoyo definida por cada equipo directivo y de gestión en conjunto.

Puede haber más de un docente de trabajo colaborativo por curso en establecimientos más grandes.

Algunos docentes pueden tener 1 o 2 horas cronológicas de trabajo colaborativo.

Estas horas no se suman a las horas pedagógicas del docente para efectos del límite de 44 horas lectivas, ya que son horas de contrato no lectivas.

Las horas de trabajo colaborativo deben realizarse después del horario lectivo (clases), con la finalidad de resguardar y coincidir el trabajo colaborativo en conjunto con el Equipo PIE (docente especialista y/o profesionales de apoyo).

| Campo | Tipo | Descripción / Validación |

| --- | --- | --- |

| Nombre completo y RUN del docente | Selección desde BD | Docente regular del establecimiento. |

| Curso/s asignado/s | Lista (selección) | Curso al que se asignan las horas de trabajo colaborativo. |

| Horas de trabajo colaborativo | Numérico | Normalmente 3 horas cronológicas. Puede ser menor con nota de reducción. |

| Nota de reducción (si aplica) | Texto (opcional) | Indica si el docente tiene reducción de carga. |

Vista: Columna 'Horas Trabajo Colaborativo Docente Regular' — horas cronológicas del docente regular por curso

5.6 Tabla de Proporcionalidad PIE (Cuadro Horas)

La proporcionalidad de horas PIE define cuántas horas totales de docente diferencial corresponden según la cantidad de NEET y NEEP de cada curso. El sistema calcula automáticamente basado en esta tabla:

| Estudiantes NEE por curso | Total hrs contrato | Hrs docente cronológicas (65/35) | Hrs pedagógicas | Hrs profesionales cronológicas |

| --- | --- | --- | --- | --- |

| 5 NEET + 0 NEEP | 10 | 6 HC | 8 HP | 4 HC |

| 5 NEET + 1 NEEP | 13 | 8,25 HC | 11 HP | 4,75 HC |

| 5 NEET + 2 NEEP | 16 | 10,5 HC | 14 HP | 5,5 HC |

| 5 NEET + 3 NEEP | 19 | 12,75 HC | 17 HP | 6,25 HC |

| 5 NEET + 4 NEEP | 22 | 15 HC | 20 HP | 7 HC |

| 5 NEET + 5 NEEP | 25 | 17,25 HC | 23 HP | 7,75 HC |

| 5 NEET + 8 NEEP | 34 | 23,33 HC | 31 HP | 10 HC |

| 5 NEET + 10 NEEP | 40 | 29,5 HC | 38 HP | 11,5 HC |

ℹ  La tabla completa está disponible en el archivo 'Proporcionalidad de horas PIE.xlsx' (Hoja: Cuadro Horas). El sistema debe usar esta tabla como parámetro configurable, actualizable por el administrador sin reprogramación cuando MINEDUC modifique la normativa.

5.7 Lógica de Cálculo del Sistema

Horas totales de contrato (docente + profesional): determinadas según la combinación de NEET y NEEP del curso. Calculadas desde la tabla de proporcionalidad.

Horas docente cronológicas: calculadas aplicando la proporción 65/35 o 60/40 al total de horas de contrato.

Horas pedagógicas del docente: horas lectivas dentro de las horas cronológicas del docente diferencial.

Horas profesionales cronológicas: diferencia entre el total y las horas docente.

Las horas no lectivas del docente diferencial incluyen: planificación, coordinación PIE y trabajo colaborativo.

El sistema valida que las horas lectivas del 8162 sean consistentes con la proporción aplicada. Si detecta inconsistencia, genera alerta.

Al hacer clic en el RUN o nombre del funcionario, el sistema muestra las horas asignadas y las horas disponibles.

El sistema siempre muestra el mensaje del error y cuál es la inconsistencia.

5.8 Funcionalidades del Formulario 8162 en el Sistema

Registrar la distribución de horas de cada docente diferencial por curso, con columnas separadas para horas NEET y horas NEEP.

Registrar la distribución de horas de cada profesional del equipo multidisciplinario por curso.

Registrar los docentes de aula/regular de trabajo colaborativo (horas cronológicas) según cada curso.

Mostrar el total de horas por curso (sumando docentes diferenciales + equipo multidisciplinario) como fila de validación.

Mostrar el total de horas de trabajo colaborativo por curso como fila separada.

Calcular automáticamente las horas del docente diferencial usando la tabla de proporcionalidad PIE según los NEET y NEEP registrados por curso.

Alertar cuando las horas asignadas a un curso no son coherentes con el número de NEE registrado para ese curso.

Validar que ningún funcionario (docente diferencial o profesional) supere las 44 horas sumando todos sus establecimientos.

Indicar la proporción aplicada (65/35 o 60/40) por establecimiento y aplicarla a todos los cálculos del docente diferencial.

Registrar los casos de reducción de horas para docentes con beneficios por años de servicio.

Exportar el formulario 8162 en formato Excel, replicando la estructura actual del archivo, para envío a MINEDUC.

Mostrar la vista del 8162 por establecimiento: encabezado con nombre y RBD, proyección de matrícula PIE (NEET y NEEP por curso), y los tres bloques de personal.

Permitir al coordinador PIE o al director revisar y validar el 8162 antes de enviarlo.

Generar el resumen de horas totales PIE por establecimiento, útil para la postulación anual.

El sistema siempre muestra el mensaje del error y cuál es la inconsistencia cuando se genera una alerta.

6. REGLAS DE NEGOCIO — MÓDULO PIE

⚠  VERSIÓN INICIAL: En la versión 1.0, el módulo PIE no valida diagnósticos individuales, fechas de reevaluación individuales ni genera alertas de vencimiento documental automáticas por estudiante. Estas funcionalidades serán parametrizadas y activadas en fases posteriores. Toda regla PIE queda parametrizada y sujeta a validación normativa.

| Código | Regla | Descripción | Criticidad |

| --- | --- | --- | --- |

| RN-PIE-01 | PIE vinculado a estudiantes NEE | Las horas PIE deben estar respaldadas por NEET o NEEP registrados en el establecimiento. Si no hay NEE registrados, el sistema alerta. | Advertencia |

| RN-PIE-02 | Brecha de equipo PIE | El sistema calcula la diferencia entre profesionales requeridos y asignados. La brecha se muestra en el reporte PIE y en el dashboard. | Advertencia |

| RN-PIE-03 | Coordinación PIE obligatoria | Todo establecimiento con PIE activo debe registrar horas de coordinación PIE. El sistema alerta si no están registradas. | Informativa |

| RN-PIE-04 | Trabajo colaborativo — 3 horas fuera de horario lectivo | Se registran 3 horas cronológicas de trabajo colaborativo por docente por curso, fuera del horario lectivo. El sistema valida que estas horas sean después del horario de clases. | Advertencia |

| RN-PIE-05 | Máximo NEET por curso: 5 estudiantes | Máximo 5 estudiantes NEET por curso. El sistema bloquea si se supera. | Bloqueante |

| RN-PIE-06 | Máximo NEEP por curso: 2 estudiantes | Máximo 2 estudiantes NEEP por curso en postulación regular. El sistema bloquea si se supera. | Bloqueante |

| RN-PIE-07 | Tope de 44 horas por RUT | Los profesionales PIE no pueden superar las 44 horas semanales sumando todos sus establecimientos. | Bloqueante |

| RN-PIE-08 | Fuente PIE solo en establecimientos con PIE activo | No se pueden asignar horas PIE a establecimientos sin PIE activo ni a jardines VTF. | Bloqueante |

| RN-PIE-09 | Alerta de valorización por vencer | El sistema alerta 2 meses antes del vencimiento de la valorización de salud de cada estudiante. | Advertencia |

| RN-PIE-10 | FUDEI abierto impide postulación | Si el FUDEI está en estado 'Abierto', el sistema indica que no se puede postular y muestra el motivo. | Informativa |

| RN-PIE-11 | Técnicos PIE desde módulo de asistentes | Los técnicos de educación especial del equipo PIE se vinculan automáticamente desde el Módulo de Asistentes de la Educación. | Automático |

| RN-8162-01 | Coherencia NEET/NEEP ↔ horas asignadas | Las horas asignadas a un curso en el 8162 deben ser coherentes con el número de NEET y NEEP registrado. El sistema usa la tabla de proporcionalidad para validar. | Advertencia |

| RN-8162-02 | Trabajo colaborativo fuera de carga lectiva | Las horas de trabajo colaborativo son horas de contrato cronológicas. No se suman a las horas pedagógicas del docente para efectos de la carga horaria. | Automático |

| RN-8162-03 | Proporción 65/35 o 60/40 por establecimiento | Cada establecimiento aplica una sola proporción a todos sus docentes regulares y diferenciales. El administrador define cuál aplica. | Bloqueante |

| RN-8162-04 | Tope 44 horas docentes y profesionales | Ningún docente diferencial ni profesional del equipo multidisciplinario puede superar 44 horas sumando todos sus establecimientos. | Bloqueante |

| RN-8162-05 | Docentes TC: 3 horas por curso | Cada docente de trabajo colaborativo tiene exactamente 3 horas asignadas a un curso. Si tiene reducción de carga, puede ser menos, registrado con nota. | Advertencia |

| RN-8162-06 | Técnicos en equipo multidisciplinario ↔ asistentes | Los técnicos de educación especial del bloque multidisciplinario deben estar registrados también en el módulo de asistentes. | Bloqueante |

| RN-8162-07 | Tabla de proporcionalidad actualizable | La tabla de proporcionalidad PIE (Cuadro Horas) es un parámetro del sistema. El administrador puede actualizarla cuando MINEDUC cambie la normativa. | Automático |

| RN-8162-08 | Validación por curso con matrícula | El sistema verifica que los cursos registrados en el 8162 existan en la matrícula del establecimiento. No se pueden registrar cursos inexistentes. | Bloqueante |

| RN-PIE-12 | PAEC obligatorio para estudiantes TEA | El Plan de Acompañamiento Emocional y Conductual es obligatorio para estudiantes con diagnóstico TEA. El sistema alerta si no está cargado. | Advertencia |

| RN-PIE-13 | Muestra siempre el error | El sistema siempre muestra el mensaje de error y cuál es la inconsistencia detectada. No oculta ni suprime alertas. | Automático |

7. GESTIÓN DE ESTABLECIMIENTOS CON PIE

7.1 Vista por Establecimiento

| Campo | Tipo | Descripción / Validación |

| --- | --- | --- |

| PIE activo | Sí / No | Si es Sí, habilita todos los campos y cálculos del módulo PIE para ese RBD. Sincrónico con SIGE. |

| Cantidad de NEET por curso | Numérico | Número de estudiantes con NEE Transitoria en cada curso. |

| Cantidad de NEEP por curso | Numérico | Número de estudiantes con NEE Permanente en cada curso. |

| Total NEET + NEEP | Calculado automático | Base para el cálculo de dotación PIE requerida. |

| Cursos combinados | Indicador + descripción | El sistema identifica y marca los cursos combinados según lo informado por cada establecimiento. |

| Equipo PIE requerido | Calculado | Profesionales que la normativa indica como necesarios, según cantidad de NEE. |

| Equipo PIE asignado | Registro | Profesionales efectivamente asignados al establecimiento. |

| Brecha de equipo PIE | Calculado | Diferencia entre requerido y asignado, por tipo de profesional. |

| Horas de coordinación PIE | Numérico | Horas asignadas para la coordinación del equipo PIE. |

| Estado de suficiencia | Semáforo | Suficiente (verde) / Brecha menor (naranja) / Brecha crítica (rojo). |

| Claves SIGE | Restringido | Para integración con FUDEI. Gestionadas con acceso controlado y cifrado. |

7.2 Módulo de Carga de Información (Establecimientos)

Los coordinadores PIE o docentes del equipo registran información en el sistema principalmente mediante selección (no redacción libre). Las acciones principales son:

Seleccionar datos del estudiante desde listas predefinidas (diagnóstico, tipo NEE, profesionales).

Cargar archivos obligatorios: Valoración de Salud, FUDEI y PAEC (obligatorio para estudiantes TEA).

Cada carga identifica a la persona que realiza la subida de información (usuario, fecha y hora del sistema).

Distribuir horas del Equipo PIE por curso: horas cronológicas de docente diferencial, profesionales, técnicos y trabajo colaborativo.

Registrar el horario de permanencia del funcionario/a (lunes a viernes: ingreso, salida, cursos, trabajo colaborativo, etc.).

Indicar si son itinerantes, en caso que corresponda.

Al hacer clic en el RUT o nombre del funcionario, el sistema muestra las horas asignadas y las horas disponibles.

Registrar el horario de profesionales de apoyo con estudiante o grupo de estudiantes de intervención.

Registrar el horario de docentes diferenciales: horas lectivas y no lectivas.

Cargar toda la matrícula PIE y seleccionar los estudiantes, diagnóstico, fechas de valoración, FUDEI y documentación correspondiente.

⚠ El sistema genera alertas cuando no se cumple la cantidad de horas según normativa, ya sea por un número menor o mayor a lo requerido, para que se puedan realizar los ajustes. Siempre muestra el mensaje del error y cuál es la inconsistencia.

8. MÓDULO DE ASISTENTES DE LA EDUCACIÓN

Los asistentes de la educación son todos los funcionarios que trabajan en los establecimientos en roles de apoyo no docente. Este módulo gestiona su registro, sus horas y su vinculación con el módulo PIE cuando corresponde.

8.1 Tipos de Asistentes de la Educación

| Tipo | Descripción |

| --- | --- |

| Auxiliares de servicio | Encargados de aseo, mantenimiento y servicios generales del establecimiento. |

| Técnicos en educación | Apoyo técnico en sala. Los que son parte del equipo PIE se vinculan al módulo PIE. |

| Administrativos | Encargados de labores administrativas: secretaría, contabilidad básica, etc. |

| Inspectores | Apoyo en convivencia escolar e inspectoría general. |

| Auxiliares de vigilancia / paradocentes | Apoyo en la seguridad y supervisión de estudiantes. |

| Manipuladoras de alimentos | Encargadas del servicio de alimentación JUNAEB. |

| Técnicos de educación especial | Parte del equipo PIE. Se registran en este módulo y se vinculan automáticamente al módulo PIE. |

| Talleristas SEP | Contratados con financiamiento SEP para actividades extracurriculares. Máximo 10 horas de contrato. |

| Choferes | Transporte escolar. El sistema permite especificar funciones reales aunque el cargo en contrato diga 'auxiliar'. |

| Coordinadores CRA | Encargados del Centro de Recursos de Aprendizaje. Máximo 15 horas semanales. |

8.2 Campos del Registro por Asistente

| Campo | Tipo | Descripción / Validación |

| --- | --- | --- |

| RUN y nombre | Texto validado | Identificador único del funcionario. |

| Cargo | Lista (selección) | Cargo formal según contrato. |

| Función real | Texto + lista | Descripción de la función que realmente desempeña. El cargo puede decir 'auxiliar' y la función real ser 'chofer'. |

| Estamento | Lista (selección) | Asistente de la educación / personal no docente. |

| Calidad jurídica | Lista (selección) | Titular, contrata, honorarios, reemplazante. |

| Horas de contrato | Numérico | Total de horas semanales contratadas. |

| Establecimiento(s) | Lista múltiple | Puede tener asignación en más de un establecimiento. |

| Condición de itinerante | Calculado | Detectada automáticamente si tiene horas en más de un establecimiento. |

| Vinculación PIE | Booleano / Calculado | Si es técnico de educación especial parte del equipo PIE. |

| Personal SEP | Booleano | Si es tallerista o personal financiado con SEP. |

| Medios de verificación SEP | Adjuntos PDF | Planificaciones, plan de trabajo y respaldos documentales del personal SEP. |

| Contrato indefinido | Alerta calculada | El sistema alerta cuando un asistente pasa a calidad jurídica indefinida. |

| Bienios | Numérico | Años de servicio para cálculo correcto de bienios. |

8.3 Funcionalidades del Módulo de Asistentes

Registrar a todos los asistentes de educación por establecimiento.

Diferenciar el cargo formal del contrato de la función real que desempeña.

Permitir que el director/a del establecimiento visualice la dotación vigente de su establecimiento y pueda describir las funciones reales de sus asistentes.

Registrar la descripción de las funciones de los talleristas SEP.

Permitir solicitar modificaciones u observaciones sobre asistentes mediante un botón en el sistema (generando ticket con folio único).

Los asistentes que son parte del equipo PIE (técnicos de educación especial) se ingresan en este módulo y se vinculan automáticamente al módulo PIE.

Para el personal SEP, el sistema permite cargar los medios de verificación: respaldos, planificaciones y planes de trabajo.

Coordinar con el sistema de dotación cuando hay renuncias o reducciones de personal.

El sistema alerta cuando un asistente pasa a calidad jurídica indefinida.

Registrar bienios y años de servicio para su correcto cálculo.

Los talleristas SEP tienen un máximo de 10 horas de contrato. El sistema bloquea si se supera.

El coordinador CRA tiene máximo 15 horas semanales. El sistema bloquea si se supera.

El sistema permite descargar la hoja de vida del funcionario, incluyendo contratos y nombramientos.

Todos los tipos de reporte de asistentes pueden descargarse del sistema.

9. USUARIOS, ROLES Y PERMISOS

| Perfil | Puede ver | Puede hacer | Restricciones |

| --- | --- | --- | --- |

| Administrador/a del sistema | Todos los módulos | Todo | Sin restricciones |

| Coordinación PIE (nivel central) | PIE todos los establecimientos | Registrar equipo, validar suficiencia, ver FUDEI | Sin fichas individuales NEE privadas |

| ATPT Comunal | Establecimientos de su zona | Validar, observar, coordinar con establecimientos | No aprueba modificaciones |

| Gestión de Personas / SUATP | Dotación y asistentes PIE | Registrar y editar, recibir notificaciones | Sin datos de diagnósticos de estudiantes |

| Director/a de establecimiento | Su propio RBD | Ver dotación PIE, registrar asistentes, cargar respaldos, responder tickets | No ve información de otros RBD |

| Encargado/a UTP | Su propio RBD | Igual que director/a en su RBD | Sin aprobaciones |

| Coordinador/a PIE del establecimiento | Su propio RBD | Cargar nómina NEE, documentos, 8162, FUDEI | No ve información de otros RBD |

| Usuario de Consulta | Reportes autorizados | Solo descargar reportes autorizados | Solo lectura |

| Auditor/a | Historial completo | Solo lectura | No modifica nada |

Toda carga de información en el sistema debe identificar a la persona que la realizó: usuario, fecha y hora (trazabilidad completa).

Toda acción de escritura (alta, modificación, carga de documentos, aprobación) queda registrada en el log de auditoría.

10. REPORTES DEL MÓDULO PIE Y ASISTENTES

Todos los reportes son exportables en Excel (.xlsx) o PDF según se indica. Los reportes no se envían automáticamente por correo; se mantienen disponibles para descarga por los usuarios autorizados.

| Nombre del reporte | Contenido | Formato |

| --- | --- | --- |

| Reporte de establecimientos con PIE | Estado del equipo, brechas y NEET/NEEP por establecimiento. | Excel / PDF |

| Nómina de estudiantes PIE por establecimiento | Listado completo con diagnóstico, tipo, estado del FUDEI y documentación. | Excel / PDF |

| Reporte de brechas PIE | Establecimientos con equipo insuficiente: tipo de profesional faltante y magnitud. | Excel / PDF |

| Reporte de valorizaciones por vencer | Estudiantes cuya valorización vence en los próximos 2 meses. | Excel |

| Reporte de FUDEI por establecimiento | Estado del FUDEI, fechas y pendientes. | Excel / PDF |

| Reporte de profesionales PIE | Listado de profesionales, especialidad, horas y establecimientos. | Excel |

| Reporte de trabajo colaborativo | Horas registradas de trabajo colaborativo por establecimiento y por curso. | Excel |

| Formulario 8162 por establecimiento | Reporte oficial con distribución de horas PIE: docentes diferenciales, equipo multidisciplinario y trabajo colaborativo, con proporcionalidad aplicada. | Excel |

| Nómina NEE por establecimiento | Listado completo de estudiantes NEE con diagnóstico, fechas de valoración, profesionales evaluadores y estado de las evaluaciones. | Excel / PDF |

| Consolidado NEET/NEEP por establecimiento | Total de NEET y NEEP por curso y por establecimiento. Útil para validar la dotación PIE requerida. | Excel |

| Reporte de coherencia 8162 ↔ Nómina NEE | Compara las horas asignadas en el 8162 con los NEET/NEEP registrados en la nómina. Identifica cursos con inconsistencias. | Excel |

| Reporte consolidado PIE SLEP | Vista global de todos los establecimientos con PIE: estado y brecha. | Excel / PDF |

| Reporte de asistentes de educación | Listado completo de asistentes por establecimiento, cargo, función real y horas. | Excel |

| Hoja de vida del funcionario | Ficha individual del asistente o profesional con historial de contratos y documentos. | Excel / PDF |

11. ALERTAS — MÓDULO PIE Y ASISTENTES

| Alerta | Condición de disparo | Severidad | Notifica a |

| --- | --- | --- | --- |

| Valorización por vencer | Fecha de vencimiento de valorización de salud ≤ 2 meses | Advertencia | Coordinador PIE + ATPT |

| FUDEI abierto — no se puede postular | Estado FUDEI = Abierto al intentar postular | Informativa | Usuario que intenta postular |

| Valorización caducada — no se puede postular | Fecha de vencimiento de valorización ≤ hoy | Advertencia | Coordinador PIE + ATPT |

| Error de acceso FUDEI/SIGE | Robot no puede ingresar con las claves | Advertencia | Coordinador PIE + ATPT |

| Brecha crítica de equipo PIE | Equipo asignado insuficiente para la cantidad de NEE | Advertencia | Coordinación PIE nivel central + ATPT |

| Sin horas de coordinación PIE | Establecimiento con PIE sin horas de coordinación registradas | Informativa | ATPT + Coordinación PIE nivel central |

| Sin trabajo colaborativo registrado | Establecimiento con PIE sin horas de trabajo colaborativo | Advertencia | ATPT + Coordinación PIE nivel central |

| Exceso NEET por curso (>5) | NEET registrados en un curso superan 5 | Bloqueante | Usuario que registra |

| Exceso NEEP por curso (>2) | NEEP registrados en un curso superan 2 (postulación regular) | Bloqueante | Usuario que registra |

| Inconsistencia 8162 ↔ NEET/NEEP | Horas en el 8162 no coherentes con la tabla de proporcionalidad | Advertencia | Coordinador PIE + ATPT |

| Docente diferencial supera 44h | Suma de horas del docente en todos los establecimientos > 44h | Bloqueante | Usuario que registra |

| Profesional PIE supera 44h | Suma de horas del profesional en todos los establecimientos > 44h | Bloqueante | Usuario que registra |

| PAEC no cargado (estudiante TEA) | Estudiante con diagnóstico TEA sin PAEC cargado | Advertencia | Coordinador PIE + ATPT |

| Tallerista SEP supera 10h | Horas de tallerista SEP > 10h | Bloqueante | Usuario que registra |

| Coordinador CRA supera 15h | Horas del coordinador CRA > 15h | Bloqueante | Usuario que registra |

| Asistente pasa a indefinido | Calidad jurídica del asistente alcanza umbral de indefinido | Advertencia | GDP + ATPT |

| Retiro de estudiante PIE | Estudiante marcado como retirado en SIGE | Informativa | Coordinador PIE del establecimiento |

12. HOJA DE RUTA Y DASHBOARD INTERACTIVO

⚠  Los elementos de dashboard presentados a continuación fueron elaborados para uso referencial como guía normativa. Pueden contener imprecisiones. Se presentan como insumo de diseño para el desarrollador, no como especificación definitiva.

Los siguientes elementos ilustran el tipo de visualización esperada para el módulo PIE. El desarrollador puede tomarlos como referencia de diseño:

Dashboard PIE — panel de estado general por establecimiento (vista referencial)

Dashboard interactivo PIE — distribución de NEE y equipo por establecimiento (vista referencial)

Dashboard interactivo PIE — vista de brechas y alertas por establecimiento (vista referencial)

Dashboard interactivo PIE — distribución de horas por profesional y curso (vista referencial)

Dashboard interactivo PIE — horarios y disponibilidad de profesionales (vista referencial)

13. BASES DE DATOS REQUERIDAS

| Base de datos | Descripción |

| --- | --- |

| Listado de establecimientos con PIE | 101 RBD con PIE activo, actualizados anualmente y sincronizados con SIGE. |

| Nómina de estudiantes PIE por establecimiento | RUN, nombre, curso, tipo (NEET/NEEP), diagnóstico, fechas de valorización, historial. |

| Claves SIGE por establecimiento | Para integración con FUDEI. Acceso restringido, cifrado y controlado. |

| Catálogo de diagnósticos PIE | Según clasificación MINEDUC (Decreto 170/2009). Selección desde lista; no texto libre. |

| Fechas de emisión y vencimiento de valorización | Por estudiante. Se actualiza anualmente para los casos que requieren reevaluación o cambio. |

| Listado de profesionales PIE por establecimiento | Con RUN, cargo, horas, establecimiento(s) y tipo de profesional. |

| BD de asistentes de educación | RUN, nombre, cargo, función real, establecimiento, horas, calidad jurídica, vinculación PIE. |

| BD de talleristas SEP | Con horas máximas, descripción de funciones y medios de verificación. |

| BD de cursos por establecimiento | Incluyendo identificación de cursos combinados por establecimiento. |

| Tabla de proporcionalidad PIE (Cuadro Horas) | Parámetro configurable. Fuente: 'Proporcionalidad de horas PIE.xlsx', Hoja 'Cuadro Horas'. |

| Tabla de proporciones lectivas/no lectivas | Parámetro configurable. Fuente: 'Proporcionalidad de horas PIE.xlsx', Hoja 'TABLA PROPORCION HRS'. Valores para 65/35 y 60/40. |

| Log de robot FUDEI/SIGE | Fecha, hora, resultado, errores de acceso por establecimiento. |

| Log de auditoría PIE | Usuario, fecha/hora, módulo, campo, valor anterior, valor nuevo, acción. |

| BD de usuarios del sistema | Coordinación PIE nivel central, ATPT comunales, directores, coordinadores PIE de establecimiento. |

14. FUNCIONALIDADES MÍNIMAS DE LA VERSIÓN 1.0 (MVP)

| # | Funcionalidad | Prioridad | Módulo |

| --- | --- | --- | --- |

| 1 | Gestión de establecimientos con PIE activo (nómina, equipo, brechas) | Crítica | Módulo PIE |

| 2 | Nómina NEE completa con todos los bloques de evaluación (sección 4.2) | Crítica | Módulo PIE |

| 3 | Formulario 8162 integrado con cálculo automático de proporcionalidad | Crítica | Módulo PIE |

| 4 | Robot FUDEI/SIGE para consulta de estado y descarga de documento FU | Crítica | Integración FUDEI |

| 5 | Alertas automáticas definidas en sección 11 | Crítica | Transversal |

| 6 | Catálogo de diagnósticos PIE según Decreto 170/2009 (sin texto libre) | Crítica | Módulo PIE |

| 7 | Carga y descarga de documentos: valorización de salud, FUDEI, PAEC | Crítica | Módulo PIE |

| 8 | Gestión de asistentes de educación (CRUD completo) | Crítica | Asistentes |

| 9 | Vinculación automática técnicos de educación especial ↔ equipo PIE | Crítica | Integración PIE-Asistentes |

| 10 | Trazabilidad de carga: identificación de usuario, fecha y hora en cada carga | Crítica | Transversal |

| 11 | Reportes descargables en .xlsx y PDF definidos en sección 10 | Crítica | Reportes |

| 12 | Diferenciación de cursos combinados por establecimiento | Alta | Módulo PIE |

| 13 | Importación de nómina NEE desde Excel con validación previa | Alta | Módulo PIE |

| 14 | Actualización anual de nómina NEE (altas, bajas, cambios de curso) | Alta | Módulo PIE |

| 15 | Dashboard de estado PIE por establecimiento con semáforo de suficiencia | Alta | Módulo PIE |

| 16 | Tabla de proporcionalidad como parámetro configurable por el administrador | Alta | Módulo PIE |

| 17 | Exportación del 8162 en formato Excel para envío a MINEDUC | Alta | Módulo PIE |

| 18 | Registro de horario de permanencia de profesionales PIE | Media | Módulo PIE |

| 19 | Historial de cambios de establecimiento o curso de estudiantes NEE | Media | Módulo PIE |

ANEXO 4: SISTEMA UPCG

1. CONTEXTO Y PROPÓSITO

1.1 Antecedentes institucionales

El SLEP Chiloé es un servicio público desconcentrado que administra la educación pública en diez comunas de la provincia de Chiloé, operando en un territorio insular con condiciones de dispersión geográfica y conectividad acotada. Cada año, el Servicio debe cumplir y reportar múltiples instrumentos de gestión ante el Mineduc, la DIPRES y organismos de control, incluyendo auditorías internas y externas.

Para el año 2025 se administraron aproximadamente 100 indicadores; a partir del año 2026 se proyecta superar los 400 indicadores activos, distribuidos en los siguientes instrumentos:

| Instrumento | Descripción |

| --- | --- |

| CGE — Convenio de Gestión Educativa | Instrumento central de rendición ante Mineduc, con metas multianuales y cortes anuales. |

| PMG — Programa de Mejoramiento de la Gestión | Sistema ministerial de mejora con indicadores de procesos internos. |

| CDC — Convenio de Desempeño Colectivo | Compromisos colectivos del equipo directivo SLEP. |

| PEL — Plan Estratégico Local | Planificación estratégica 2025–2031 del SLEP Chiloé. |

| PAL — Plan Anual Local | Operacionalización anual del PEL, con acciones e hitos por unidad. |

| ADP EE — Alta Dirección Pública de EE | Convenios individuales de desempeño de directores de establecimientos seleccionados vía ADP. |

| ADP Subdirecciones | Convenios individuales de las cinco subdirecciones del nivel central SLEP. |

| BGI — Balance de Gestión Integral | Reporte anual de gestión institucional consolidado. |

1.2 El problema que se resuelve

La gestión del cumplimiento institucional presenta hoy cuatro dolores críticos:

Evidencias dispersas y sin trazabilidad: archivos en carpetas, correos y versiones desactualizadas sin orden, lo que genera crisis en auditorías y cierres de trimestre.

Ausencia de ciclo de revisión controlado: no existe registro formal de quién cargó, cuándo se observó, cuánto tardó la corrección y cuál es la versión vigente aprobada.

Sistema de almacenamiento sin workflow: el repositorio actual solo guarda archivos pero no activa procesos ni genera alertas, recordatorios ni estados.

Reportería manual intensiva: consolidar avances, buscar evidencias y armar informes (mensuales, trimestrales, semestrales, anuales) consume tiempo crítico del equipo de control de gestión.

1.3 Objetivo general del sistema

| Objetivo del SCG |

| --- |

| Construir un Sistema de Control de Gestión (SCG) que centralice indicadores, Medios de Verificación (MV), planes, riesgos y reportes, con trazabilidad completa, alertas automatizadas, repositorio oficial en SharePoint y un modelo de datos estructurado que alimente tableros Power BI. El sistema debe transformar el cumplimiento institucional en un flujo controlado, auditable y reproducible, donde cada indicador tiene responsables definidos, plazos, evidencias y un ciclo de revision-observacion-aprobacion con trazabilidad total. Aplica a todos los instrumentos de gestión relevantes del SLEP Chiloé. |

1.4 Alcance del sistema

La primera versión del SCG (MVP) debe cubrir:

Todos los instrumentos de gestión listados en la sección 1.1.

Migración histórica: año 2025 completo (todos los instrumentos) y año 2024 (solo PMG). El sistema debe quedar habilitado para migración posterior si no se ejecuta en V1.

Usuarios del nivel central SLEP (subdirecciones y UPCG) y referentes de establecimientos educacionales.

Integración con Microsoft 365 (autenticación), SharePoint (repositorio documental) y Power BI (analítica).

Lo que el sistema NO hace en V1:

No valida automáticamente el contenido técnico de los MV. La validación inteligente del cumplimiento depende de la nota técnica del indicador y del juicio profesional del Referente Técnico UPCG. El sistema facilita y estructura esa revisión humana, pero no la reemplaza.

No envía resoluciones ni oficia automáticamente a organismos externos.

2. ROLES Y PERMISOS

2.1 Principios de la gestión de roles

Un mismo usuario puede tener múltiples roles simultáneos.

Los permisos operan por rol + asignación de cartera. El Referente Técnico solo ve y aprueba los indicadores que UPCG le asignó; el Responsable solo ve sus propios indicadores.

El sistema debe soportar subrogancias temporales: asignación de acceso a un subrogante por rango de fechas específico, sin modificar al responsable titular.

UPCG puede reasignar carteras entre Referentes Técnicos en cualquier momento (vacaciones, contingencias, cambios organizacionales).

2.2 Matriz de roles y permisos

| Rol | Usuarios típicos | Permisos principales | Restricciones |

| --- | --- | --- | --- |

| Administrador del Sistema (Admin UPCG) | Coordinadora UPCG y 1 alternante designado | Configurar catálogos completos (instrumentos, indicadores, fichas, MV, fechas, metas, ponderaciones). Agregar/editar/desactivar usuarios. Asignar roles y carteras. Crear carpetas en SharePoint y enlazarlas con indicadores. Cargar masiva de datos. Editar cualquier campo de cualquier instrumento, objetivo o indicador. Calcular avance ponderado del instrumento. Ver respaldos técnicos de versiones anteriores de MV. Acceso total a logs y auditoría. | Ninguna. Acceso irrestricto. |

| Referente Técnico UPCG | Hasta 4 profesionales de la UPCG | Recibir notificación de carga de MV (correo + notificación interna). Revisar MV de la cartera asignada. Aprobar o rechazar con observación obligatoria. Definir avance efectivo del indicador tras aprobación. Definir nivel de riesgo (ajuste manual sobre cálculo automático). Ingresar medidas de mitigación (obligatorio si riesgo medio o alto). Solicitar modificación de fechas de entrega. Cargar archivos directamente al indicador. Ver historial de observaciones. Descargar reportes de avance. Acceso a dashboard de su cartera. | Solo opera sobre indicadores asignados por Admin UPCG. |

| Responsable de Indicador / Hito / Plan | Profesionales de subdirecciones y EE | Cargar MV (PDF, con nomenclatura y fecha de elaboración manual). Incorporar comentario opcional al archivo. Solicitar revisión al Referente Técnico (notificación agrupada). Ver estado e historial de sus indicadores. Solicitar modificación de plan (con documento justificativo adjunto). Visualizador de reportabilidad de sus indicadores. | Solo opera sobre sus indicadores asignados. No puede modificar avance efectivo. |

| Validador Pedagógico (UATP) | Viviana Huerta (contraparte pedagógica UATP) | Revisar, rechazar con observación y validar MV de indicadores ADP de EE. Ingresar retroalimentación pedagógica, plan de mejora y comentarios pedagógicos. Indicar avance desde perspectiva pedagógica. | Solo opera sobre indicadores ADP de establecimientos. |

| Director Ejecutivo y Subdirecciones | Directores y subdirectores SLEP | Lectura completa. Dashboard con semáforos y avances. Descargar base de datos. Agregar comentarios (sin editar datos). | Sin capacidad de carga, revisión ni aprobación de MV. |

| Auditor Interno | Unidad de auditoría interna | Lectura completa de indicadores, MV, reportes, logs y expedientes. Comentarios de auditoría. Acceso al historial completo de versiones. | Sin capacidad de modificar datos ni aprobar MV. |

2.3 Subrogancias temporales

El sistema debe permitir configurar una subrogancia temporal con los siguientes atributos:

Usuario titular que delega.

Usuario subrogante que recibe acceso temporal.

Fecha de inicio y fecha de término de la subrogancia.

Alcance: todos los indicadores del titular o un subconjunto definido.

Durante la subrogancia, el subrogante recibe las mismas notificaciones que el titular para la cartera delegada. Al vencer el plazo, los permisos se revocan automáticamente y el sistema registra el evento en el log de auditoría.

3. MÓDULOS FUNCIONALES

M1 — Definiciones estratégicas

Permite registrar la arquitectura estratégica del SLEP Chiloé que estructura todos los instrumentos de gestión.

Líneas estratégicas y objetivos (OE, OES, OEM).

Mapa estratégico tipo BSC (Balanced Scorecard): perspectivas, iniciativas estratégicas, productos y procesos.

Unidades responsables (subdirecciones, equipos, establecimientos).

Relación entre objetivos estratégicos e instrumentos de gestión.

Ponderación de objetivos: la sumatoria de ponderaciones dentro de un mismo instrumento no puede superar el 100%. El sistema debe validar esta restricción al guardar.

M2 — Catálogo de instrumentos de gestión

Cada instrumento de gestión se registra como una entidad completa con:

Nombre, tipo (CGE, PMG, CDC, PEL, PAL, ADP EE, ADP Subdirección, BGI).

Año(s) de vigencia. Importante: los instrumentos pueden no coincidir con el año calendario (ej.: febrero–febrero, octubre–octubre). El sistema debe soportar esta variabilidad.

Estado (activo, cerrado, en revisión).

Responsable general del instrumento.

Expediente en SharePoint: carpeta enlazada automáticamente al instrumento.

Documentación adjunta del instrumento (resolución de aprobación, marco normativo, etc.).

El Administrador puede agregar atributos masivos o individuales a instrumentos e indicadores (ej.: ponderación semanal, nueva categoría).

M3 — Fichas de indicadores y notas técnicas

Cada indicador existe como una ficha completa. Los campos mínimos obligatorios son:

| Campo | Descripción / Regla |

| --- | --- |

| Instrumento de gestión | Vínculo al instrumento padre. |

| Año de medición | Año o período del instrumento (no necesariamente año calendario). |

| Número/código del indicador | Identificador único dentro del instrumento (ej.: 2.1.3). Inmutable una vez creado. |

| Nombre oficial del indicador | Texto. Debe coincidir exactamente con el documento oficial del instrumento. |

| Objetivo asociado | Vínculo al OE del instrumento (cuando aplica). |

| Descripción del indicador | Definición conceptual completa. |

| Tipo de indicador | Porcentaje, número, índice, binario, monto, 'solo sistema', 'solo medición'. |

| Fórmula de cálculo | Expresión con numerador y denominador (o condición lógica para binarios). Puede ser texto enriquecido. |

| Frecuencia de medición | Mensual, bimestral, trimestral, semestral, anual, por hito, 'solo medición'. |

| Meta anual y metas intermedias | Valor esperado por período. Editable por Admin. La sumatoria de ponderaciones de indicadores dentro de un mismo objetivo no puede superar el 100%. |

| Ponderación del indicador | Peso dentro del objetivo o instrumento (%). |

| Medios de Verificación esperados | Descripción de qué evidencia se debe subir y en qué formato. |

| Supuestos | Condiciones externas que se asumen como dadas para el cumplimiento. |

| Nota técnica del indicador | Documento o sección dentro de la ficha que define qué evidencia es válida, cómo se interpreta el avance y qué restricciones aplican (ej.: si avance < 70% el resultado efectivo es 0%). |

| Responsable(s) del indicador | Usuario(s) asignado(s) como responsables de carga de MV. |

| Co-responsable(s) | Usuarios adicionales con acceso a cargar MV del mismo indicador. |

| Referente Técnico UPCG asignado | Validador interno asignado por Admin. |

| Validador pedagógico (UATP) | Solo aplica para ADP de establecimientos educacionales. |

| Plan asociado | Indicador que tiene plan muestra símbolo diferenciador (estrella o color). La pestaña del plan es accesible desde la ficha del indicador. |

| Riesgo actual | Calculado automáticamente + ajuste manual por Referente Técnico. |

| Observaciones internas | Notas de seguimiento interno. No son MV. |

M4 — Calendario institucional y alertas

4.1 Fechas y plazos

Cada indicador puede tener múltiples fechas de cumplimiento (un indicador mensual puede tener 12 o más fechas al año; un plan puede tener 20 o 30 hitos). Las fechas se cargan de dos formas:

Carga inicial masiva: desde archivo estructurado al inicio del período.

Carga individual manual: el Referente Técnico puede agregar, modificar o eliminar fechas durante el año. Cualquier modificación queda registrada en el log de auditoría.

Las fechas deben distinguir entre:

Fecha de cumplimiento declarada (ingresada manualmente por el responsable, corresponde a la fecha que figura en el documento).

Fecha de carga al sistema (timestamp automático del sistema).

Fecha de aprobación por UPCG (timestamp automático al momento de la aprobación).

4.2 Configuración de alertas

Las alertas son configurables por indicador y por plan. Para cada fecha de cumplimiento, el Referente Técnico puede definir:

Recordatorios previos: por ejemplo, 3 alertas (3 meses antes, 2 meses antes, 1 mes antes) para un informe anual grande; o alerta diaria para un cierre mensual.

Notificación automática el primer día hábil de cada mes: lista de MV con vencimiento en ese mes, enviada a cada responsable.

Notificación cada lunes: si el MV no ha sido cargado o si hay una observación pendiente de subsanar; incluye notificación al Referente Técnico si es él quien tiene acción pendiente de revisión.

Canales de notificación: correo electrónico institucional (Microsoft 365) + notificación interna en el sistema (campanita) + Teams (opcional, configurable).

4.3 Plazos de respuesta

| Actor | Plazo |

| --- | --- |

| Referente Técnico UPCG | 2 días hábiles para revisar y dar retroalimentación desde la notificación de carga. Vencido este plazo, el sistema marca el evento como 'atraso de revisión'. |

| Responsable del indicador | 3 días hábiles para subsanar la observación desde la notificación de rechazo. Vencido este plazo, el sistema marca el evento como 'atraso de subsanación'. |

| Referente Técnico para plan de mitigación | 2 días hábiles desde que se activa la condición de riesgo medio o alto. |

M5 — Gestión de Medios de Verificación (MV)

5.1 Formatos aceptados

El MV en V1 es preferentemente PDF. El sistema también acepta ZIP y Excel. Cualquier otra evidencia (capturas de pantalla, correos, etc.) debe transformarse a PDF antes de ser cargada. El sistema debe validar el formato al momento de la carga y rechazar automáticamente archivos en formatos no permitidos.

5.2 Nomenclatura de archivos

El nombre del archivo debe seguir la regla:

| Regla de nomenclatura |

| --- |

| Formato: [N° Objetivo]. [N° Indicador] [Instrumento] [Nombre CortoMV] |

| Ejemplo: 3.1 CGE Memo 20 |

|  |

| Restricción de longitud: máximo 15 caracteres para el nombre corto del MV. |

| El sistema valida esta regla al momento de la carga y alerta si no se cumple. |

| La regla es parametrizable por el Admin si el equipo TI define variaciones. |

5.3 Campos requeridos al cargar un MV

Archivo (PDF, ZIP o Excel según validación).

Fecha de elaboración del documento: ingresada manualmente por el responsable (calendario desplegable). Esta es la fecha que figura en el documento, no la fecha de carga.

Comentario opcional: texto libre asociado al archivo.

Indicador y período al que corresponde (preseleccionado por contexto).

5.4 Flujo estándar de MV (F1)

El flujo es lineal, sin borradores, con iteraciones ilimitadas hasta aprobación:

| Flujo F1: Gestión de MV |

| --- |

| 1. RESPONSABLE: Carga el MV listo (no hay borrador en el sistema). Registra fecha de elaboración del documento. |

| 2. SISTEMA: Guarda en SharePoint, registra URL, cambia estado a 'En revisión'. Notifica al Referente Técnico asignado. |

| El responsable puede agrupar varios archivos en una sola solicitud de revisión (una notificación al revisor). |

| 3. REFERENTE TÉCNICO: Tiene 2 días hábiles para revisar. |

| - Si aprueba: cambia estado a 'Aprobado' y registra avance efectivo. |

| - Si rechaza: obligatoriamente redacta observación. Estado cambia a 'Rechazado con observación'. |

| El sistema notifica al responsable y al Referente Técnico de seguimiento. |

| 4. RESPONSABLE: Subsana (reemplaza el archivo) y vuelve a enviar a revisión. Tiene 3 días hábiles. |

| 5. ITERACIÓN: El ciclo puede repetirse ilimitadamente hasta que el MV quede aprobado. |

| 6. APROBACIÓN FINAL (solo para instrumentos distintos a ADP de EE): |

| El Referente Técnico aprueba → el MV pasa a la Coordinadora UPCG para aprobación final. |

| La Coordinadora puede rechazar con observación (notifica a Referente Técnico y Responsable). |

| 7. ARCHIVO: El sistema muestra solo el último MV aprobado como 'vigente'. |

| Las versiones anteriores son respaldo técnico visible solo para Admin y Coordinadora UPCG. |

5.5 Estados del MV

| Estado | Descripción |

| --- | --- |

| Pendiente | No se ha cargado MV para el período. Fecha de cumplimiento no ha vencido. |

| En revisión | MV cargado. Esperando revisión del Referente Técnico. |

| Rechazado con observación | Referente Técnico ha rechazado con comentario. Responsable debe subsanar. |

| Aprobado (Referente) | Referente Técnico ha aprobado. En espera de aprobación final de Coordinadora (excepto ADP EE). |

| Aprobado | MV validado y aprobado en su totalidad. Versión vigente. |

| Rechazado | Rechazo definitivo (solo en casos excepcionales definidos por Admin). |

| Vencido | Fecha de cumplimiento superada sin MV aprobado. Activa condiciones de riesgo. |

5.6 Checklist de revisión (manual, por revisor)

El Referente Técnico debe verificar manualmente al revisar cada MV:

Legibilidad del documento (no borroso, completamente visible).

Fecha dentro del documento (visible y correspondiente al período).

Firmas mínimas: Elaboró / Validó / Aprobó (3 firmas en el orden que corresponda según el instrumento).

El sistema presenta este checklist como formulario obligatorio antes de poder aprobar o rechazar el MV. No puede enviarse una decisión sin haber marcado los ítems del checklist.

M6 — Avance efectivo y ponderado

6.1 Distinción de avances

El sistema registra y distingue dos tipos de avance:

Avance reportado: declarado por el Responsable del indicador al cargar el MV.

Avance efectivo: definido exclusivamente por el Referente Técnico UPCG al aprobar el MV. Es el valor que 'cuenta' para el control institucional. Si difiere del avance reportado, el Referente Técnico debe ingresar justificación.

6.2 Cálculo automático

El sistema calcula automáticamente con la fórmula registrada en la ficha:

Avance porcentual del período: numerador / denominador, según fórmula.

Avance acumulado del instrumento: acumulación de períodos según frecuencia.

Avance ponderado: avance efectivo por la ponderación del indicador dentro del instrumento.

Restricciones de nota técnica aplicadas automáticamente: si el avance efectivo es menor al umbral definido en la nota técnica (ej.: < 70%), el avance ponderado se registra como 0% en los casos que el instrumento lo indique.

Cada instrumento tiene su propio panel de control con barra de avance ponderado acumulado, actualizado en tiempo real.

6.3 Semáforo operativo

El semáforo no mide solo el cierre anual, sino la oportunidad de cumplimiento en cada período:

| Semáforo | Nivel | Condición de activación | Acción requerida |

| --- | --- | --- | --- |

| VERDE | Bajo | MV aprobado dentro de plazo. | Sin acción requerida. |

| AMARILLO | Medio | MV cargado (en revisión/observado) a 3 días hábiles del límite, o aprobado fuera de plazo. | Seguimiento mensual obligatorio; mitigación requerida. |

| ROJO | Alto | Periodo vencido sin MV aprobado, o 2 periodos consecutivos sin MV, o 3 rechazos consecutivos. | Plan de mitigación inmediato; alerta a coordinadora UPCG. |

M7 — Planes, acciones e hitos

Todos los instrumentos de gestión contienen planes. Los planes son un módulo propio dentro del sistema, con la misma rigurosidad de los indicadores:

| Campo del plan / acción / hito | Descripción |

| --- | --- |

| Instrumento e indicador asociado | El plan puede vincularse a un indicador específico o ser transversal al instrumento. |

| Nombre del plan | Texto oficial. |

| Acciones / Hitos | Unidades operativas del plan. Cada acción tiene su propio responsable, descripción y fechas. |

| Descripción de la acción / hito | Texto detallado de qué se debe hacer. |

| Responsable de la acción | Puede ser diferente al responsable del indicador principal. |

| Fecha(s) de compromiso | Pueden ser múltiples por acción. |

| MV esperados por acción | Qué evidencia debe cargarse para acreditar el cumplimiento de cada acción. |

| Nota técnica de la acción | Si aplica. |

| Estado de la acción | Pendiente / En curso / Cumplida / Vencida. |

| Acciones de mitigación | Cuando corresponda por riesgo del plan. |

Las acciones e hitos del plan siguen exactamente el mismo flujo de MV descrito en M5 (F1): se cargan, se revisan, se observan, se subsanan y se aprueban.

Los indicadores con plan asociado deben mostrarse visualmente diferenciados en el sistema (ej.: ícono de estrella o color de etiqueta distintivo).

M8 — Gestión de riesgos y mitigaciones

8.1 Reglas automáticas de activación de riesgo

| Nivel de riesgo | Condición de activación automática | Acción inmediata del sistema |

| --- | --- | --- |

| ALTO | Período vencido sin MV aprobado. | Alerta inmediata al Referente Técnico. Semáforo rojo. |

| ALTO | 2 períodos consecutivos vencidos sin MV aprobado. | Alerta + notificación a Coordinadora UPCG. |

| ALTO | 3 observaciones (rechazos) consecutivos en el mismo período. | Alerta + registro en log de auditoría. |

| MEDIO | MV en revisión u observado a 3 días hábiles de la fecha límite de revisión. | Alerta al Referente Técnico. Semáforo amarillo. |

| MEDIO | 1 período vencido con MV en observación (sin aprobar). | Alerta + recordatorio al responsable. |

| BAJO | Sin condiciones anteriores activas. | Sin alerta. Semáforo verde. |

8.2 Ajuste manual y notificaciones trimestrales

El Referente Técnico puede ajustar manualmente el nivel de riesgo (incluso si la regla automática no lo ha activado). El ajuste queda registrado con fecha, usuario y justificación.

El sistema notifica automáticamente al Referente Técnico para revisar y actualizar el riesgo en las siguientes fechas fijas anuales:

1 de marzo, 1 de junio, 1 de septiembre, 1 de diciembre.

Para riesgos altos y medios: el sistema además notifica el primer día hábil de cada mes para que el Referente Técnico realice seguimiento y análisis (plazo de 5 días hábiles si no hay atraso previo).

8.3 Medidas de mitigación

Si el riesgo es Medio o Alto, el ingreso de medidas de mitigación es obligatorio. La sección de mitigaciones contiene:

Descripción de la medida comprometida.

Responsable de la medida.

Período de vigencia de la medida (al menos el trimestre siguiente).

Estado: pendiente / en curso / cumplida.

Texto de seguimiento mensual ingresado manualmente por el Referente Técnico.

El sistema permite modificar el riesgo de Medio o Alto a Bajo solo si se cumplen ambas condiciones: (a) las medidas de mitigación están implementadas y (b) no ha habido reincidencia en falta de entrega de MV por al menos 3 meses consecutivos.

4. REPORTERÍA Y EXPORTACIÓN

M9 — Informes Word (DOCX)

El sistema genera informes Word con la siguiente estructura estándar (basada en el formato oficial de UPCG). Los campos automáticos se extraen de la base de datos del sistema; los campos manuales se ingresan por el usuario al generar el informe:

Estructura del informe Word por indicador

| Sección | Campos / Contenido |

| --- | --- |

| Encabezado del informe | Nombre del indicador. Nombre del instrumento de gestión. Año. Nombres y cargos de quienes Elaboran, Validan y Aprueban. Fecha de elaboración (campo manual). |

| Antecedentes del indicador | Descripción del indicador (automático desde ficha). Fórmula de cálculo (automático). Medios de verificación esperados (automático). Notas técnicas (automático). |

| Detalle de cumplimiento | Por cada hito del período: Número de hito. Descripción del hito. Fecha programada. Link corto al MV en SharePoint (automático, versión URL corta). |

| Evaluación del cumplimiento | Meta del indicador (automático). Fecha de cumplimiento declarada (automático). Ponderación (automático). Avance programado % con Numerador/Denominador (automático). Avance efectivo % con Numerador/Denominador (automático desde UPCG). |

| Análisis de cumplimiento | Texto libre ingresado por el usuario al generar el informe. El sistema provee el espacio estructurado; el contenido es redacción del profesional. |

El sistema permite diseñar y guardar plantillas de informe personalizadas (por instrumento o por tipo de reporte). Los links a MV deben insertarse en versión URL corta (no la ruta completa de SharePoint).

Una vez generado el informe en DOCX, el usuario lo descarga, ajusta el formato final y gestiona firmas externamente. Luego carga el PDF firmado al sistema, que lo almacena en SharePoint y lo vincula como versión oficial del reporte del período.

M10 — Reportes Excel

El sistema debe poder construir reportes Excel configurables con los siguientes criterios:

El usuario define qué columnas/datos incluir en el reporte (llamada de tablas).

Diferenciación visual entre campos automáticos (extraídos del sistema) y campos de ingreso manual (codificación por color en el Excel generado).

Los reportes se almacenan en el sistema y pueden reutilizarse en períodos siguientes como plantilla base, editando la estructura si es necesario.

Exportación a Excel y desde allí a Word si se requiere.

Posibilidad de agregar columnas adicionales (antecedentes complementarios) al generar un reporte específico.

Periodicidad disponible: mensual, bimestral, trimestral, semestral, anual.

M11 — Expedientes, búsqueda y trazabilidad

Por cada instrumento y por cada indicador el sistema crea automáticamente una carpeta en SharePoint. Cada expediente contiene todos los MV aprobados, reportes generados y documentos adjuntos del indicador.

El sistema debe permitir filtrar y buscar cualquier elemento por:

Instrumento de gestión.

Subdirección o unidad responsable.

Responsable del indicador.

Período o año.

Estado del MV o del indicador.

Nivel de riesgo.

M12 — Auditoría y metacontrol (logs)

El sistema debe registrar automáticamente todas las acciones con marca de tiempo, usuario y detalle:

Cargas de MV (quién, cuándo, a qué indicador, qué archivo).

Revisiones, aprobaciones y rechazos (quién, cuándo, con qué observación).

Modificaciones de fechas, metas, ponderaciones o cualquier campo de la ficha.

Cambios de estado de riesgo (automático o manual).

Subrogancias activadas y desactivadas.

Accesos y descargas de reportes.

El log de auditoría es solo de lectura para todos los usuarios excepto el Admin, que puede visualizar el log completo pero no modificarlo. El sistema debe poder demostrar que UPCG alertó, observó y gestionó, y que los responsables respondieron (o no).

Métricas de metacontrol disponibles en dashboard:

% de indicadores al día / con atraso / aprobados por período.

Tiempo promedio de primera revisión (SLA de Referente Técnico).

Tiempo promedio de subsanación (SLA de responsable).

Indicadores con mayor número de iteraciones (rechazos repetidos).

Top de riesgos activos por instrumento y por unidad.

M13 — Analítica Power BI

El sistema genera un modelo de datos estructurado y exportable que Power BI pueda consumir directamente, eliminando la dependencia de planillas manuales. El modelo debe incluir:

Indicadores con todos sus atributos (instrumento, objetivo, meta, ponderación, frecuencia, responsable, estado).

Avance efectivo por período y acumulado.

Estados de MV y tiempos de ciclo (carga, revisión, aprobación).

Niveles de riesgo históricos por indicador.

Medidas de mitigación y sus estados.

La arquitectura de datos debe diseñarse con normalización suficiente para que Power BI construya dashboards sin transformaciones adicionales. El equipo de UPCG ya tiene experiencia en Power BI y construirá los dashboards sobre el modelo exportado.

5. INTEGRACIONES Y REQUERIMIENTOS TÉCNICOS

5.1 Microsoft 365 y SharePoint

Autenticación: Microsoft 365 SSO (OAuth 2.0 / Azure AD). Los usuarios se autentican con sus cuentas institucionales SLEP.

Repositorio documental: SharePoint es el repositorio oficial de documentos. El sistema guarda archivos en SharePoint y almacena la URL como metadato. El contenido del archivo vive en SharePoint; el sistema administra los metadatos, estados y flujos.

URLs cortas: el sistema debe generar y almacenar URLs cortas de SharePoint (no rutas completas) para ser insertadas en los informes Word. Estas URLs deben ser copiables y funcionales para cualquier usuario con permisos.

Creación automática de carpetas: al crear un nuevo instrumento o indicador, el sistema crea automáticamente la carpeta correspondiente en SharePoint y registra el vínculo.

Notificaciones por Teams: opcional y configurable. El sistema puede enviar notificaciones al canal de Teams designado por UPCG, además del correo electrónico.

5.2 Correo electrónico institucional

Todas las notificaciones automáticas se envían por correo electrónico institucional (Microsoft 365). El sistema debe gestionar:

Notificaciones de carga de MV al Referente Técnico.

Notificaciones de rechazo con observación al Responsable (y cc al Referente Técnico).

Notificaciones de vencimiento de plazos.

Notificaciones de inicio de mes (resumen de MV con vencimiento próximo).

Notificaciones de cada lunes (MV pendientes sin subsanar).

Notificaciones trimestrales de actualización de riesgo.

Notificaciones mensuales de seguimiento de riesgos medios y altos.

5.3 Requerimientos técnicos generales

| Aspecto técnico | Requerimiento |

| --- | --- |

| Autenticación | Microsoft 365 SSO con Azure AD. Sin cuentas locales. |

| Interfaz | Responsive: funcional en escritorio, tablet y celular. La revisión de MV y la carga de evidencias debe ser posible desde dispositivos móviles. |

| Almacenamiento de archivos | SharePoint (OneDrive for Business). El sistema no almacena los archivos PDF; solo los metadatos y URL. |

| Base de datos | Relacional, normalizada, con soporte para exportación a Power BI (modelo estrella recomendado). |

| Rendimiento | El sistema debe soportar alto volumen: más de 400 indicadores activos, con múltiples MV por indicador y período. Tiempo de respuesta aceptable en cargas de hasta 50 usuarios concurrentes. |

| Trazabilidad / logs | Log de auditoría completo, inmutable, con retención mínima de 5 años. |

| Generación de DOCX | El sistema genera archivos Word descargables directamente, sin dependencia de software externo en el servidor. |

| Generación de XLSX | El sistema genera archivos Excel descargables con campos diferenciados por color (automático vs. manual). |

| Seguridad | Cifrado en tránsito (HTTPS). Acceso por roles. Sin exposición de datos entre usuarios de diferentes carteras. |

| Idioma | Español, adaptado a terminología institucional de SLEP Chiloé. |

| Soporte para navegadores | Chrome, Edge y Firefox en sus versiones estables más recientes. |

6. FLUJOS OPERATIVOS DETALLADOS

F1 — Ciclo de vida del MV por período

Ver descripción completa en M5.4. Resumen visual del flujo:

| F1: Responsable carga MV → Sistema guarda en SharePoint + notifica → Referente Técnico revisa (2 días hábiles) → Aprueba o Rechaza con observación → Si rechaza: Responsable subsana (3 días hábiles) → Iteraciones ilimitadas → Aprobación final Coordinadora (excepto ADP EE) → Archivo vigente en SharePoint. |

| --- |

F2 — Registro de avance efectivo

El Responsable ingresa el valor del período (manual) y adjunta MV.

El Referente Técnico aprueba el MV y define el avance efectivo (puede diferir del reportado; si difiere, justificación obligatoria).

El sistema calcula: avance acumulado, avance ponderado, semáforo operativo.

Se calculan métricas SLA: tiempo de primera revisión, primera subsanación y cierre del período.

F3 — Gestión de planes, acciones e hitos

Admin/Referente UPCG crea el plan con acciones, responsables, fechas y MV esperados.

Responsable de la acción carga el MV de esa acción.

La acción sigue el flujo F1 exacto.

Estado de la acción: Pendiente / En curso / Cumplida / Vencida, actualizado automáticamente según plazos y estado de aprobación del MV.

F4 — Generación de informe Word y cierre con PDF firmado

El usuario (Referente Técnico o Coordinadora UPCG) genera el informe Word desde el sistema, seleccionando indicadores, períodos y links de MV a incluir.

Descarga el DOCX, ajusta el formato y gestiona firmas de Elaboración, Validación y Aprobación externamente.

Carga el PDF firmado al sistema. El sistema lo almacena en SharePoint y lo vincula como 'versión oficial del reporte' del período.

F5 — Activación y seguimiento de riesgo

El sistema evalúa automáticamente las condiciones de riesgo en cada acción relevante (carga, vencimiento, rechazo).

Si se activa condición de riesgo Medio o Alto: alerta inmediata al Referente Técnico.

Referente Técnico tiene 2 días hábiles para ingresar medidas de mitigación (obligatorio).

El sistema notifica trimestralmente (1 de marzo, 1 de junio, 1 de septiembre, 1 de diciembre) para revisión de riesgo de todos los indicadores.

El Referente Técnico actualiza el riesgo manualmente y registra el análisis de seguimiento.

7. ARQUITECTURA DE MÓDULOS Y FASES DE DESARROLLO

7.1 Resumen de módulos MVP

| ID | Módulo | Descripción resumida |

| --- | --- | --- |

| M1 | Definiciones estratégicas | Líneas, objetivos, mapa BSC, unidades, relaciones. |

| M2 | Catálogo de instrumentos | Instrumentos por año, estados, expedientes, reglas. |

| M3 | Fichas de indicadores y notas técnicas | Ficha completa: definición, fórmula, meta, ponderación, supuestos, responsables, nota técnica. |

| M4 | Calendario y alertas | Fechas múltiples, recordatorios configurables, SLA, notificaciones. |

| M5 | Gestión de MV | Carga, SharePoint, checklist, flujo de revisión, estados, trazabilidad. |

| M6 | Avances y avance efectivo | Avance reportado vs. efectivo, ponderado, semáforo operativo. |

| M7 | Planes / acciones / hitos | Planes para todos los instrumentos, con responsables, fechas y MV. |

| M8 | Riesgos y mitigaciones | Reglas automáticas, ajuste manual, seguimiento trimestral y mensual. |

| M9 | Reportería Word (DOCX) | Informes mensuales/trimestrales/anuales por indicador con links a MV. |

| M10 | Reportes Excel | Tablas configurables, diferenciación automático/manual, almacenamiento de plantillas. |

| M11 | Expedientes y búsqueda | Carpetas por instrumento/indicador, filtros, buscador. |

| M12 | Auditoría y metacontrol | Logs completos, métricas SLA, indicadores críticos, dashboards. |

| M13 | Modelo Power BI | Modelo de datos estructurado y exportable para consumo de Power BI. |

| M14 | Migración histórica | 2025 completo + 2024 PMG. Sistema preparado para migración masiva. |

7.2 Lo que queda fuera del MVP (fases posteriores)

Asistencia y matrícula: soporte territorial y alertas avanzadas de asistencia (contemplado como módulo parcial en fase posterior).

Validación inteligente automática de contenido de MV (requeriría IA aplicada en fase 2+).

Integración con sistemas externos del Mineduc (SIGE, RECH, etc.).

8. GLOSARIO TÉCNICO DEL SCG

| Término | Definición |

| --- | --- |

| Instrumento de gestión | Documento/compromiso institucional (plan, convenio, programa) que define objetivos, indicadores, metas y plazos a cumplir y reportar. |

| Objetivo estratégico (OE) | Resultado estratégico que el instrumento busca lograr. Puede tener uno o varios indicadores asociados. |

| Indicador | Unidad central de medición. Tiene código, nombre, fórmula, meta, frecuencia, ponderación y medios de verificación. |

| Nota técnica | Reglas que especifican cómo se interpreta el indicador, qué evidencia se acepta y cómo se determina el cumplimiento. |

| Medio de Verificación (MV) | Evidencia documental que respalda el avance (PDF firmado, acta, informe, resolución, reporte). |

| Avance reportado | Valor declarado por el Responsable del indicador para el período. |

| Avance efectivo | Valor validado por UPCG tras revisar evidencia y nota técnica. Es el avance que 'cuenta'. |

| Fecha de cumplimiento | Fecha que figura dentro del documento MV. Se ingresa manualmente por el responsable. |

| Timestamp de carga | Fecha/hora automática que el sistema registra al momento de la carga del archivo. |

| Período de medición | Ventana temporal específica que se reporta (ej.: Enero 2026, Trimestre 2). |

| Ponderación | Peso del indicador dentro del instrumento (%). La sumatoria por objetivo no puede superar el 100%. |

| Observación | Comentario formal del revisor indicando brechas. Dispara subsanación. |

| Subsanación | Corrección por parte del responsable: reemplaza/actualiza el MV y responde observaciones. |

| Semáforo | Visual de estado (verde/amarillo/rojo) por oportunidad de cumplimiento. |

| Trazabilidad / log | Registro automático e inmutable de quién hizo qué, cuándo y con qué resultado. |

| SLA (Service Level Agreement) | Plazos de respuesta comprometidos por rol: 2 días hábiles para Referente Técnico, 3 días para Responsable. |

| Subrogancia temporal | Delegación de acceso a un usuario alternante por rango de fechas definido, sin cambiar el responsable titular. |

| Cartera | Conjunto de indicadores asignados a un Referente Técnico UPCG específico. |

| UPCG | Unidad de Planificación y Control de Gestión, unidad administradora del SCG. |

| CGE | Convenio de Gestión Educativa. Instrumento central de rendición ante Mineduc. |

| PMG | Programa de Mejoramiento de la Gestión. |

| CDC | Convenio de Desempeño Colectivo. |

| PEL / PAL | Plan Estratégico Local / Plan Anual Local. |

| ADP EE | Convenio de Desempeño de Director de Establecimiento Educacional seleccionado por Alta Dirección Pública. |

| BGI | Balance de Gestión Integral. |

ANEXOS

ANEXO IDENTIFICACIÓN DEL OFERENTE

“Desarrollo e Implementación de los Sistemas de Gestión Educativa y Control de Gestión para el Servicio Local de Educación Pública de Chiloé”

Nombre  		: ………………………………………………………………………………....

Rut 			: ………………………………………………………………………………....

Domicilio 		: ………………………………………………………………………………....

Nº Teléfono  		: ………………………………………………………………………………....

E-Mail			: ………………………………………………………………………………....

REPRESENTANTE LEGAL DEL OFERENTE (en caso de ser persona jurídica)

Nombre  		: ………………………………………………………………………………....

Rut 			: ………………………………………………………………………………....

Domicilio 		: ………………………………………………………………………………....

Nº Teléfono    	 	: ………………………………………………………………………………....

E-Mail			: ………………………………………………………………………………....

En caso de tratarse de una Unión Temporal de Proveedores, deberá presentarse los antecedentes de cada participante e indicar los datos del representante legal de la UTP.

| Datos bancarios para pago de servicios* | Datos bancarios para pago de servicios* |

| --- | --- |

| Titular cuenta bancaria |  |

| RUT |  |

| Banco |  |

| Tipo de cuenta |  |

| N° de cuenta |  |

| Correo electrónico |  |

*Para utilizar en el caso de ser el oferente seleccionado.

_____________________________________________

FIRMA OFERENTE

CASTRO, a _______ de _____________________ del 20__.

(ESTE DOCUMENTO SE DEBE PRESENTAR CON NOMBRE Y FIRMA DEL OFERENTE (PERSONA NATURAL, DEL REPRESENTANTE LEGAL PARA LAS PERSONAS JURÍDICAS, O DE CADA PARTICIPANTE EN CASO DE SER UNA UTP) Y NO ES REQUISITO QUE SEA LEGALIZADO ANTE NOTARIO).

ANEXO N° 5

“DECLARACIÓN DE ACEPTACIÓN Y MATRIZ DE REQUERIMIENTOS FUNCIONALES Y TÉCNICOS MÍNIMOS”

NOMBRE: ___________________________________________________

RUT: _________________________

El oferente declara conocer íntegramente las Bases Técnicas, sus anexos y todos los antecedentes que forman parte del presente proceso de contratación.

Asimismo, declara que la solución ofertada considera el desarrollo, implementación, integración, pruebas, puesta en producción, documentación, capacitación, garantía y soporte de la totalidad de los requerimientos establecidos en las Bases Técnicas, sin exclusiones, reservas ni cobros adicionales.

La aceptación de los requerimientos contenidos en la presente matriz constituye una declaración de cumplimiento de los requisitos técnicos mínimos y un compromiso de ejecución durante la vigencia del contrato.

Matriz de Requerimientos:

| N° | Requerimiento mínimo | Sí | No |

| --- | --- | --- | --- |

| 1 | Acepta el desarrollo completo del Sistema de Administración de Cargas Horarias conforme al Anexo N°1. |  |  |

| 2 | Acepta el desarrollo completo del Sistema de Control de Dotación conforme al Anexo N°2. |  |  |

| 3 | Acepta el desarrollo completo del Módulo PIE y Asistentes de la Educación conforme al Anexo N°3. |  |  |

| 4 | Acepta el desarrollo completo del Sistema de Control de Gestión conforme al Anexo N°4. |  |  |

| 5 | Acepta desarrollar todas las funcionalidades descritas en los Anexos sin exclusiones. |  |  |

| 6 | Acepta desarrollar todas las reglas de negocio descritas en las Bases Técnicas. |  |  |

| 7 | Acepta implementar todas las integraciones requeridas. |  |  |

| 8 | Acepta cumplir la arquitectura tecnológica definida por el SLEP Chiloé. |  |  |

| 9 | Acepta desarrollar la solución sobre la plataforma Minga Educativa y de Gestión. |  |  |

| 10 | Acepta cumplir todos los requisitos de seguridad establecidos en las Bases. |  |  |

| 11 | Acepta realizar la migración de información requerida. |  |  |

| 12 | Acepta ejecutar las pruebas unitarias, integración, seguridad y aceptación. |  |  |

| 13 | Acepta entregar código fuente, documentación técnica, manuales y capacitación. |  |  |

| 14 | Acepta cumplir el plazo máximo de ejecución establecido en las Bases. |  |  |

| 15 | Acepta otorgar la garantía mínima exigida. |  |  |

| 16 | Acepta cumplir los niveles de servicio (SLA) establecidos. |  |  |

| 17 | Declara conocer, aceptar y comprometer el desarrollo íntegro de todos los requerimientos funcionales, reglas de negocio, validaciones, catálogos, integraciones, reportes y demás especificaciones contenidas en los Anexos N° 1 al 4, sin exclusiones, reservas, condicionamientos ni cobros adicionales. |  |  |

El oferente declara que la respuesta "Sí" implica el compromiso de ejecutar íntegramente el requerimiento correspondiente dentro del precio ofertado.

La respuesta "No", la omisión de respuesta o cualquier aceptación condicionada implicará el incumplimiento de un requisito técnico mínimo.

_____________________________________________

FIRMA OFERENTE

CASTRO, a _______ de _____________________ del 20__.

(ESTE DOCUMENTO SE DEBE PRESENTAR CON NOMBRE Y FIRMA DEL OFERENTE (PERSONA NATURAL, DEL REPRESENTANTE LEGAL PARA LAS PERSONAS JURÍDICAS, O DE CADA PARTICIPANTE EN CASO DE SER UNA UTP) Y NO ES REQUISITO QUE SEA LEGALIZADO ANTE NOTARIO).

ANEXO N° 6

“PROPUESTA TÉCNICA”

El oferente deberá presentar una propuesta técnica que describa la forma en que ejecutará el proyecto, abordando como mínimo los aspectos señalados en el presente anexo.

La propuesta tendrá por objeto verificar el cumplimiento de los requisitos técnicos mínimos establecidos en las Bases Técnicas y no será objeto de evaluación comparativa ni asignación de puntaje.

Arquitectura de la solución

Describir brevemente la arquitectura propuesta para la implementación de la solución, considerando como mínimo:

Arquitectura general.

Componentes principales.

Integración con la plataforma Minga Educativa y de Gestión.

Tecnologías a utilizar.

Modelo general de despliegue.

Adjuntar diagrama de arquitectura.

Integraciones

Describir la estrategia de integración con los sistemas y plataformas indicadas en las Bases Técnicas.

Como mínimo deberá considerar:

Clave Única.

FirmaGob.

Microsoft 365.

SharePoint.

Power BI.

Robot SIGE.

Robot FUDEI.

Seguridad

Describir las medidas que implementará para cumplir los requerimientos de seguridad establecidos en las Bases Técnicas, considerando al menos:

Control de acceso por perfiles.

Cifrado de información.

Auditoría.

Gestión de respaldos.

Continuidad operacional.

Migración y puesta en producción

Describir brevemente la metodología para:

Migración de datos.

Validación de información.

Pruebas.

Puesta en producción.

Plan de contingencia.

Metodología de desarrollo

Indicar la metodología de trabajo que utilizará para la ejecución del proyecto, considerando al menos:

Planificación.

Desarrollo.

Pruebas.

Gestión de incidencias.

Control de versiones.

Entrega de productos.

Observación: La propuesta técnica deberá tener una extensión máxima de 15 páginas, excluyendo portada, índice, anexos, currículums, certificados, diagramas y demás antecedentes de respaldo.

La propuesta deberá ser consistente con el plazo de ejecución, los entregables y la planificación presentados en el Anexo N° 8.

Declaración

El oferente declara que la propuesta técnica presentada es compatible con las Bases Técnicas y contempla la totalidad de los requerimientos funcionales y técnicos exigidos.

_____________________________________________

FIRMA OFERENTE

CASTRO, a _______ de _____________________ del 20__.

(ESTE DOCUMENTO SE DEBE PRESENTAR CON NOMBRE Y FIRMA DEL OFERENTE (PERSONA NATURAL, DEL REPRESENTANTE LEGAL PARA LAS PERSONAS JURÍDICAS, O DE CADA PARTICIPANTE EN CASO DE SER UNA UTP) Y NO ES REQUISITO QUE SEA LEGALIZADO ANTE NOTARIO).

ANEXO N° 7

“REQUISITOS TÉCNICOS MÍNIMOS – CAPACIDAD TÉCNICA DEL OFERENTE”

El presente Anexo forma parte integrante de los requisitos técnicos mínimos obligatorios establecidos en las Bases Técnicas y tiene por finalidad acreditar que el oferente dispone de la capacidad técnica mínima necesaria para ejecutar el proyecto.

En este Anexo, el oferente deberá identificar el equipo profesional comprometido para la ejecución del contrato y acreditar la experiencia mínima exigida, acompañando la documentación de respaldo correspondiente como parte de su Oferta Técnica.

La Comisión Evaluadora verificará el cumplimiento de los antecedentes requeridos bajo la modalidad "Cumple" o "No Cumple", sin asignación de puntajes ni comparación entre las ofertas.

El incumplimiento de cualquiera de los requisitos establecidos en el presente Anexo determinará que la oferta sea calificada como "No Cumple", de conformidad con lo establecido en el numeral 10 de las Bases Técnicas.

A.- Equipo Mínimo de Trabajo

Como parte de los requisitos técnicos mínimos, el oferente deberá identificar a los profesionales que participarán en la ejecución del proyecto, indicando los siguientes antecedentes:

| Cargo | Nombre del Profesional | Profesión / Título | N° Proyectos Acreditados |

| --- | --- | --- | --- |

| Jefe de Proyecto |  |  |  |

| Desarrollador de Software N° 1 |  |  |  |

| Desarrollador de Software N° 2 |  |  |  |

| Profesional QA / Testing |  |  |  |

Documentación de respaldo

Para cada profesional identificado, el oferente deberá adjuntar, como parte de su Oferta Técnica, los siguientes antecedentes:

Currículum Vitae actualizado.

Copia simple del certificado de título profesional o técnico, cuando corresponda.

Documentación que permita acreditar la experiencia mínima exigida. (Al menos un documento de respaldo por cada proyecto informado, que permita verificar la participación del profesional, el proyecto ejecutado y la función desempeñada).

La sustitución de cualquiera de los profesionales informados solo podrá efectuarse durante la ejecución del contrato previa autorización del Servicio Local de Educación Pública Chiloé y deberá realizarse por un profesional de igual o superior perfil técnico.

B.- Experiencia mínima del oferente

Como parte de los requisitos técnicos mínimos, el oferente deberá acreditar la ejecución satisfactoria de, a lo menos, dos (2) proyectos similares de desarrollo, implementación o mantención de software, ejecutados durante los últimos cuarenta y ocho (48) meses.

Se entenderán por proyectos similares aquellos relacionados con el desarrollo de software, plataformas web, sistemas de información, automatización de procesos o integración de sistemas para instituciones públicas o privadas.

Proyectos acreditados

| Proyecto | Cliente | Año | Descripción del servicio | Documento de respaldo |

| --- | --- | --- | --- | --- |

| 1 |  |  |  |  |

| 2 |  |  |  |  |

Documentación de respaldo

Para acreditar la experiencia indicada, el oferente deberá adjuntar, como parte de su Oferta Técnica, uno o más de los siguientes antecedentes para cada proyecto informado:

Certificado de recepción conforme.

Acta de recepción.

Contrato.

Orden de Compra con recepción conforme, cuando corresponda

Certificado emitido por el mandante.

Factura u otro documento que permita acreditar la efectiva prestación del servicio.

El representante legal del oferente declara que la información proporcionada en el presente Anexo es íntegra, veraz y verificable, y que toda la documentación de respaldo requerida se adjunta como parte integrante de la Oferta Técnica.

_____________________________________________

FIRMA OFERENTE

CASTRO, a _______ de _____________________ del 20__.

(ESTE DOCUMENTO SE DEBE PRESENTAR CON NOMBRE Y FIRMA DEL OFERENTE (PERSONA NATURAL, DEL REPRESENTANTE LEGAL PARA LAS PERSONAS JURÍDICAS, O DE CADA PARTICIPANTE EN CASO DE SER UNA UTP) Y NO ES REQUISITO QUE SEA LEGALIZADO ANTE NOTARIO).

ANEXO N° 8

“PLAN DE EJECUCIÓN DEL PROYECTO”

El oferente declara que ejecutará el proyecto conforme a las Bases Técnicas y presenta la planificación general para su desarrollo.

A. Plazo de ejecución

Plazo ofertado: ______ Meses.

B. Carta Gantt

Adjuntar Carta Gantt considerando, como mínimo, las siguientes etapas:

Análisis y levantamiento.

Diseño y arquitectura.

Desarrollo de los módulos.

Integraciones.

Migración de información.

Pruebas.

Capacitación.

Puesta en producción.

Entrega de documentación y código fuente.

C. Declaración de cumplimiento

El oferente declara que durante la ejecución del proyecto cumplirá íntegramente con las siguientes condiciones mínimas establecidas en las Bases Técnicas:

| Condición | Acepta (SI) |

| --- | --- |

| Garantía mínima de 12 meses |  |

| Soporte conforme a los SLA establecidos |  |

| Corrección de errores atribuibles al desarrollo sin costo adicional |  |

| Capacitación y transferencia tecnológica |  |

| Entrega de código fuente, repositorios, credenciales, manuales y documentación |  |

El oferente declara que la planificación presentada es consistente con el alcance del proyecto y que acepta íntegramente las condiciones de plazo, entregables, garantía y niveles de servicio establecidos en las Bases Técnicas.

_____________________________________________

FIRMA OFERENTE

CASTRO, a _______ de _____________________ del 20__.

(ESTE DOCUMENTO SE DEBE PRESENTAR CON NOMBRE Y FIRMA DEL OFERENTE (PERSONA NATURAL, DEL REPRESENTANTE LEGAL PARA LAS PERSONAS JURÍDICAS, O DE CADA PARTICIPANTE EN CASO DE SER UNA UTP) Y NO ES REQUISITO QUE SEA LEGALIZADO ANTE NOTARIO).

ANEXO N° 9

“OFERTA ECONOMICA”

El oferente presenta la siguiente oferta económica para la ejecución íntegra del servicio objeto de la presente contratación.

El oferente debe detallar el precio base a cobrar (precio basal), el porcentaje de descuento a aplicar (según porcentaje de descuento vigente en el tramo que corresponda al monto de la adquisición según su oferta comercial) y el precio final de la adquisición correspondiente al precio base menos el monto de descuento efectuado debido a su oferta comercial vigente en convenio marco.

| Precio Base (Iva Incluido) | % Descuento CM | Precio Final (IVA incluido) |

| --- | --- | --- |

|  |  |  |

El precio final será el considerado para la evaluación económica y para verificar el cumplimiento del presupuesto máximo disponible.

Declaración

El oferente declara que:

El precio ofertado corresponde al valor total por la ejecución íntegra del servicio requerido.

La oferta incluye todos los costos directos e indirectos necesarios para el cumplimiento del contrato, incluyendo análisis, diseño, desarrollo, integraciones, migración de datos, pruebas, documentación, capacitación, puesta en producción, garantía, soporte, licencias, traslados y cualquier otro gasto asociado.

El valor informado en el presente Anexo es el mismo registrado en la plataforma Mercado Público.

El oferente declara que el precio final de la oferta, obtenido mediante la aplicación del porcentaje de descuento vigente del Convenio Marco al precio base ofertado, no supera el presupuesto máximo disponible establecido en las Bases Técnicas

_____________________________________________

FIRMA OFERENTE

CASTRO, a _______ de _____________________ del 20__.

(ESTE DOCUMENTO SE DEBE PRESENTAR CON NOMBRE Y FIRMA DEL OFERENTE (PERSONA NATURAL, DEL REPRESENTANTE LEGAL PARA LAS PERSONAS JURÍDICAS, O DE CADA PARTICIPANTE EN CASO DE SER UNA UTP) Y NO ES REQUISITO QUE SEA LEGALIZADO ANTE NOTARIO).
