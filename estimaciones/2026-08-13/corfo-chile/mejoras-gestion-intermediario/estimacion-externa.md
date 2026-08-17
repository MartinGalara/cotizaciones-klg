# Estimacion — corfo-chile

**Fecha:** 2026-08-13

## Resumen

Corfo (Gerencia de Inversion y Financiamiento) requiere implementar 8 requerimientos funcionales (RF01-RF08) sobre una plataforma existente para evaluacion de intermediarios financieros, formalizacion y registro de gestiones, bajo Convenio Marco Chilecompra 2239-19-LR23. Stack impuesto: React 18 + Fluent UI 8 + .NET Core 8 Web API + SQL Server 2014+. Plazo total 70 dias habiles (50 desarrollo + 20 QA Corfo), 2 hitos de pago (60/40), equipo minimo 2 full-stack senior + JP, entrega de codigo fuente en TFS y garantia 6 meses.

## Compromiso de esfuerzo por modulo



| Modulo | Horas | Perfiles asignados |
|--------|-------|--------------------|
| Setup, arquitectura de referencia Corfo y alineamiento | 44 | fullstack-sr, pm |
| RF01 - Busqueda de intermediarios | 56 | backend-ssr, frontend-ssr |
| RF02 - Crear intermediario (formulario, bitacora, historial) | 94 | backend-sr, frontend-ssr |
| RF03 - Completar registro intermediario (portal externo + workflow) | 94 | backend-sr, backend-ssr, frontend-ssr |
| RF04 - Ficha de intermediario (multi-pestana consolidada) | 104 | backend-sr, frontend-ssr |
| RF05 - Registro de gestiones (reuniones) | 48 | backend-ssr, frontend-ssr |
| RF06 - Hoja de vida (export Excel + PDF) | 28 | backend-sr |
| RF07 - Configuracion prepostulacion (modificacion modulo Postulaciones existente) | 76 | backend-sr, frontend-ssr |
| RF08 - Seguimiento (periodicidad de cargas) | 48 | backend-sr, frontend-ssr |
| QA, pauta de pruebas y certificacion | 100 | qa |
| Documentacion, traspaso tecnico y capacitacion (transferencia a Corfo) | 78 | fullstack-sr, devops |
| Gestion de proyecto (PM + reuniones semanales) | 60 | pm |
| Garantia 6 meses (soporte correctivo post go-live) | 36 | fullstack-sr |
| **Total** | **866** | |

## Alcance por modulo


### Setup, arquitectura de referencia Corfo y alineamiento

- Onboarding equipo, acceso VPN, revision codigo existente, configuracion equipos segun politicas Corfo
- Analisis funcional detallado, refinamiento de RFs con lider funcional Corfo, carta Gantt semanal


### RF01 - Busqueda de intermediarios

- Endpoint de busqueda con filtros compuestos (RUT, fechas, etapa, instrumento, programa, ejecutivo, estado) + paginado + export Excel
- UI React + Fluent 8: filtros, grilla estandar Corfo (buscador, paginado, export), acciones por fila


### RF02 - Crear intermediario (formulario, bitacora, historial)

- Backend: creacion IFI, validacion RUT (formato + no duplicado), integracion consulta SII para razon social, gestion contactos multiples
- Backend: modelo y persistencia de bitacora + historial de cambios (audit trail con motivo, valor anterior/nuevo)
- Frontend: formulario nuevo IFI, edicion, modal contactos, vistas bitacora e historial


### RF03 - Completar registro intermediario (portal externo + workflow)

- Backend: formulario complementario con guardado parcial, integracion con motor de workflow existente (etapas, roles, acciones)
- Backend: carga de documentos (multi-formato configurable), storage, visualizacion y reemplazo
- Frontend: formulario multi-seccion + pestana antecedentes + carga/reemplazo docs + guardado parcial


### RF04 - Ficha de intermediario (multi-pestana consolidada)

