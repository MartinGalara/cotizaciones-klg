# Estimacion — subsecretaria-energia-chile

**Fecha:** 2026-07-29

## Resumen

Diseno y prototipado (no desarrollo productivo) de un nuevo tramite TSST para la plataforma e-Declarador de la SEC, orientado al registro y declaracion de Sistemas Solares Termicos. El alcance abarca levantamiento del rubro y de tramites SEC, diseno de la plataforma de declaracion (perfiles instalador, coordinador, fiscalizador y reporteria) con scoring automatico, diseno de una plataforma de autorizacion de productos integrada, y un prototipo funcional que respete el stack legado (Java 8, Struts 1 / Spring MVC 4.3, Oracle 11g). Un unico profesional dedicado durante 130 dias corridos, con tres informes entregables (30/60/100 dias) y garantia >=6 meses.

## Compromiso de esfuerzo por modulo



| Modulo | Horas | Perfiles asignados |
|--------|-------|--------------------|
| Levantamiento del rubro y tramites SEC | 84 | pm, backend-sr |
| Diseno de la plataforma de declaracion TSST | 160 | ux, backend-sr |
| Diseno de la plataforma de autorizacion de productos SST | 52 | ux, backend-sr |
| Prototipo funcional integrado | 254 | backend-sr, backend-ssr, qa |
| Informes, gestion y garantia | 192 | pm, backend-sr |
| **Total** | **742** | |

## Alcance por modulo


### Levantamiento del rubro y tramites SEC

- Levantamiento del mercado de Sistemas Solares Termicos en Chile: actores, cadena (diseno, instalacion, puesta en marcha, mantencion, fiscalizacion) e interacciones con el Estado
- Levantamiento del proceso de tramites declarativos ante la Unidad de Sostenibilidad Energetica de la SEC en e-Declarador; identificar similitudes con TSST
- Revision de documentos: Manual de usuario, Propuesta de Declaracion SST a medida, Propuesta de Declaracion SST prefabricados; sintetizar requerimientos tecnicos


### Diseno de la plataforma de declaracion TSST

- Diseno funcional del perfil y modulo Instalador (flujo declarativo end-to-end, validaciones, estados)
- Diseno de los perfiles y modulos Coordinador y Fiscalizador (asignacion, revision, criticidad, acciones)
- Diseno del perfil y modulo de reporteria interna (info tecnica de instalaciones, cantidades, instaladores)
- Definicion de logica operativa, reglas de negocio y motor de scoring automatico con reglas modificables
- Modelo de datos (Oracle 11g) para declaraciones, actores, documentos anexos, historial y scoring


### Diseno de la plataforma de autorizacion de productos SST

- Diseno funcional del registro de productos autorizados (alta, revision, aprobacion, vigencia)
- Modelo de datos e integracion logica con la plataforma de declaracion (referenciar productos autorizados desde la declaracion)


### Prototipo funcional integrado

- Setup del prototipo respetando patron y stack legado (Java 8, Spring MVC 4.3 / Struts 1, WebLogic 12c, Oracle 11g, Bootstrap)
- Prototipo del modulo Instalador: formularios de declaracion TSST, validaciones y estados
- Prototipo de modulos Coordinador y Fiscalizador: bandeja, asignacion, revision, criticidad
- Prototipo del motor de scoring parametrizable de declaraciones
- Prototipo del modulo de autorizacion de productos e integracion con el modulo de declaracion
- Prototipo del modulo de reporteria (listados, filtros, exports basicos)
- QA funcional del prototipo: definicion de casos, ejecucion y bitacora


### Informes, gestion y garantia

- Reunion de inicio, plan de trabajo y reuniones periodicas con contraparte tecnica (con minutas)
- Elaboracion Informe 1 (levantamientos 4.1.1, 4.1.2, 4.1.3) a los 30 dias
- Elaboracion Informe 2 (disenos 4.1.4 y 4.1.5) a los 60 dias
- Informe 3 / Final: entrega del prototipo, informe consolidado y archivos de respaldo (4.1.6)
- Correcciones y observaciones sobre los informes (hasta 2 iteraciones por informe)
- Reserva de garantia post-entrega (6 meses) para correccion de errores respecto de definiciones iniciales



## Supuestos

- El alcance es diseno y prototipado (no desarrollo productivo). El prototipo demuestra factibilidad y sirve de base para una implementacion posterior en ambiente productivo, que no forma parte de esta contratacion.
- El prototipo respeta el patron y stack de e-Declarador existente: Oracle 11g, Java 8, Struts 1 (declaracion) y Spring MVC 4.3 (productos), WebLogic 12c, Bootstrap.
- La Subsecretaria facilitara acceso a la documentacion, sistemas actuales y sesiones con la Unidad de Sostenibilidad Energetica de la SEC dentro de plazos razonables.
- Un profesional senior dedicado full-time durante los 130 dias, con perfil Java + Oracle/MySQL y experiencia en aplicaciones web similares, actuando tambien como jefe de proyecto tecnico.
- Garantia de software ofertada: 6 meses desde entrega, acotada a errores respecto de las definiciones iniciales.
- La revision de cada informe se realiza en 10 dias habiles y las iteraciones de correccion se limitan a 2 por informe, segun lo estipulado en el pliego.
- La contratacion opera bajo Convenio Marco 2239-19-LR23, tramo 2 (>100 UTM y <=500 UTM); el precio final incluye el descuento por tramo aplicable.


## Riesgos

- El stack legado (Struts 1, Java 8, Oracle 11g, WebLogic 12c) esta descontinuado; conseguir un profesional con experiencia real en Struts 1 es dificil.
- El scoring automatico con reglas modificables puede escalar en complejidad segun cuan sofisticada sea la definicion de reglas por parte de la SEC.
- La integracion con el sistema institucional e-Declarador durante el prototipo depende de accesos y ambientes controlados por la SEC (tercero), no por el mandante.
- Multas por atraso segun bases del Convenio Marco 2239-19-LR23; el cronograma 30/60/100 dias es ajustado si hay demoras en la validacion de la contraparte tecnica.
