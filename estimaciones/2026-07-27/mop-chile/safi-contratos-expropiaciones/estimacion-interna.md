# Estimacion interna KLG — mop-chile

**Fecha:** 2026-07-27
**Modelo comercial detectado:** proyecto
**Moneda original de la licitacion:** CLP
**Tipo de cambio usado:** 2026-07-24 (⚠ 3 dias de antiguedad)

> ⚠ **SANITY CHECK PRESUPUESTO FALLADO**
>
> Suma comprometida (37821335.84 CLP, 126.1%) supera el techo del pliego (30000000.00). La formula no cierra — KLG + impuestos + partner (a ratio configurado) excede lo disponible.

## Resumen ejecutivo

Desarrollo del modulo Contratos de Expropiaciones dentro del sistema SAFI del MOP (Chile), sobre stack .NET Core 8 (C#) + MVC procedural + Oracle. Incluye 3 modulos funcionales (Ficha, Lotes, Resolucion/Decreto), 2 buscadores, integracion con sistema SIEX, autenticacion LDAP/AD, auditoria y entrega de codigo fuente + manuales. Plazo maximo 13 semanas repartido en 3 hitos de pago (10-55-35%). Presupuesto pliego 30M CLP con descuento por tramo del Convenio Marco Chilecompra 2239-19-LR23 aplicable sobre el valor base.

## Totales estimados por KLG

| Concepto | Bajo | Alto | Compromiso al partner |
|---|---|---|---|
| Horas hombre | 892 | 1462 | 892 |
| Horas con IA | 631 | 1038 | — |
| USD KLG al partner | $17840.00 | $29240.00 | — |
| Costo interno estimado | $11596.00 | $19006.00 | — |
| Monto en CLP (a TC oficial 946) | 16880921.60 | 27668057.60 | — |



## Vigencia

- Meses de desarrollo: **3**


## Ahorro por IA (tareas agilizables)

- **Kickoff, levantamiento y setup / Kickoff, definicion de herramientas de versionamiento MOP, acceso VPN y ambientes**: 10.0% agilizable — Actas y documentos formales acelerables con IA; coordinacion humana no.
- **Kickoff, levantamiento y setup / Levantamiento tecnico: analisis del modelo SAFI existente, WS de SIEX y arquitectura MVC 3-capas**: 15.0% agilizable — IA ayuda a resumir docs; entendimiento del legacy requiere trabajo humano.
- **Kickoff, levantamiento y setup / Setup del solution .NET Core 8, estructura MVC (Presentacion/Negocio/Datos), CI local, plantillas base**: 45.0% agilizable — Scaffolding y templates aceleran mucho con IA.
- **Integracion con SIEX / Analisis y consumo de WS SIEX: expedientes, resoluciones, lotes, tasaciones, propietarios**: 20.0% agilizable — Documentacion de SIEX potencialmente pobre; interoperabilidad con sistema legacy MOP no es totalmente predecible.
- **Integracion con SIEX / Capa de servicios/proxy SIEX + cache/validaciones + manejo de errores y reintentos**: 30.0% agilizable — Patron cliente REST estandar, boilerplate acelerable.
- **Modulo Ingreso Ficha de Expropiacion / Backend: entidad Ficha, packages Oracle, endpoints CRUD + validaciones de negocio**: 30.0% agilizable — CRUD con validaciones sobre patron conocido; reglas de perfilamiento requieren logica manual.
- **Modulo Ingreso Ficha de Expropiacion / Frontend: formulario Ficha con selectores por perfil, buscador de expediente, botones Grabar**: 40.0% agilizable — HTML5 + Bootstrap + JS: componentes de formulario aceleran con IA.
- **Modulo Ingreso Ficha de Expropiacion / Buscador de resolucion por N con aproximacion y grilla desplegable de lotes**: 30.0% agilizable — Grilla + integracion SIEX; parte custom por reglas.
- **Modulo Ingreso Lotes de Expropiacion / Backend: entidad Lote, integracion SIEX para tasacion/propietario/rol SII, calculo monto vigente**: 30.0% agilizable — CRUD sobre modelo definido; reglas de calculo requieren validacion.
- **Modulo Ingreso Lotes de Expropiacion / Frontend: grilla de seleccion de lotes por resolucion, edicion y eliminacion con recalculo monto**: 40.0% agilizable — Grilla interactiva Bootstrap + JS estandar.
- **Modulo Crear Contrato de Expropiacion / Backend: entidad Contrato, generacion N contrato, estados (Adjudicado), reglas de negocio y persistencia**: 20.0% agilizable — Logica de negocio especifica del proceso de expropiaciones.
- **Modulo Crear Contrato de Expropiacion / Redireccion a Programacion + creacion de Compromiso de Fondos (integracion con modulo presupuestario existente SAFI)**: 15.0% agilizable — Depende de la API/interfaz interna de SAFI para programacion; riesgo de acoplamiento con sistema legacy.
- **Modulo Crear Contrato de Expropiacion / Frontend: formulario Contrato (concatenacion de nombre, edicion nombre/descripcion, botones Grabar/Editar/Imprimir/Generar)**: 40.0% agilizable — Formulario estandar con logica de concatenacion.
- **Modulo Resolucion / Decreto de Expropiacion / Backend: entidad Resolucion, busqueda de contratos con compromiso de fondos aprobado, tramitacion**: 20.0% agilizable — Reglas de tramitacion y validaciones de fechas requieren logica cuidadosa.
- **Modulo Resolucion / Decreto de Expropiacion / Frontend: formulario Resolucion (cabecera, seleccion multiple contratos, grilla lotes, fecha tramite)**: 35.0% agilizable — Formulario complejo con multiples grillas anidadas.
- **Modulo Resolucion / Decreto de Expropiacion / Flujo de tramitacion: cambio de estado Contrato a Resolucion o Decreto Tramitado + habilitacion de generar pagos**: 25.0% agilizable — Transicion de estados sobre patron conocido.
- **Buscadores / Buscador de Fichas de Expropiacion por N de Ficha o Centro de Gestion (con filtros por perfil, paginado, export Excel)**: 45.0% agilizable — Patron CRUD-search estandar acelerable con IA.
- **Buscadores / Buscador de Resoluciones de Expropiacion por N o Situacion (filtros por perfil, paginado, export Excel)**: 45.0% agilizable — Reuso de componentes con el buscador de Fichas.
- **Autenticacion LDAP/AD, sesion y perfilamiento / Integracion con WS de autenticacion MOP (LDAP/Active Directory)**: 25.0% agilizable — Patron LDAP conocido pero WS especifico MOP requiere validacion.
- **Autenticacion LDAP/AD, sesion y perfilamiento / Control de sesion activa en todas las paginas + redireccion a login**: 40.0% agilizable — Middleware/filtro estandar en MVC.
- **Autenticacion LDAP/AD, sesion y perfilamiento / Perfilamiento: validacion por pagina, filtros por perfil en selectores (servicio, centro, subcentro de gestion)**: 30.0% agilizable — Logica transversal aplicada en cada modulo.
- **Auditoria y monitoreo / Modulo transversal de auditoria: creacion, modificacion, cambio de estado, eliminacion de documentos (usuario, fecha, hora, tipo)**: 35.0% agilizable — Interceptor/aspecto o triggers Oracle; boilerplate.
- **Base de datos Oracle: modelo, packages y scripts / Diseno y modificaciones al modelo de datos SAFI existente (tablas nuevas + intervenidas con PK/FK/indices)**: 20.0% agilizable — Analisis del legacy y aprobacion de Contraparte Tecnica no es agilizable.
- **Base de datos Oracle: modelo, packages y scripts / Packages Oracle con procedures/funciones por modulo (optimizados <5s por consulta)**: 30.0% agilizable — IA ayuda con boilerplate PL/SQL pero optimizacion es humana.
- **Base de datos Oracle: modelo, packages y scripts / Scripts de migracion, diccionario de BD (tablas y columnas nuevas o intervenidas) + incremento por transferencia codigo fuente**: 50.0% agilizable — Documentacion tecnica IA-agilizable; ademas se aumenta 10-15% por transferencia de codigo fuente.
- **QA, plan de pruebas y correccion de defectos / Plan de pruebas por modulo con matriz de requerimientos (entregable por hito)**: 40.0% agilizable — Documento estructurado, IA ayuda a generar plantillas.
- **QA, plan de pruebas y correccion de defectos / Ejecucion de pruebas funcionales por hito (buscadores, ficha, lotes, resolucion) y validacion con Contraparte Tecnica**: 5.0% agilizable — Validacion humana no acelerable.
- **QA, plan de pruebas y correccion de defectos / Correccion de defectos (5 dias habiles maximo por politica de multas)**: 25.0% agilizable — Bugfix estandar.
- **QA, plan de pruebas y correccion de defectos / Analisis con herramienta de ciberseguridad y correccion para pasar minimo nivel de riesgo**: 20.0% agilizable — Correcciones tipo SAST pueden requerir refactor manual.
- **Documentacion y transferencia (codigo fuente + IP) / Manual de Instalacion (aumentado 10-15% por transferencia codigo fuente)**: 55.0% agilizable — Documentacion tecnica altamente IA-agilizable.
- **Documentacion y transferencia (codigo fuente + IP) / Manual de Usuario con capturas y flujos**: 45.0% agilizable — Redaccion estructurada acelera con IA.
- **Documentacion y transferencia (codigo fuente + IP) / Manual de Sistema (arquitectura, capas, integraciones, BD) - aumentado por transferencia**: 50.0% agilizable — Documento tecnico IA-agilizable; incremento por handover formal al MOP.
- **Documentacion y transferencia (codigo fuente + IP) / Presentaciones de uso del sistema (capacitacion) - handover al equipo MOP**: 40.0% agilizable — Slides + demo; incluye sesion presencial/remota con equipo tecnico MOP.
- **Despliegues, entregas semanales y hitos / Despliegue en Desarrollo/Pruebas/Produccion (3 ambientes MOP) con documentacion asociada**: 30.0% agilizable — Scripts de despliegue reutilizables.
- **Despliegues, entregas semanales y hitos / Entrega semanal de avance (viernes) con archivo de detalle de la solucion**: 40.0% agilizable — Empaquetado + release notes automatizables.
- **Despliegues, entregas semanales y hitos / Preparacion y validacion de los 3 hitos formales (Buscadores / Ficha+Lotes / Resolucion+Docs)**: 15.0% agilizable — Coordinacion humana.
- **PM, reuniones y coordinacion (13 semanas) / Reuniones semanales de seguimiento + actas (obligatorias por politica de multas)**: 30.0% agilizable — Actas y minutas IA-agilizables; coordinacion humana.
- **PM, reuniones y coordinacion (13 semanas) / Gestion de riesgos, cambios y coordinacion con Contraparte Tecnica MOP**: 15.0% agilizable — Trabajo de gestion humana.


Reduccion total estimada: **261h** (bajo) / **424h** (alto).

## Sugerencias de precio al partner

Rangos en USD sobre el precio base KLG:

| Margen | USD bajo | USD alto |
|---|---|---|
| +15% | $20516.00 | $33626.00 |
| +20% | $21408.00 | $35088.00 |
| +25% | $22300.00 | $36550.00 |


## Analisis competitivo del precio del pliego

**Modelo:** aplicamos la formula del partner (ratio fijo sobre lo que le paga a KLG). Del techo del pliego se descuentan KLG (horas promedio × rate × TC), impuestos e importe del partner. Lo que sobra es el **margen competitivo** — cuanto podemos bajar el precio de la oferta y seguir cerrando los numeros con la formula pactada.

**Horas KLG (promedio):** 1177 h ≡ **22274489.60 CLP** al rate KLG × TC vigente.

| Concepto | Valor (CLP) | % del total |
|---|---:|---:|
| Total de la licitacion | 30000000.00 | 100.0% |
| — KLG (horas promedio × rate) | 22274489.60 | 74.2% |
| — Impuestos (20% del total) | 6000000.00 | 20.0% |
| — Partner (42.9% de KLG) | 9546846.24 | 31.8% |
| = **Suma comprometida** | **37821335.84** | **126.1%** |
| = **Margen competitivo** | **-7821335.84** | **-26.1%** |

Sin margen competitivo: la suma KLG + impuestos + partner (126.1%) supera el 100% del techo del pliego. Descartar u obtener descuento del partner.

_TC USD → CLP: 946.2400._



## Viabilidad

- **Numerica (rate vs costo):** viable
- **Cualitativa (subagent):** ajustado
  - Razones: Alcance funcional definido y acotado (3 modulos + 2 buscadores + integracion SIEX) con stack tecnologico claro (.NET Core 8 + Oracle + MVC 3-capas). Sin embargo, el presupuesto de 30M CLP menos descuento por tramo del Convenio Marco, en combinacion con el plazo maximo de 13 semanas y el equipo minimo obligatorio (2 devs + DBA + PM), deja un margen operativo estrecho. Adicionalmente la exigencia de personal en territorio nacional chileno y las multas por hito (1% por incumplimiento) elevan el riesgo operativo.
  - Sugerencias: Confirmar tramo UTM aplicable del Convenio Marco 2239-19-LR23 para calcular el precio final antes de comprometer margen. Priorizar equipo con >80% de certificaciones Microsoft para maximizar puntaje tecnico (30% del total). Validar disponibilidad de WS de SIEX y accesos VPN antes de comprometer plazos del Hito 1 (semana 4).
  

## Supuestos (visibles al partner)

- Equipo minimo obligatorio: 2 programadores .NET Core 6+ (uno exclusivo full-time 9-18 hora Chile con rol de lider, otro segun demanda), 1 DBA Oracle y 1 Jefe de Proyecto, todos operando desde territorio nacional chileno.
- Perfiles de programador deben acreditar experiencia minima de 12 meses en los ultimos 4 anos en .NET/C# y contar preferentemente con certificaciones Microsoft (impacta 30% de puntaje tecnico).
- Trabajo remoto habilitado exclusivamente mediante VPN autorizada por MOP previa firma del Anexo N4 Acta de Compromiso VPN; solo desde territorio nacional chileno.
- Se dispondra en el Kick-Off de acceso a las herramientas de versionamiento provistas por MOP y a los WS de LDAP/AD y SIEX; los NuGets/librerias externas requieren aprobacion previa de Contraparte Tecnica.
- Se entrega codigo fuente + IP + manuales completos al finalizar el proyecto (transferencia total al MOP).
- El precio ofertado es Valor Base con IVA incluido; el Valor Final al cliente se calcula aplicando el descuento adjudicado por tramo del Convenio Marco 2239-19-LR23.
- 3 hitos de pago: 10% (semana 4, Buscadores), 55% (semana 10, Ficha + Lotes), 35% (semana 13, Resolucion + Documentacion final).


## Supuestos internos KLG (no compartidos)

- Presupuesto pliego 30M CLP (~USD 31.700 al FX del contexto) menos descuento por tramo Convenio Marco resulta un techo ajustado para 3 meses con equipo minimo exigido.
- El puntaje tecnico premia certificaciones Microsoft en programadores (>80% certificados = 100 pts); planificar el equipo priorizando perfiles certificados aumenta chance de adjudicacion vs bajar precio.
- El pliego permite trabajo remoto desde territorio chileno; nuestra estructura de costos asume desarrolladores no presenciales salvo hitos puntuales de handover.
- Documentacion final (Manuales, Presentaciones) incluye incremento del 12-15% por exigencia de transferencia completa de codigo fuente + IP + capacitacion.


## Riesgos (visibles al partner)

- Plazo maximo agresivo (13 semanas calendario) para 3 modulos + 2 buscadores + integracion SIEX + documentacion completa; margen de holgura escaso.
- Integracion con SIEX depende de disponibilidad y calidad de documentacion de los WS del sistema fuente; retrasos en definicion de interoperabilidad pueden impactar los hitos 1 y 2.
- Modificaciones al modelo de datos existente requieren aprobacion previa de la Contraparte Tecnica; ciclo de aprobacion puede introducir demoras.
- Analisis de ciberseguridad automatizado bloqueante para aceptacion del codigo; hallazgos criticos pueden requerir refactor no anticipado.
- Multas del 1% por hito por atrasos en actas, correcciones, cambios de equipo o entregas incumplidas (>75% de tareas aprobadas requeridas por hito).
- Reemplazos de personal por inasistencia superior a 5 dias habiles son obligatorios; disponibilidad de reemplazos con perfil equivalente en el mercado chileno es un riesgo operativo.


## Riesgos internos KLG (no compartidos)

- Modelo SAFI legacy no accesible antes de la adjudicacion; la fase de levantamiento tecnico (24-40h) podria sub-estimar deuda tecnica del sistema existente.
- Restriccion 'territorio nacional chileno' para programadores y DBA limita capacidad de reasignar recursos regionales KLG; costo de oportunidad si se necesitan reemplazos.
- Convenio Marco 2239-19-LR23 aplica descuento sobre valor base - el precio efectivo cobrado es menor al monto del pliego. Ajustar oferta considerando tramo esperado.
- Bajo margen previsible por presupuesto ajustado + descuento CM; validar si el margen minimo 25% es alcanzable antes de comprometer.
- Multas acumulables por hito (1% por incumplimiento en actas, correcciones, entregas, cambios de equipo) pueden erosionar rentabilidad si el partner no gestiona operativamente el proyecto.


## Transferencia de codigo fuente / IP

> El contrato exige transferencia de código fuente y propiedad intelectual al cliente al finalizar.
>
> **Impacto en estimacion:** mayor esfuerzo de documentacion tecnica, handover formal y capacitacion (~+10-15% en modulos de documentacion y capacitacion).
