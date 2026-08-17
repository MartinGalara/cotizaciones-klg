# Estimacion — ministerio-economia-chile

**Fecha:** 2026-08-11

## Resumen

Mantencion evolutiva de la plataforma Chequeo Digital / Digitaliza tu Pyme del Ministerio de Economia de Chile. Contrato bajo Convenio Marco Chilecompra 2239-19-LR23 por 487 UF impuestos incluidos, 16 semanas de ejecucion en 4 etapas (levantamiento, backend/datos/integraciones, frontend/reporteria, validacion y paso a produccion), con 3 informes y pagos 30/40/30. Exige equipo minimo de 5 profesionales (JP Sr, UX/UI, Lider tecnico/Arquitecto, 2 Full Stack) y traspaso completo de codigo, repositorios y credenciales.

## Compromiso de esfuerzo por modulo



| Modulo | Horas | Perfiles asignados |
|--------|-------|--------------------|
| Etapa 1 - Levantamiento, analisis funcional y diseno | 220 | arquitecto-sr, ux, pm |
| Visualizacion de resultados para empresas usuarias | 236 | frontend-sr, fullstack-sr, fullstack-ssr, backend-sr |
| Integracion y visualizacion de oferta formativa | 160 | backend-sr, backend-ssr, frontend-ssr |
| Subindicadores, algoritmo de madurez y busqueda personalizada | 184 | backend-sr, backend-ssr, fullstack-sr |
| Tableros y accesos diferenciados para agentes publicos | 176 | backend-sr, frontend-sr, backend-ssr |
| Interoperabilidad, trazabilidad y notificaciones | 168 | arquitecto-sr, backend-ssr, backend-sr |
| Etapa 4 - Validacion, QA y paso a produccion | 212 | qa, devops |
| Documentacion, capacitacion y transferencia | 180 | fullstack-sr, pm, arquitecto-sr |
| Gestion de proyecto y coordinacion | 236 | pm, fullstack-sr |
| **Total** | **1772** | |

## Alcance por modulo


### Etapa 1 - Levantamiento, analisis funcional y diseno

- Kickoff, revision de plataforma vigente (arquitectura, BD, APIs) y relevamiento de integraciones actuales
- Analisis funcional, definicion metodologica de subindicadores y algoritmo de madurez con contraparte Minecon
- UX research, definicion de recorridos y maquetas de resultados, recomendaciones y tableros (accesible y responsive)
- Redaccion del Informe I (analisis funcional, diseno tecnico, subindicadores, maquetas, plan de trabajo)


### Visualizacion de resultados para empresas usuarias

- Pantallas de resultados: madurez global, por dimension, procesos y subindicadores (React/Vue + libreria de graficos)
- Identificacion de fortalezas/brechas y recomendaciones diferenciadas por tamano/rubro/territorio
- Comparacion con mediciones anteriores y actualizacion del plan de trabajo por empresa
- Generacion y descarga de informe en PDF (template con branding Minecon, tablas, graficos y recomendaciones)


### Integracion y visualizacion de oferta formativa

- Conector / sincronizacion con Chile Emprende y otras fuentes definidas por el Ministerio (documentacion no confirmada)
- Modelo de asociacion oferta formativa a dimensiones, procesos, subindicadores y perfiles de empresa
- UI de listado priorizado de recomendaciones (cursos, talleres, contenidos) con filtros y jerarquizacion


### Subindicadores, algoritmo de madurez y busqueda personalizada

- Actualizacion del algoritmo de calculo de nivel de madurez (encadenamiento, empleo) y resguardo de comparabilidad historica
- Nuevos subindicadores + exploracion personalizada de indicadores por resultados de pregunta
- Log de indicadores adicionales consultados por el usuario
- Documentacion metodologica de subindicadores y diccionario de datos (entrega al Ministerio, transferencia)


### Tableros y accesos diferenciados para agentes publicos

- RBAC con perfiles Ministerio, Corfo, Sercotec, Centros de Negocios, Red Fortalece Pyme y otros
- Paneles agregados con filtros combinados (region, comuna, rubro, tamano, sexo, institucion derivadora, fecha, nivel)
- Exportaciones editables (XLSX/CSV) con reglas de anonimizacion y proteccion de datos personales


### Interoperabilidad, trazabilidad y notificaciones

