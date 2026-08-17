# Estimacion interna KLG — subsecretaria-energia-chile

**Fecha:** 2026-07-29
**Modelo comercial detectado:** proyecto
**Moneda original de la licitacion:** UF
**Tipo de cambio usado:** 2026-07-27 (⚠ 2 dias de antiguedad)

> ⚠ **SANITY CHECK PRESUPUESTO FALLADO**
>
> Suma comprometida (541.91 UF, 193.5%) supera el techo del pliego (280.00). La formula no cierra — KLG + impuestos + partner (a ratio configurado) excede lo disponible.

## Resumen ejecutivo

Diseno y prototipado (no desarrollo productivo) de un nuevo tramite TSST para la plataforma e-Declarador de la SEC, orientado al registro y declaracion de Sistemas Solares Termicos. El alcance abarca levantamiento del rubro y de tramites SEC, diseno de la plataforma de declaracion (perfiles instalador, coordinador, fiscalizador y reporteria) con scoring automatico, diseno de una plataforma de autorizacion de productos integrada, y un prototipo funcional que respete el stack legado (Java 8, Struts 1 / Spring MVC 4.3, Oracle 11g). Un unico profesional dedicado durante 130 dias corridos, con tres informes entregables (30/60/100 dias) y garantia >=6 meses.

## Totales estimados por KLG

| Concepto | Bajo | Alto | Compromiso al partner |
|---|---|---|---|
| Horas hombre | 580 | 904 | 580 |
| Horas con IA | 396 | 620 | — |
| USD KLG al partner | $11600.00 | $18080.00 | — |
| Costo interno estimado | $7540.00 | $11752.00 | — |
| Monto en UF | 265.87 | 414.39 | — |


## Vigencia

- Meses de desarrollo: **4**
- Meses de garantia tecnica: **6**


## Ahorro por IA (tareas agilizables)

