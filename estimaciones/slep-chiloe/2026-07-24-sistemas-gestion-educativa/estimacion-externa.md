# Estimacion — slep-chiloe

**Fecha:** 2026-07-24

## Resumen

El SLEP Chiloé licita el desarrollo integrado de 4 sistemas (Cargas Horarias, Control de Dotación, Módulo PIE/Asistentes, Control de Gestión SCG/UPCG) como extensión de su plataforma institucional 'Minga Educativa', con integraciones obligatorias a SIGE, FUDEI (vía RPA), Clave Única, FirmaGob, Microsoft 365, SharePoint y Power BI. El plazo es de 10 meses con garantía de 12 meses y exige transferencia de código fuente y propiedad intelectual al término del contrato. El presupuesto de CLP 60.000.000 IVA incluido resulta muy ajustado frente al alcance funcional y de integración descrito, especialmente considerando el equipo mínimo fijo exigido (1 PM + 2 desarrolladores + 1 QA) durante todo el proyecto.

## Compromiso de esfuerzo por modulo



| Modulo | Horas | Perfiles asignados |
|--------|-------|--------------------|
| Plataforma base y seguridad (SSO, RBAC, auditoría, integraciones transversales) | 384 | fullstack-sr, backend-sr, backend-ssr, devops |
| Sistema de Administración de Cargas Horarias | 528 | backend-ssr, backend-sr, fullstack-sr, frontend-sr, qa |
| Sistema de Control de Dotación | 440 | backend-sr, backend-ssr, fullstack-sr, frontend-sr, qa |
| Módulo PIE y Asistentes de la Educación | 304 | backend-sr, backend-ssr, frontend-sr, qa |
| Sistema de Control de Gestión (SCG / UPCG) | 592 | backend-ssr, backend-sr, frontend-sr, qa |
| Automatización RPA (Robot SIGE + Robot FUDEI unificado) | 328 | backend-sr, devops, frontend-ssr, backend-ssr, qa |
| Integraciones transversales (Minga, SharePoint, Power BI, M365) | 152 | fullstack-sr, backend-sr, backend-ssr |
| Migración de datos históricos | 120 | backend-sr, qa |
| Documentación, capacitación y transferencia tecnológica | 208 | pm, backend-sr, qa |
| Gestión de proyecto y aseguramiento de calidad transversal | 284 | pm, ux, qa |
| **Total** | **3340** | |

## Alcance por modulo


### Plataforma base y seguridad (SSO, RBAC, auditoría, integraciones transversales)

- Documento de arquitectura técnica y diagrama general (E1)
- Modelo de datos y catálogos comunes (RBD, comunas, cargos, calidades jurídicas)
- RBAC, carteras y subrogancias temporales con revocación automática
- Auditoría inmutable transversal (log de solo lectura de toda escritura)
- Integración Clave Única (OIDC/OAuth2, mapeo RUN a perfil)
- Integración FirmaGob (firma avanzada atendida/desatendida)
- SSO Microsoft 365 / Azure AD para perfiles institucionales
- Cifrado en tránsito/reposo y hardening OWASP Top 10
- Ambientes dev/qa/prod y CI/CD sobre AWS
- Plan de contingencia ante indisponibilidad de servicios externos (Clave Única, FirmaGob, SIGE, FUDEI, M365)


### Sistema de Administración de Cargas Horarias

- Registro base por establecimiento (RBD, matrícula, prioritarios, NEET/NEEP, programas)
- Motor de reglas de proporcionalidad 65/35, 60/40 y JECD-NT Parvularia
- Carga por asignatura y conversión automática HA→HC parametrizable
- Gestión de planes de estudio MINEDUC/propios, talleres JEC y validación de horas
- Vista de horarios con detección de choques e itinerantes
- Flujo de trabajo de 11 etapas con estados y validaciones (informativas/advertencias/bloqueantes)
- Control de tope de 44h consolidando itinerantes y flujo de excepción
- Frontend módulo Director/a de Establecimiento (elaboración y envío)
- Frontend módulo Nivel Central (revisión, validación técnica, aprobación)
- Reportería consolidada exportable Excel/PDF
- Firma de actas de aprobación y oficios (reuso de integración FirmaGob)
- QA y pruebas del módulo (funcional + regresión)


### Sistema de Control de Dotación

- Ficha única de funcionario con semáforo de estado
- Identificación automática de itinerantes y validación de 44h
- Flujo de discrepancias (tickets foliados, escalamiento SUATP, oficio PDF)
- Modificaciones retroactivas con doble fecha y cierre mensual congelado
- Validación cruzada semanal con reporte de discrepancias por sistema
- Generación de contratos/resoluciones desde plantillas + firma
- Idoneidad psicológica con alerta bloqueante
- Registro de acuerdos sindicales de reducción horaria
- Portal de autoservicio del funcionario (Clave Única)
- Alertas automáticas (indefinido, bienios, vencimientos, horas extra)
- Frontend administrativo GDP/SUATP
- QA y pruebas del módulo


### Módulo PIE y Asistentes de la Educación

- Nómina NEE (6 bloques de evaluación, catálogo Decreto 170/2009)
- Formulario 8162 con cálculo automático de horas (tabla de proporcionalidad)
- Gestión de vigencias, alertas y PAEC obligatorio para diagnóstico TEA
- Módulo de Asistentes de la Educación (cargo/función, topes, bienios)
- Carga documental con trazabilidad completa (usuario, fecha, hora)
- Frontend Coordinación PIE / Director / Equipo de Inclusión
- Exportación del Formulario 8162 en Excel para envío a MINEDUC
- QA y pruebas del módulo


