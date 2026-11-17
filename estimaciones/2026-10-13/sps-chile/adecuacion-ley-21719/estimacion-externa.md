# Estimacion — sps-chile

**Fecha:** 2026-10-13

## Resumen

Adecuacion de 5 sistemas institucionales de la Subsecretaria de Prevision Social (SIGEDOC, NUWAC, Formulario Bases EPS, Aula Previsional, PYR) a las obligaciones de la Ley 21.719 sobre proteccion de datos personales, en concordancia con la Ley 21.180. Es un proyecto de cumplimiento regulatorio con 4 etapas en 18 semanas (diagnostico, diseno, implementacion, pruebas/cierre), pago por hitos 40-30-30. No es greenfield: predomina analisis normativo, diseno de controles, actualizacion de formularios y cifrado selectivo sobre bases heterogeneas (SQL Server, MySQL, PostgreSQL). Transferencia obligatoria de codigo fuente, scripts y configuraciones a la SPS.

## Compromiso de esfuerzo por modulo



| Modulo | Horas | Perfiles asignados |
|--------|-------|--------------------|
| E1 - Diagnostico, inventario y registro de actividades | 400 | pm, ux, backend-sr |
| E2 - Diseno de la solucion de adecuacion | 356 | backend-sr, ux, fullstack-sr, pm |
| E3 - Implementacion en los 5 activos | 812 | fullstack-ssr, backend-sr, fullstack-sr, devops |
| E4 - Pruebas, documentacion y entrega de codigo | 460 | qa, backend-sr, pm, devops |
| E5 - Capacitacion, traspaso y cierre | 112 | pm, backend-sr, fullstack-sr |
| Gestion, coordinacion y gobernanza (transversal 18 semanas) | 182 | pm |
| **Total** | **2322** | |

## Alcance por modulo


### E1 - Diagnostico, inventario y registro de actividades

- Levantamiento del inventario de tratamientos de datos personales en los 5 activos (SIGEDOC, NUWAC, Form EPS, Aula Previsional, PYR): entrevistas con responsables funcionales/tecnicos, catastro de campos, categorias de datos, deteccion de datos sensibles/menores
- Construccion del registro de actividades de tratamiento: finalidad, norma legal habilitante art.21/20, categorias de titulares, destinatarios, plazos y transferencias internacionales
- Analisis normativo detallado del regimen del Titulo IV (art. 20, 21, 22, 23) aplicable a organo publico y mapeo de obligaciones por activo
- Diagnostico de brechas por activo frente a obligaciones del art. 21, priorizado por nivel de riesgo con plan de cierre y estimacion de esfuerzo
- Catastro de convenios vigentes de cesion/transferencia de datos personales y revision de duplicacion de datos entre los 5 activos (deber de coordinacion art.21 + Ley 21.180)
- Elaboracion y presentacion del entregable E1 (semana 4): consolidacion, documentacion formal, ingreso Oficina de Partes y revision con Contraparte Tecnica


### E2 - Diseno de la solucion de adecuacion

- Especificacion detallada de cambios por activo: configuracion, codigo, esquema BD y migraciones, con criterio de aceptacion por cambio (5 activos)
- Redaccion de los avisos de privacidad para los 5 activos sobre base legal habilitante y clausulas de consentimiento solo para art.22 (cesion a privados)
- Diseno funcional del mecanismo de derechos art. 23: enrutamiento al jefe superior, acuse de recibo, control de plazos art.11, catalogo de causales de denegacion
- Diseno de formularios y flujos revisados para evitar re-pedir datos ya en poder de la SPS (coordinacion inter-sistemas segun E1)
- Tabla de retencion por finalidad con plazos de conservacion por categoria/activo, armonizando con conservacion documental de SIGEDOC (Ley 21.180)
- Plan de implementacion priorizado, definicion de ambientes dev/QA/prod y entregable E2 formalizado (semana 7)


### E3 - Implementacion en los 5 activos

