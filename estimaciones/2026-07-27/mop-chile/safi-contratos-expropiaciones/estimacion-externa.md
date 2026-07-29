# Estimacion — mop-chile

**Fecha:** 2026-07-27

## Resumen

Desarrollo del modulo Contratos de Expropiaciones dentro del sistema SAFI del MOP (Chile), sobre stack .NET Core 8 (C#) + MVC procedural + Oracle. Incluye 3 modulos funcionales (Ficha, Lotes, Resolucion/Decreto), 2 buscadores, integracion con sistema SIEX, autenticacion LDAP/AD, auditoria y entrega de codigo fuente + manuales. Plazo maximo 13 semanas repartido en 3 hitos de pago (10-55-35%). Presupuesto pliego 30M CLP con descuento por tramo del Convenio Marco Chilecompra 2239-19-LR23 aplicable sobre el valor base.

## Compromiso de esfuerzo por modulo



| Modulo | Horas | Perfiles asignados |
|--------|-------|--------------------|
| Kickoff, levantamiento y setup | 72 | pm, backend-sr |
| Integracion con SIEX | 84 | backend-sr, backend-ssr |
| Modulo Ingreso Ficha de Expropiacion | 124 | backend-sr, frontend-ssr, fullstack-ssr |
| Modulo Ingreso Lotes de Expropiacion | 64 | backend-ssr, frontend-ssr |
| Modulo Crear Contrato de Expropiacion | 120 | backend-sr, frontend-ssr |
| Modulo Resolucion / Decreto de Expropiacion | 92 | backend-sr, frontend-ssr, backend-ssr |
| Buscadores | 44 | fullstack-ssr |
| Autenticacion LDAP/AD, sesion y perfilamiento | 64 | backend-sr, backend-ssr |
| Auditoria y monitoreo | 32 | backend-sr |
| Base de datos Oracle: modelo, packages y scripts | 92 | dba |
| QA, plan de pruebas y correccion de defectos | 164 | qa, backend-ssr, backend-sr |
| Documentacion y transferencia (codigo fuente + IP) | 88 | fullstack-sr |
| Despliegues, entregas semanales y hitos | 63 | devops, backend-ssr, pm |
| PM, reuniones y coordinacion (13 semanas) | 74 | pm |
| **Total** | **1177** | |

## Alcance por modulo


### Kickoff, levantamiento y setup

- Kickoff, definicion de herramientas de versionamiento MOP, acceso VPN y ambientes
- Levantamiento tecnico: analisis del modelo SAFI existente, WS de SIEX y arquitectura MVC 3-capas
- Setup del solution .NET Core 8, estructura MVC (Presentacion/Negocio/Datos), CI local, plantillas base


### Integracion con SIEX

- Analisis y consumo de WS SIEX: expedientes, resoluciones, lotes, tasaciones, propietarios
- Capa de servicios/proxy SIEX + cache/validaciones + manejo de errores y reintentos


### Modulo Ingreso Ficha de Expropiacion

- Backend: entidad Ficha, packages Oracle, endpoints CRUD + validaciones de negocio
- Frontend: formulario Ficha con selectores por perfil, buscador de expediente, botones Grabar
- Buscador de resolucion por N con aproximacion y grilla desplegable de lotes


### Modulo Ingreso Lotes de Expropiacion

- Backend: entidad Lote, integracion SIEX para tasacion/propietario/rol SII, calculo monto vigente
- Frontend: grilla de seleccion de lotes por resolucion, edicion y eliminacion con recalculo monto


### Modulo Crear Contrato de Expropiacion

- Backend: entidad Contrato, generacion N contrato, estados (Adjudicado), reglas de negocio y persistencia
- Redireccion a Programacion + creacion de Compromiso de Fondos (integracion con modulo presupuestario existente SAFI)
- Frontend: formulario Contrato (concatenacion de nombre, edicion nombre/descripcion, botones Grabar/Editar/Imprimir/Generar)


### Modulo Resolucion / Decreto de Expropiacion

- Backend: entidad Resolucion, busqueda de contratos con compromiso de fondos aprobado, tramitacion
- Frontend: formulario Resolucion (cabecera, seleccion multiple contratos, grilla lotes, fecha tramite)
- Flujo de tramitacion: cambio de estado Contrato a Resolucion o Decreto Tramitado + habilitacion de generar pagos


### Buscadores

- Buscador de Fichas de Expropiacion por N de Ficha o Centro de Gestion (con filtros por perfil, paginado, export Excel)
- Buscador de Resoluciones de Expropiacion por N o Situacion (filtros por perfil, paginado, export Excel)


### Autenticacion LDAP/AD, sesion y perfilamiento

- Integracion con WS de autenticacion MOP (LDAP/Active Directory)
- Control de sesion activa en todas las paginas + redireccion a login
- Perfilamiento: validacion por pagina, filtros por perfil en selectores (servicio, centro, subcentro de gestion)


### Auditoria y monitoreo

- Modulo transversal de auditoria: creacion, modificacion, cambio de estado, eliminacion de documentos (usuario, fecha, hora, tipo)


### Base de datos Oracle: modelo, packages y scripts

- Diseno y modificaciones al modelo de datos SAFI existente (tablas nuevas + intervenidas con PK/FK/indices)
- Packages Oracle con procedures/funciones por modulo (optimizados <5s por consulta)
- Scripts de migracion, diccionario de BD (tablas y columnas nuevas o intervenidas) + incremento por transferencia codigo fuente


### QA, plan de pruebas y correccion de defectos

- Plan de pruebas por modulo con matriz de requerimientos (entregable por hito)
- Ejecucion de pruebas funcionales por hito (buscadores, ficha, lotes, resolucion) y validacion con Contraparte Tecnica
- Correccion de defectos (5 dias habiles maximo por politica de multas)
- Analisis con herramienta de ciberseguridad y correccion para pasar minimo nivel de riesgo


### Documentacion y transferencia (codigo fuente + IP)

- Manual de Instalacion (aumentado 10-15% por transferencia codigo fuente)
- Manual de Usuario con capturas y flujos
- Manual de Sistema (arquitectura, capas, integraciones, BD) - aumentado por transferencia
- Presentaciones de uso del sistema (capacitacion) - handover al equipo MOP


### Despliegues, entregas semanales y hitos

- Despliegue en Desarrollo/Pruebas/Produccion (3 ambientes MOP) con documentacion asociada
- Entrega semanal de avance (viernes) con archivo de detalle de la solucion
- Preparacion y validacion de los 3 hitos formales (Buscadores / Ficha+Lotes / Resolucion+Docs)


### PM, reuniones y coordinacion (13 semanas)

- Reuniones semanales de seguimiento + actas (obligatorias por politica de multas)
- Gestion de riesgos, cambios y coordinacion con Contraparte Tecnica MOP



## Supuestos

- Equipo minimo obligatorio: 2 programadores .NET Core 6+ (uno exclusivo full-time 9-18 hora Chile con rol de lider, otro segun demanda), 1 DBA Oracle y 1 Jefe de Proyecto, todos operando desde territorio nacional chileno.
- Perfiles de programador deben acreditar experiencia minima de 12 meses en los ultimos 4 anos en .NET/C# y contar preferentemente con certificaciones Microsoft (impacta 30% de puntaje tecnico).
- Trabajo remoto habilitado exclusivamente mediante VPN autorizada por MOP previa firma del Anexo N4 Acta de Compromiso VPN; solo desde territorio nacional chileno.
- Se dispondra en el Kick-Off de acceso a las herramientas de versionamiento provistas por MOP y a los WS de LDAP/AD y SIEX; los NuGets/librerias externas requieren aprobacion previa de Contraparte Tecnica.
- Se entrega codigo fuente + IP + manuales completos al finalizar el proyecto (transferencia total al MOP).
- El precio ofertado es Valor Base con IVA incluido; el Valor Final al cliente se calcula aplicando el descuento adjudicado por tramo del Convenio Marco 2239-19-LR23.
- 3 hitos de pago: 10% (semana 4, Buscadores), 55% (semana 10, Ficha + Lotes), 35% (semana 13, Resolucion + Documentacion final).


## Riesgos

- Plazo maximo agresivo (13 semanas calendario) para 3 modulos + 2 buscadores + integracion SIEX + documentacion completa; margen de holgura escaso.
- Integracion con SIEX depende de disponibilidad y calidad de documentacion de los WS del sistema fuente; retrasos en definicion de interoperabilidad pueden impactar los hitos 1 y 2.
- Modificaciones al modelo de datos existente requieren aprobacion previa de la Contraparte Tecnica; ciclo de aprobacion puede introducir demoras.
- Analisis de ciberseguridad automatizado bloqueante para aceptacion del codigo; hallazgos criticos pueden requerir refactor no anticipado.
- Multas del 1% por hito por atrasos en actas, correcciones, cambios de equipo o entregas incumplidas (>75% de tareas aprobadas requeridas por hito).
- Reemplazos de personal por inasistencia superior a 5 dias habiles son obligatorios; disponibilidad de reemplazos con perfil equivalente en el mercado chileno es un riesgo operativo.