### Sistema de Control de Gestión (SCG / UPCG)

- M1 Definiciones estratégicas (mapa BSC)
- M2 Catálogo de instrumentos de gestión y fichas de indicadores
- M3 Roles, permisos y subrogancias específicas del módulo
- M4 Calendario y alertas configurables (recordatorios, notificaciones)
- M5 Gestión de Medios de Verificación (flujo carga-revisión-subsanación-aprobación)
- M6 Avance y semáforo operativo (reportado vs efectivo, ponderado)
- M7 Planes, acciones e hitos
- M8 Gestión de riesgos (mitigación obligatoria, notificaciones trimestrales)
- M9 Generación de informes DOCX y cierre oficial con FirmaGob
- M10 Auditoría y metacontrol (log de solo lectura, métricas SLA)
- M11 Expedientes SharePoint (integración documental)
- M12 Modelo de datos para Power BI
- M13 Configuración y administración del módulo
- Frontend dashboards, fichas y semáforos (parte 1)
- Frontend flujos de MV, riesgos e informes (parte 2)
- QA y pruebas del módulo


### Automatización RPA (Robot SIGE + Robot FUDEI unificado)

- Orquestador unificado (cola de ejecución, credenciales centralizadas, periodicidad configurable)
- Robot SIGE: extracción y comparación de dotación vs SIGE con historial 24 meses
- Robot FUDEI: descarga de formularios FU vía RPA con claves SIGE
- Bóveda de credenciales cifrada, rotación de claves y registro de acceso
- Motor de conciliación con severidad, asignación automática y flujo de subsanación
- Tablero de monitoreo de ejecución RPA (estado, tasa de éxito, errores)
- Notificaciones configurables (correo institucional, canal interno)
- QA y pruebas de resiliencia (reintentos, modo degradado)


### Integraciones transversales (Minga, SharePoint, Power BI, M365)

- Integración con plataforma institucional Minga Educativa (SSO, modelo de datos, identidad visual)
- SharePoint como repositorio documental oficial (API, expedientes)
- Power BI: modelo de datos normalizado y exportable
- Notificaciones M365/Teams


### Migración de datos históricos

- Migración histórica SCG (2025 completo, 2024 solo PMG)
- Migración e importación masiva desde Excel actuales (dotación, cargas horarias, PIE)
- Validación, limpieza y conciliación de datos migrados


### Documentación, capacitación y transferencia tecnológica

- Manuales de usuario y administrador por componente y perfil (E4)
- Plan de capacitación y material de apoyo (E7)
- Sesiones de capacitación a equipo administrador y usuarios clave de los 4 componentes
- Documentación técnica final para transferencia (arquitectura, modelo de datos, diccionario de datos - E5/E6)
- Handover formal: transferencia de repositorios, credenciales, código fuente y capacitación técnica al equipo SLEP
- Informe de pruebas y certificación (E8)
- Acta de puesta en producción (E9)


### Gestión de proyecto y aseguramiento de calidad transversal

- Plan de proyecto detallado, carta Gantt y criterios de aceptación por módulo (E3)
- Coordinación y seguimiento del proyecto durante los 10 meses de ejecución
- Reuniones, refinamientos y demos con las subdirecciones/coordinaciones del SLEP (4 sistemas)
- Prototipo navegable de módulos críticos (E2)
- QA de integración cross-módulos (los 4 sistemas comparten auth, datos y auditoría)
- Pruebas de aceptación de usuario (UAT) con las unidades técnicas del SLEP
- Pruebas de seguridad (OWASP Top 10, pentesting básico)



## Supuestos

- El equipo mínimo obligatorio (1 Jefe de Proyecto, 2 Desarrolladores, 1 Profesional QA) debe participar efectivamente durante toda la ejecución, sin subcontratación del desarrollo principal.
- Se asume desarrollo remoto con reuniones periódicas con las unidades técnicas del SLEP Chiloé distribuidas en 10 comunas insulares.
- El TDR exige transferencia de código fuente y propiedad intelectual completa al SLEP Chiloé al finalizar el contrato, incluyendo documentación técnica, scripts de BD, repositorio Git y handover formal — esto incrementa las horas de documentación y capacitación respecto de un proyecto sin esta exigencia.
- Se asume acceso oportuno por parte del SLEP y MINEDUC a documentación de integración de SIGE, FUDEI, Clave Única y FirmaGob.
- El detalle exhaustivo de reglas de negocio, validaciones, pantallas y catálogos está en los Anexos 1-4 (levantamientos funcionales), no incluidos en el TDR provisto; el alcance real podría variar respecto de esta estimación una vez revisados.
- Garantía post-producción de 12 meses con corrección de errores y vulnerabilidades sin costo adicional, y SLA de primera respuesta de 4 horas hábiles, ya contempladas dentro del precio ofertado.


## Riesgos

- Los Robots RPA (SIGE y FUDEI) dependen de plataformas ministeriales sin API oficial documentada; cambios de interfaz, captcha o credenciales pueden afectar el cronograma de forma impredecible.
- La integración con la plataforma legacy institucional 'Minga Educativa' (PHP/MySQL) sin documentación técnica provista puede generar retrabajo de arquitectura.
- El plazo fijo de 10 meses para 4 sistemas interoperables + 2 integraciones RPA + migración histórica + transferencia de código fuente es un cronograma muy ajustado dado el alcance.
- La conectividad limitada del territorio insular de Chiloé puede complicar las pruebas de disponibilidad y el cumplimiento del SLA de 4 horas hábiles durante la garantía.