- Backend: endpoints consolidados por pestana (info general, contactos, docs internos/externos, reuniones, usuarios, programas/cupos)
- Frontend: ficha con 6 pestanas, control de visibilidad por rol (interno/externo), export Excel de contactos y usuarios
- Backend: cupos vigentes + historico por trimestre (obtencion desde cierres), pop-up historico


### RF05 - Registro de gestiones (reuniones)

- Backend: CRUD reuniones + participantes + adjuntos + export Excel
- Frontend: pestana reuniones + modal alta con participantes dinamicos + edicion + acceso desde menu Gestion


### RF06 - Hoja de vida (export Excel + PDF)

- Backend: consolidacion de datos + generacion Excel y PDF con template Corfo


### RF07 - Configuracion prepostulacion (modificacion modulo Postulaciones existente)

- Backend: extender modulo Postulaciones (nuevo tipo, tabla config formularios/documentos por flujo, etapas post-aprobacion configurables por BBDD)
- Frontend: cambios en interfaz de Postulaciones (filtro, columna, export), nueva solicitud pop-up, activacion formularios/documentos, pestana solicitud info


### RF08 - Seguimiento (periodicidad de cargas)

- Backend: modelo periodicidad + calculo estado (pendiente/al dia) por tipo doc, IFI y periodo
- Frontend: pestana Seguimiento, buscador, tabla con acciones subir/descargar


### QA, pauta de pruebas y certificacion

- Pauta de pruebas para certificacion QA Corfo (documento formal)
- Ejecucion pruebas funcionales por RF + informe de pruebas del proveedor
- Iteraciones QA Corfo (correcciones post-observaciones en ventana 20 dh)


### Documentacion, traspaso tecnico y capacitacion (transferencia a Corfo)

- Documentacion de diseno tecnico y funcional segun plantillas Corfo (incluye +10-15% por transferencia formal codigo fuente)
- Pauta de traspaso entre ambientes + apoyo pasaje a produccion
- Traspaso tecnico + sesion de presentacion al area + entrega codigo en TFS


### Gestion de proyecto (PM + reuniones semanales)

- Jefe de proyecto: coordinacion equipo, reuniones semanales con Corfo, seguimiento Gantt (desviacion max 5%), gestion de hitos 60/40


### Garantia 6 meses (soporte correctivo post go-live)

- Reserva de horas para correccion de defectos durante garantia (6 meses desde termino del servicio)



## Supuestos

- El equipo minimo obligatorio es 2 desarrolladores Full Stack (React 18 + Fluent UI 8 + .NET Core 8 + SQL Server) con dedicacion completa + 1 Jefe de Proyecto.
- Corfo entrega al inicio: plantillas de documentacion, arquitectura de referencia, acceso al codigo actual y credenciales VPN.
- Existe motor de workflow ya operativo en el sistema (usado en RF03 y RF07); se reutilizan sus tablas y logica.
- El modulo 'Postulaciones' esta operativo y sera modificado en RF07 sin refactor estructural.
- Servicio de consulta SII para razon social por RUT esta disponible con documentacion.
- Entrega de todos los componentes de software actualizados en TFS + documentacion tecnica/funcional + pauta y traspaso a Corfo.
- Garantia de 6 meses desde el termino del servicio para correccion de defectos.
- Reuniones semanales presenciales u online en Moneda 921, Santiago; gastos de traslado por cuenta del proveedor.


## Riesgos

- Plazo agresivo: 50 dias habiles de implementacion + 20 dh de pruebas Corfo. Desviacion maxima permitida 5% respecto a Gantt.
- Codigo existente puede tener deuda tecnica o falta de documentacion que impacte tiempos de descubrimiento en RF03 y RF07.
- Iteraciones de QA Corfo pueden requerir esfuerzo adicional no acotado si las observaciones son extensas.
- Integracion con SII (razon social por RUT) depende de disponibilidad del servicio y de su documentacion.
