# Estimacion — subsecretaria-transportes-chile

**Fecha:** 2026-08-13

## Resumen

Servicio de mantencion, estabilizacion y soporte tecnico sobre la plataforma SEIM (BPM institucional de la Subsecretaria de Transportes de Chile) durante 3 meses, con 3 meses adicionales de garantia. No es desarrollo nuevo: es correccion de incidencias, estabilizacion de funcionalidades existentes, apoyo a QA/pasos a produccion, documentacion tecnica y transferencia tecnologica formal. Presupuesto tope 15M CLP (IVA incluido) contra tres hitos (30/50/20).

## Compromiso de esfuerzo por modulo



| Modulo | Horas | Perfiles asignados |
|--------|-------|--------------------|
| Planificacion e inicio del servicio (Hito 1) | 84 | fullstack-sr, pm, devops |
| Mantencion y estabilizacion de funcionalidades (Hito 2) | 292 | fullstack-sr, fullstack-ssr, qa, devops |
| Documentacion tecnica (Hito 2) | 64 | fullstack-sr, devops |
| Transferencia tecnologica e Informe Final (Hito 3) | 79 | fullstack-sr, pm |
| Atencion de SLA y soporte durante la vigencia | 64 | fullstack-sr, pm |
| Coordinacion, gestion de proyecto y overhead | 40 | pm |
| **Total** | **623** | |

## Alcance por modulo


### Planificacion e inicio del servicio (Hito 1)

- Reunion de kickoff, revision de antecedentes tecnicos/funcionales y levantamiento de componentes SEIM en produccion, QA y en estabilizacion
- Elaboracion del Plan de Trabajo aprobado por la Contraparte Tecnica: metodologia, cronograma, priorizacion de incidencias/funcionalidades a intervenir
- Onboarding tecnico: acceso a repositorios, ambientes DEV/QA/PROD, credenciales, pipelines y setup del entorno del equipo
- Definicion del Modelo de Atencion y Soporte: procedimiento de ingreso, clasificacion, escalamiento, seguimiento (Anexos 3 y 4)


### Mantencion y estabilizacion de funcionalidades (Hito 2)

- Correccion de incidencias funcionales priorizadas por la Contraparte Tecnica sobre componentes BPM y flujos de tramitacion IMIV
- Estabilizacion de funcionalidades parcialmente implementadas y pendientes de puesta en produccion
- Correccion de errores de validacion en formularios y flujos administrativos del SEIM
- Apoyo a pruebas funcionales y tecnicas de la Contraparte, preparacion de casos y evidencia de pruebas
- Preparacion de ambientes de prueba, pipelines y validacion de despliegues previo a produccion
- Apoyo tecnico durante los pasos a produccion autorizados por la Contraparte Tecnica


### Documentacion tecnica (Hito 2)

- Documentacion tecnica por intervencion: descripcion, diagnostico, solucion, componentes modificados, scripts, evidencia y recomendaciones
- Documentacion de scripts, configuraciones, versiones de repositorio y procedimientos de despliegue


### Transferencia tecnologica e Informe Final (Hito 3)

- Reuniones de transferencia tecnologica con contraparte tecnica del MTT, preparacion de material y actas
- Sesiones de capacitacion sobre componentes intervenidos (BPM, flujos SEIM) al equipo tecnico institucional
- Elaboracion del Informe Final consolidado: actividades ejecutadas, componentes intervenidos, incidencias resueltas, riesgos y recomendaciones


### Atencion de SLA y soporte durante la vigencia

- Atencion de incidencias criticas/altas/medias/bajas conforme SLA (respuesta 6h corridas / 12h habiles / 24h habiles / 2d habiles)
- Registro, clasificacion, seguimiento y cierre de tickets, reporting periodico a Contraparte Tecnica


### Coordinacion, gestion de proyecto y overhead

- Reuniones de seguimiento semanal con Contraparte Tecnica, refinamientos de plan, coordinacion del equipo



## Supuestos

- Prestacion 100% remota; sin desplazamientos presenciales requeridos (excepto reuniones puntuales de kickoff/cierre si la Contraparte las convoca).
- El equipo minimo ofertado (Coordinador Tecnico + Full Stack + DevOps) cumple los requisitos del pliego y acredita experiencia en motores BPM y arquitecturas orientadas a procesos.
- El alcance se limita a componentes intervenidos: correccion de incidencias, estabilizacion de funcionalidades existentes y apoyo a paso a produccion; no incluye desarrollo de nuevas funcionalidades ni nuevos modulos.
- La Contraparte Tecnica provee acceso oportuno a repositorios, ambientes DEV/QA/PROD, credenciales y documentacion existente del SEIM al inicio del contrato.
- La priorizacion de incidencias y funcionalidades a intervenir la define la Contraparte Tecnica en el Plan de Trabajo del Hito 1.
- Se entrega transferencia tecnologica formal (reuniones, actas, documentacion) y transferencia de codigo fuente/documentacion de las intervenciones a la Contraparte Tecnica al cierre.
- La garantia tecnica de 3 meses posterior al cierre cubre unicamente los componentes intervenidos durante la ejecucion (no la plataforma completa).


## Riesgos

- Documentacion tecnica preexistente del SEIM incompleta o desactualizada: puede extender los tiempos de diagnostico y estabilizacion.
- SLA exigente para incidencias criticas (6h corridas) implica disponibilidad extendida del equipo tecnico durante los 3 meses.
- Motor BPM y componentes en estabilizacion no diagnosticados hoy pueden esconder complejidad estructural mayor que la observable en el pliego.
- Dependencia de la Contraparte Tecnica para autorizacion de pasos a produccion puede introducir tiempos muertos no controlables por el proveedor.
- Vigencia de solo 3 meses obliga a ejecutar plan de trabajo, intervenciones, documentacion y transferencia en ventana corta; cualquier retraso en el kickoff comprime el resto.