- **Levantamiento del rubro y tramites SEC / Levantamiento del mercado de Sistemas Solares Termicos en Chile: actores, cadena (diseno, instalacion, puesta en marcha, mantencion, fiscalizacion) e interacciones con el Estado**: 40.0% agilizable — IA acelera investigacion desk (informes sectoriales, benchmarking) y sistematizacion; entrevistas y validacion son humanas.
- **Levantamiento del rubro y tramites SEC / Levantamiento del proceso de tramites declarativos ante la Unidad de Sostenibilidad Energetica de la SEC en e-Declarador; identificar similitudes con TSST**: 20.0% agilizable — Requiere sesiones con contraparte y revision del sistema en Java/Struts en funcionamiento; IA limitada para navegar sistema legado real.
- **Levantamiento del rubro y tramites SEC / Revision de documentos: Manual de usuario, Propuesta de Declaracion SST a medida, Propuesta de Declaracion SST prefabricados; sintetizar requerimientos tecnicos**: 50.0% agilizable — IA agiliza extraccion, comparacion y sintesis de documentos tecnicos.
- **Diseno de la plataforma de declaracion TSST / Diseno funcional del perfil y modulo Instalador (flujo declarativo end-to-end, validaciones, estados)**: 30.0% agilizable — IA sugiere flujos y microcopy; la interaccion y validaciones de negocio requieren iteracion humana.
- **Diseno de la plataforma de declaracion TSST / Diseno de los perfiles y modulos Coordinador y Fiscalizador (asignacion, revision, criticidad, acciones)**: 25.0% agilizable — Requiere entendimiento fino de la operatoria SEC; IA ayuda con patrones de workflows administrativos.
- **Diseno de la plataforma de declaracion TSST / Diseno del perfil y modulo de reporteria interna (info tecnica de instalaciones, cantidades, instaladores)**: 40.0% agilizable — Dashboards estandar; IA acelera propuesta de KPIs y layouts.
- **Diseno de la plataforma de declaracion TSST / Definicion de logica operativa, reglas de negocio y motor de scoring automatico con reglas modificables**: 25.0% agilizable — Diseno de reglas modificables y scoring parametrizable; validacion es humana.
- **Diseno de la plataforma de declaracion TSST / Modelo de datos (Oracle 11g) para declaraciones, actores, documentos anexos, historial y scoring**: 40.0% agilizable — IA acelera DDL, normalizacion y diagramas ER; ajuste al patron legado es manual.
- **Diseno de la plataforma de autorizacion de productos SST / Diseno funcional del registro de productos autorizados (alta, revision, aprobacion, vigencia)**: 35.0% agilizable — Patron CRUD con workflow de aprobacion; IA acelera wireframes.
- **Diseno de la plataforma de autorizacion de productos SST / Modelo de datos e integracion logica con la plataforma de declaracion (referenciar productos autorizados desde la declaracion)**: 35.0% agilizable — Interoperabilidad entre ambas plataformas; IA acelera el modelo relacional.
- **Prototipo funcional integrado / Setup del prototipo respetando patron y stack legado (Java 8, Spring MVC 4.3 / Struts 1, WebLogic 12c, Oracle 11g, Bootstrap)**: 30.0% agilizable — Scaffolding parcialmente automatizable; el stack legado (Struts 1) limita generacion moderna con IA.
- **Prototipo funcional integrado / Prototipo del modulo Instalador: formularios de declaracion TSST, validaciones y estados**: 35.0% agilizable — CRUD sobre patron conocido; IA acelera JSPs y controllers repetitivos.
- **Prototipo funcional integrado / Prototipo de modulos Coordinador y Fiscalizador: bandeja, asignacion, revision, criticidad**: 30.0% agilizable — Vistas de gestion sobre modelo compartido; parcialmente boilerplate.
- **Prototipo funcional integrado / Prototipo del motor de scoring parametrizable de declaraciones**: 20.0% agilizable — Logica de negocio no trivial; la parametrizacion requiere diseno cuidadoso.
- **Prototipo funcional integrado / Prototipo del modulo de autorizacion de productos e integracion con el modulo de declaracion**: 30.0% agilizable — Workflow de autorizacion + lookup desde declaraciones.
- **Prototipo funcional integrado / Prototipo del modulo de reporteria (listados, filtros, exports basicos)**: 45.0% agilizable — Reportes tabulares con export a XLSX; boilerplate alto.
- **Prototipo funcional integrado / QA funcional del prototipo: definicion de casos, ejecucion y bitacora**: 15.0% agilizable — QA exploratoria requiere criterio humano; IA ayuda a generar casos base.
- **Informes, gestion y garantia / Reunion de inicio, plan de trabajo y reuniones periodicas con contraparte tecnica (con minutas)**: 20.0% agilizable — Ceremonias humanas; IA solo apoya minutas.
- **Informes, gestion y garantia / Elaboracion Informe 1 (levantamientos 4.1.1, 4.1.2, 4.1.3) a los 30 dias**: 50.0% agilizable — Redaccion tecnica altamente agilizable.
- **Informes, gestion y garantia / Elaboracion Informe 2 (disenos 4.1.4 y 4.1.5) a los 60 dias**: 45.0% agilizable — Documento de diseno; IA acelera armado, diagramas y consolidacion.
- **Informes, gestion y garantia / Informe 3 / Final: entrega del prototipo, informe consolidado y archivos de respaldo (4.1.6)**: 40.0% agilizable — Documentacion final extensa; IA acelera consolidacion.
- **Informes, gestion y garantia / Correcciones y observaciones sobre los informes (hasta 2 iteraciones por informe)**: 30.0% agilizable — Ajustes reactivos; IA ayuda pero depende del alcance de las observaciones.
- **Informes, gestion y garantia / Reserva de garantia post-entrega (6 meses) para correccion de errores respecto de definiciones iniciales**: 20.0% agilizable — Trabajo reactivo sobre codigo prototipo; poca aceleracion por IA.


Reduccion total estimada: **184h** (bajo) / **284h** (alto).

## Sugerencias de precio al partner

Rangos en USD sobre el precio base KLG:

| Margen | USD bajo | USD alto |
|---|---|---|
| +15% | $13340.00 | $20792.00 |
| +20% | $13920.00 | $21696.00 |
| +25% | $14500.00 | $22600.00 |


## Analisis competitivo del precio del pliego

**Modelo:** aplicamos la formula del partner (ratio fijo sobre lo que le paga a KLG). Del techo del pliego se descuentan KLG (horas promedio × rate × TC), impuestos e importe del partner. Lo que sobra es el **margen competitivo** — cuanto podemos bajar el precio de la oferta y seguir cerrando los numeros con la formula pactada.

**Horas KLG (promedio):** 742 h ≡ **340.13 UF** al rate KLG × TC vigente.

| Concepto | Valor (UF) | % del total |
|---|---:|---:|
| Total de la licitacion | 280.00 | 100.0% |
| — KLG (horas promedio × rate) | 340.13 | 121.5% |
| — Impuestos (20% del total) | 56.00 | 20.0% |
| — Partner (42.9% de KLG) | 145.78 | 52.1% |
| = **Suma comprometida** | **541.91** | **193.5%** |
| = **Margen competitivo** | **-261.91** | **-93.5%** |