- Revision, documentacion y correccion de APIs/servicios/conectores existentes
- Historial de mediciones por empresa y motor de comparacion inter-mediciones
- Registro de origen de derivacion e interaccion de empresas con cursos/instrumentos/programas
- Automatizacion de correos: recordatorios de nuevo chequeo, entrega de resultados, invitaciones y noticias
- Preparacion de condiciones tecnicas para interoperabilidad con PISEE 2.0 (diseno + prueba de concepto)


### Etapa 4 - Validacion, QA y paso a produccion

- Plan de pruebas, fixtures y seed data para ambiente de prueba/modo test
- Pruebas funcionales, responsivas, de reporteria, integraciones, subindicadores, PDF, perfiles y exportaciones
- Pruebas de seguridad basicas (autenticacion, RBAC, datos personales, OWASP top 10)
- DevOps: preparacion de ambientes (test/prod), pipeline de deploy, monitoreo basico
- Respaldo de informacion historica, migracion de datos y estabilizacion inicial post go-live


### Documentacion, capacitacion y transferencia

- Manuales de uso y administracion, diccionario de datos y documentacion tecnica (API, arquitectura, BD) - incluye extra por transferencia de codigo/IP
- Capacitacion a contraparte tecnica y usuaria del Ministerio (sesiones + material)
- Handover formal: traspaso de codigo, repositorios, configuraciones, credenciales y respaldos
- Redaccion del Informe II (version en pruebas) e Informe III (implementacion final)


### Gestion de proyecto y coordinacion

- Jefatura de proyecto: planificacion, seguimiento de riesgos, control de plazos y relacion operativa con contraparte (16 semanas)
- Reuniones semanales de seguimiento + coordinacion con equipos tecnicos y usuarios Minecon + minutas
- Refinamiento y ajuste de scope tras iteracion de informes (una iteracion admitida por entregable)



## Supuestos

- El cuestionario vigente del Chequeo Digital NO se modifica; el alcance es sobre la explotacion analitica, visualizacion e integracion de resultados.
- El Ministerio aporta las definiciones metodologicas (subindicadores, algoritmo de madurez, criterios de recomendacion) durante la Etapa 1; el proveedor propone e itera pero no define unilateralmente.
- La contraparte tecnica del Ministerio revisa cada informe en los 5 dias habiles establecidos; retrasos en la revision extienden el cronograma proporcionalmente.
- La plataforma vigente esta documentada y el equipo actual entrega acceso a codigo, repositorios, ambientes de test y credenciales al inicio del proyecto.
- El servicio incluye transferencia formal de codigo fuente, repositorios, configuraciones, credenciales, documentacion tecnica y capacitacion al equipo tecnico del Ministerio (exigencia explicita del TDR).
- Chile Emprende y demas fuentes de oferta formativa exponen APIs o mecanismos de sincronizacion documentados; en caso contrario el scope de integracion se acota a lo minimo viable acordado.
- PISEE 2.0 se aborda como preparacion de condiciones tecnicas (diseno + PoC), no como integracion productiva completa.
- Modalidad de trabajo remota habilitada. Reuniones semanales por videoconferencia y presenciales solo cuando el Ministerio lo requiera explicitamente en Santiago.
- El equipo minimo del TDR (JP Sr, UX/UI, Lider tecnico/Arquitecto, 2 Full Stack) se cumple; un profesional puede cubrir mas de una especialidad cuando acredite experiencia.


## Riesgos

- Plazo total de 16 semanas es ajustado para 4 etapas encadenadas con revisiones y iteraciones formales del Ministerio; retrasos en aprobacion de Informe I comprimen las etapas siguientes.
- Definicion metodologica de subindicadores y algoritmo de madurez depende de decisiones del Ministerio; iteraciones extensas en Etapa 1 pueden reducir el tiempo disponible para desarrollo.
- Integraciones con Chile Emprende y fuentes externas pueden tener documentacion pobre o requerir coordinacion con terceros que no controla el proveedor.
- Cambios de scope o incorporacion de requerimientos no previstos durante iteraciones (solo se admite una por informe) exponen a rechazo del entregable.
- Cumplimiento de proteccion de datos (Ley 19.628 y Ley 21.719) sobre datos de empresas usuarias exige atencion en anonimizacion, exportaciones y control de accesos por perfil.