- Minimizacion de campos + aviso de privacidad visible en los 5 activos (SIGEDOC, NUWAC, Form EPS, Aula Previsional, PYR): ajustes en frontend y validaciones backend
- SIGEDOC (.NET/C# + SQL Server): cifrado en reposo (TDE), cifrado de columnas sensibles, enmascaramiento dinamico, auditoria de consultas
- NUWAC + Formulario Bases EPS (PHP + MySQL): cifrado InnoDB o volumen, cifrado a nivel aplicacion para sensibles, vistas restringidas, bitacora de auditoria
- Aula Previsional (PHP 8.1 + PostgreSQL): cifrado en reposo, cifrado columnar para sensibles, control de acceso por rol, auditoria
- PYR (stack por declarar): cifrado de campo sensible y financiero, control de acceso con segregacion estricta, auditoria de toda consulta por categorias especiales
- Control de acceso RBAC + registro de auditoria estandarizado en los 5 activos (consolidacion y configuracion de perfiles)
- Politicas de retencion y eliminacion automatizadas conforme a tabla aprobada en E2 + tratamiento del historial almacenado (seudonimizacion/cifrado/depuracion con aprobacion escrita)
- Mecanismo de ejercicio de derechos operativo (frontend ciudadano + backoffice SPS): ingreso de solicitud, enrutamiento, tracking de plazos art.11, catalogo de causales de denegacion, alertas de vencimiento
- Procedimiento de reporte de vulneraciones art. 14 sexies: registro, workflow interno de notificacion, plantillas de reporte a la Agencia y a titulares
- Mecanismo de publicacion mensual de convenios de cesion en sitio institucional (art. 22 inciso final): normalizacion de formato y automatizacion
- Scripts DDL/DML versionados y reversibles con respaldo y plan de reversion por cada intervencion productiva en los 5 motores (SQL Server, MySQL x2, PostgreSQL, PYR TBD)


### E4 - Pruebas, documentacion y entrega de codigo

- Pruebas funcionales + regresion sobre los 5 activos: casos de prueba, ejecucion y evidencia
- Pruebas de derechos del titular end-to-end (acceso, rectificacion, oposicion, supresion, bloqueo temporal) con casos de denegacion fundada
- Pruebas de seguridad: analisis de vulnerabilidades CVSS v3.1 sobre componentes intervenidos + verificacion de cifrado efectivo y control de acceso por rol
- Remediacion de hallazgos criticos/altos + reverificacion dentro de 10 dias habiles
- Simulacion de vulneracion + ejecucion del procedimiento de reporte art. 14 sexies con evidencia
- Informe de pruebas + matriz de trazabilidad (requisito-cambio-caso-resultado) + informe de hallazgos y remediacion
- Documentacion tecnica final: registro de actividades actualizado, politicas y procedimientos, documentacion arquitectural de cambios en los 5 activos (incremento 15% por obligacion de transferencia de codigo fuente a la SPS)
- Preparacion de entrega formal de codigo fuente, scripts, configuraciones y credenciales devueltas (seccion 19 del TDR): repositorio, versionado, acta
- Plan de verificacion posterior para uso de la SPS tras el cierre (revision periodica, responsables, indicadores)


### E5 - Capacitacion, traspaso y cierre

- Preparacion de material de capacitacion en formato editable (operacion del mecanismo de derechos + procedimiento de reporte de vulneraciones)
- Capacitacion sesion funcional por videoconferencia (hasta 25 usuarios SPS, minimo 3h) + lista de asistencia
- Capacitacion sesion tecnica por videoconferencia (hasta 5 profesionales DTI, minimo 3h) + lista de asistencia
- Traspaso operativo + acompanamiento durante la ultima semana (incremento ~15% por obligacion de transferencia de codigo fuente)
- Elaboracion y suscripcion del acta de cierre (entregables conformes, credenciales devueltas, destino de datos, inicio de garantia tecnica)


### Gestion, coordinacion y gobernanza (transversal 18 semanas)

- Jefatura de proyecto: planificacion, Gantt, reuniones con Contraparte Tecnica, control de hitos, gestion de riesgos (18 semanas)
- Suscripcion y gestion de acuerdo de tratamiento de datos (art. 15 bis), convenio de confidencialidad y matriz de responsabilidades responsable-encargado
- Adhesion a Politica de Ciberseguridad Res. Ex. 614/2025 + declaracion de herramientas, metodologias y componentes preexistentes



## Supuestos

- La SPS entrega como antecedente de contratacion: stack y licenciamiento vigente de cada motor (SQL Server edicion/licencia, MySQL distribucion, PostgreSQL 14.23) y declaracion del stack de PYR y de si Aula Previsional/PYR operan sobre software de terceros.
- La SPS declara volumen aproximado de registros, categorias de datos y existencia de datos sensibles/menores por cada activo antes del arranque, verificable en E1.
- El servicio no incluye adquisicion de licencias de motor de base de datos: si algun control exige licencia superior (ej. TDE en edicion no cubierta), la SPS resuelve o acepta equivalente propuesto.
- Las reuniones con Contraparte Tecnica y la capacitacion final son por videoconferencia (confirmado por TDR seccion E5).
- No se incluye pentest completo ni portabilidad de datos (art. 9) ni EIPD formal (art. 15 ter): el TDR excluye expresamente estos puntos para organo publico.
- El equipo minimo obligatorio son 4 profesionales (Jefe de proyecto, Especialista en proteccion de datos, Desarrollador, Especialista en seguridad), cada uno con experiencia certificable segun seccion 10.1.1 del TDR.
- La titularidad de la SPS sobre codigo fuente, scripts, configuraciones y documentacion queda recogida en el acuerdo complementario (seccion 19 del TDR).
- El cronograma del Boletin 18.623-07 (postergacion vigencia a 2026-12-01) no se modifica durante la ejecucion; en caso de modificacion, el alcance se mantiene.
- El tratamiento del historial se ejecutara solo con aprobacion escrita previa y respaldo verificado por cada depuracion.
- La SPS designara internamente al responsable de la funcion de proteccion de datos antes del inicio y actuara como interlocutor estable del proyecto.


## Riesgos

- PYR tiene stack 'por declarar': incertidumbre sobre tecnologia y licencia que condiciona el esfuerzo real de la Etapa 3. Mitigacion: E1 fija el alcance definitivo del activo.
- Si Aula Previsional opera sobre software de terceros, el alcance se restringe a configuracion y extensiones permitidas por la licencia; algunos controles pueden requerir workarounds equivalentes.
- Equipo minimo obligatorio con experiencia certificable: Especialista en proteccion de datos con 3+ anios y conocimiento del Titulo IV, Especialista en seguridad con certificacion vigente verificable en registro publico. Cualquier reemplazo requiere aprobacion expresa de la SPS.
- Plazo rigido de 18 semanas con hitos de pago 40-30-30: cada entregable sujeto a aceptacion de Contraparte Tecnica en 5 dias habiles + 5 subsanacion + 3 aprobacion. Un segundo rechazo fundado sobre la misma observacion equivale a incumplimiento de hito.
- Garantia de fiel cumplimiento del 5% del precio neto, vigencia 60 dias habiles posteriores al plazo de termino.
- Prohibicion de datos personales reales en dev/QA/capacitacion: toda la data de prueba debe ser anonimizada/seudonimizada, costo operativo adicional.
- Notificacion de vulneracion al cliente dentro de las 24 horas de tomar conocimiento (art. 14 sexies via SPS).