Sin margen competitivo: la suma KLG + impuestos + partner (193.5%) supera el 100% del techo del pliego. Descartar u obtener descuento del partner.

_TC USD → UF: 0.0229._



## Viabilidad

- **Numerica (rate vs costo):** viable
- **Cualitativa (subagent):** ajustado
  - Razones: El techo de 280 UF es acotado para el alcance (levantamiento + diseno de dos plataformas + prototipo funcional integrado + 3 informes + 6 meses de garantia). Es viable con equipo minimo (un titular senior + apoyo puntual UX/QA) y uso intensivo de IA para documentacion y scaffolding, pero el margen queda ajustado y expuesto a observaciones del cliente e imprevistos con el stack legado.
  - Sugerencias: Ofertar el minimo de garantia (6 meses) exigido por bases; delimitar por escrito el numero de wireframes/pantallas del prototipo desde la reunion de inicio; anclar el scoring a un motor de reglas simple (JSON o tabla) para evitar sobre-ingenieria; presupuestar la reserva de correcciones dentro de las 2 iteraciones permitidas por informe.
  

## Supuestos (visibles al partner)

- El alcance es diseno y prototipado (no desarrollo productivo). El prototipo demuestra factibilidad y sirve de base para una implementacion posterior en ambiente productivo, que no forma parte de esta contratacion.
- El prototipo respeta el patron y stack de e-Declarador existente: Oracle 11g, Java 8, Struts 1 (declaracion) y Spring MVC 4.3 (productos), WebLogic 12c, Bootstrap.
- La Subsecretaria facilitara acceso a la documentacion, sistemas actuales y sesiones con la Unidad de Sostenibilidad Energetica de la SEC dentro de plazos razonables.
- Un profesional senior dedicado full-time durante los 130 dias, con perfil Java + Oracle/MySQL y experiencia en aplicaciones web similares, actuando tambien como jefe de proyecto tecnico.
- Garantia de software ofertada: 6 meses desde entrega, acotada a errores respecto de las definiciones iniciales.
- La revision de cada informe se realiza en 10 dias habiles y las iteraciones de correccion se limitan a 2 por informe, segun lo estipulado en el pliego.
- La contratacion opera bajo Convenio Marco 2239-19-LR23, tramo 2 (>100 UTM y <=500 UTM); el precio final incluye el descuento por tramo aplicable.


## Supuestos internos KLG (no compartidos)

- Presupuesto techo 280 UF (aprox USD 12.2K al TC actual). Es un contrato pequeno; se cotiza con equipo minimo y apoyo intensivo de IA para mantener margen.
- El prototipo se entrega como demostrador funcional; no se compromete estabilidad productiva, performance ni cobertura de tests exhaustiva.
- Se optimiza el mix de perfiles: mucho backend-sr (unico profesional titular) + apoyo puntual UX y QA absorbidos internamente.
- Riesgo cambiario UF/CLP -> USD sobre 130 dias mas 6 meses de garantia.


## Riesgos (visibles al partner)

- El stack legado (Struts 1, Java 8, Oracle 11g, WebLogic 12c) esta descontinuado; conseguir un profesional con experiencia real en Struts 1 es dificil.
- El scoring automatico con reglas modificables puede escalar en complejidad segun cuan sofisticada sea la definicion de reglas por parte de la SEC.
- La integracion con el sistema institucional e-Declarador durante el prototipo depende de accesos y ambientes controlados por la SEC (tercero), no por el mandante.
- Multas por atraso segun bases del Convenio Marco 2239-19-LR23; el cronograma 30/60/100 dias es ajustado si hay demoras en la validacion de la contraparte tecnica.


## Riesgos internos KLG (no compartidos)

- Precio techo fijo 280 UF con descuento de Convenio Marco tramo 2 aplicado: margen ajustado, sensible a horas adicionales por observaciones del cliente.
- El pliego permite hasta 2 iteraciones de correcciones por informe; si el mandante es exigente, el consumo real de horas puede exceder el modelo.
- Conseguir profesional con experiencia demostrable en Struts 1 + Java 8 puede requerir un rate por encima del promedio interno.
- La reserva de garantia de 6 meses inmoviliza capacidad y puede convertirse en trabajo efectivo si aparecen defectos vs definiciones iniciales.


