# Estimacion interna KLG — sps-chile

**Fecha:** 2026-10-13
**Modelo comercial detectado:** proyecto
**Moneda original de la licitacion:** CLP
**Tipo de cambio usado:** 2026-10-13

> ⚠ **SANITY CHECK PRESUPUESTO FALLADO**
>
> Suma comprometida (76926353.36 CLP, 124.1%) supera el techo del pliego (62000000.00). La formula no cierra — KLG + impuestos + partner (a ratio configurado) excede lo disponible.

## Resumen ejecutivo

Adecuacion de 5 sistemas institucionales de la Subsecretaria de Prevision Social (SIGEDOC, NUWAC, Formulario Bases EPS, Aula Previsional, PYR) a las obligaciones de la Ley 21.719 sobre proteccion de datos personales, en concordancia con la Ley 21.180. Es un proyecto de cumplimiento regulatorio con 4 etapas en 18 semanas (diagnostico, diseno, implementacion, pruebas/cierre), pago por hitos 40-30-30. No es greenfield: predomina analisis normativo, diseno de controles, actualizacion de formularios y cifrado selectivo sobre bases heterogeneas (SQL Server, MySQL, PostgreSQL). Transferencia obligatoria de codigo fuente, scripts y configuraciones a la SPS.

## Totales estimados por KLG

| Concepto | Bajo | Alto | Compromiso al partner |
|---|---|---|---|
| Horas hombre | 1772 | 2872 | 1772 |
| Horas con IA | 1209 | 1962 | — |
| USD KLG al partner | $35440.00 | $57440.00 | — |
| Costo interno estimado | $23036.00 | $37336.00 | — |
| Monto en CLP (a TC oficial 973) | 34468944.00 | 55866144.00 | — |



## Vigencia

- Meses de desarrollo: **4**


## Ahorro por IA (tareas agilizables)

- **E1 - Diagnostico, inventario y registro de actividades / Levantamiento del inventario de tratamientos de datos personales en los 5 activos (SIGEDOC, NUWAC, Form EPS, Aula Previsional, PYR): entrevistas con responsables funcionales/tecnicos, catastro de campos, categorias de datos, deteccion de datos sensibles/menores**: 25.0% agilizable — IA ayuda a estructurar entrevistas y consolidar hallazgos, pero el levantamiento requiere interaccion humana con contrapartes de la SPS.
- **E1 - Diagnostico, inventario y registro de actividades / Construccion del registro de actividades de tratamiento: finalidad, norma legal habilitante art.21/20, categorias de titulares, destinatarios, plazos y transferencias internacionales**: 40.0% agilizable — IA acelera la redaccion normativa y el mapeo articulo-tratamiento a partir del inventario crudo.
- **E1 - Diagnostico, inventario y registro de actividades / Analisis normativo detallado del regimen del Titulo IV (art. 20, 21, 22, 23) aplicable a organo publico y mapeo de obligaciones por activo**: 30.0% agilizable — IA ayuda a cruzar articulos y jurisprudencia, pero el especialista debe validar criterios y causales.
- **E1 - Diagnostico, inventario y registro de actividades / Diagnostico de brechas por activo frente a obligaciones del art. 21, priorizado por nivel de riesgo con plan de cierre y estimacion de esfuerzo**: 30.0% agilizable — IA asiste en matrices de brechas y clasificacion de riesgo; validacion y priorizacion humana.
- **E1 - Diagnostico, inventario y registro de actividades / Catastro de convenios vigentes de cesion/transferencia de datos personales y revision de duplicacion de datos entre los 5 activos (deber de coordinacion art.21 + Ley 21.180)**: 20.0% agilizable — Analisis mayormente humano con revision documental.
- **E1 - Diagnostico, inventario y registro de actividades / Elaboracion y presentacion del entregable E1 (semana 4): consolidacion, documentacion formal, ingreso Oficina de Partes y revision con Contraparte Tecnica**: 40.0% agilizable — IA acelera redaccion y formato institucional del entregable.
- **E2 - Diseno de la solucion de adecuacion / Especificacion detallada de cambios por activo: configuracion, codigo, esquema BD y migraciones, con criterio de aceptacion por cambio (5 activos)**: 40.0% agilizable — IA acelera plantillas de especificacion tecnica por tipo de cambio.
- **E2 - Diseno de la solucion de adecuacion / Redaccion de los avisos de privacidad para los 5 activos sobre base legal habilitante y clausulas de consentimiento solo para art.22 (cesion a privados)**: 50.0% agilizable — IA genera borradores juridicos y variantes por contexto; revision humana del especialista.
- **E2 - Diseno de la solucion de adecuacion / Diseno funcional del mecanismo de derechos art. 23: enrutamiento al jefe superior, acuse de recibo, control de plazos art.11, catalogo de causales de denegacion**: 30.0% agilizable — IA ayuda con casos de uso y wireframes; validacion humana de flujo legal.
- **E2 - Diseno de la solucion de adecuacion / Diseno de formularios y flujos revisados para evitar re-pedir datos ya en poder de la SPS (coordinacion inter-sistemas segun E1)**: 35.0% agilizable — IA mapea campos duplicados entre sistemas y sugiere ajustes.
- **E2 - Diseno de la solucion de adecuacion / Tabla de retencion por finalidad con plazos de conservacion por categoria/activo, armonizando con conservacion documental de SIGEDOC (Ley 21.180)**: 30.0% agilizable — IA acelera consolidacion normativa.
- **E2 - Diseno de la solucion de adecuacion / Plan de implementacion priorizado, definicion de ambientes dev/QA/prod y entregable E2 formalizado (semana 7)**: 35.0% agilizable — Formato institucional del entregable asistido por IA.
- **E3 - Implementacion en los 5 activos / Minimizacion de campos + aviso de privacidad visible en los 5 activos (SIGEDOC, NUWAC, Form EPS, Aula Previsional, PYR): ajustes en frontend y validaciones backend**: 45.0% agilizable — Cambios acotados y repetitivos entre activos, IA acelera edicion de forms y textos.
- **E3 - Implementacion en los 5 activos / SIGEDOC (.NET/C# + SQL Server): cifrado en reposo (TDE), cifrado de columnas sensibles, enmascaramiento dinamico, auditoria de consultas**: 25.0% agilizable — Configuracion especifica de edicion SQL Server + revisiones de impacto, trabajo humano predominante.
- **E3 - Implementacion en los 5 activos / NUWAC + Formulario Bases EPS (PHP + MySQL): cifrado InnoDB o volumen, cifrado a nivel aplicacion para sensibles, vistas restringidas, bitacora de auditoria**: 30.0% agilizable — Patrones replicables entre los 2 activos PHP; IA acelera scaffolding de gestion de llaves.
- **E3 - Implementacion en los 5 activos / Aula Previsional (PHP 8.1 + PostgreSQL): cifrado en reposo, cifrado columnar para sensibles, control de acceso por rol, auditoria**: 25.0% agilizable — Riesgo: el core puede ser software de terceros con restricciones de licencia (TDR 4.1).
- **E3 - Implementacion en los 5 activos / PYR (stack por declarar): cifrado de campo sensible y financiero, control de acceso con segregacion estricta, auditoria de toda consulta por categorias especiales**: 20.0% agilizable — Alcance depende de declaracion de la SPS (software propio vs. tercero). Mayor incertidumbre.
- **E3 - Implementacion en los 5 activos / Control de acceso RBAC + registro de auditoria estandarizado en los 5 activos (consolidacion y configuracion de perfiles)**: 35.0% agilizable — Scaffolding de roles agilizable; configuracion por activo humana.
- **E3 - Implementacion en los 5 activos / Politicas de retencion y eliminacion automatizadas conforme a tabla aprobada en E2 + tratamiento del historial almacenado (seudonimizacion/cifrado/depuracion con aprobacion escrita)**: 25.0% agilizable — Analisis de datos historicos reales requiere intervencion humana para evitar errores irreversibles.
- **E3 - Implementacion en los 5 activos / Mecanismo de ejercicio de derechos operativo (frontend ciudadano + backoffice SPS): ingreso de solicitud, enrutamiento, tracking de plazos art.11, catalogo de causales de denegacion, alertas de vencimiento**: 40.0% agilizable — CRUD + flujo acelerable con IA sobre contratos API ya definidos en E2.
- **E3 - Implementacion en los 5 activos / Procedimiento de reporte de vulneraciones art. 14 sexies: registro, workflow interno de notificacion, plantillas de reporte a la Agencia y a titulares**: 40.0% agilizable — Formulario + flujo acotado.
- **E3 - Implementacion en los 5 activos / Mecanismo de publicacion mensual de convenios de cesion en sitio institucional (art. 22 inciso final): normalizacion de formato y automatizacion**: 45.0% agilizable — CRUD + publicacion web estandar.
- **E3 - Implementacion en los 5 activos / Scripts DDL/DML versionados y reversibles con respaldo y plan de reversion por cada intervencion productiva en los 5 motores (SQL Server, MySQL x2, PostgreSQL, PYR TBD)**: 40.0% agilizable — Generacion de scripts versionados y rollback asistida por IA sobre esquemas conocidos.
- **E4 - Pruebas, documentacion y entrega de codigo / Pruebas funcionales + regresion sobre los 5 activos: casos de prueba, ejecucion y evidencia**: 25.0% agilizable — IA genera casos candidatos pero ejecucion/validacion es humana.
- **E4 - Pruebas, documentacion y entrega de codigo / Pruebas de derechos del titular end-to-end (acceso, rectificacion, oposicion, supresion, bloqueo temporal) con casos de denegacion fundada**: 30.0% agilizable — Simulacion de flujos acotados por contrato definido.
- **E4 - Pruebas, documentacion y entrega de codigo / Pruebas de seguridad: analisis de vulnerabilidades CVSS v3.1 sobre componentes intervenidos + verificacion de cifrado efectivo y control de acceso por rol**: 20.0% agilizable — Herramientas automatizadas + revision humana; sin pentest completo.
- **E4 - Pruebas, documentacion y entrega de codigo / Remediacion de hallazgos criticos/altos + reverificacion dentro de 10 dias habiles**: 25.0% agilizable — Fixes puntuales variables en complejidad.
- **E4 - Pruebas, documentacion y entrega de codigo / Simulacion de vulneracion + ejecucion del procedimiento de reporte art. 14 sexies con evidencia**: 20.0% agilizable — Ejercicio controlado.
- **E4 - Pruebas, documentacion y entrega de codigo / Informe de pruebas + matriz de trazabilidad (requisito-cambio-caso-resultado) + informe de hallazgos y remediacion**: 50.0% agilizable — Documentacion formal fuertemente agilizable con IA.
- **E4 - Pruebas, documentacion y entrega de codigo / Documentacion tecnica final: registro de actividades actualizado, politicas y procedimientos, documentacion arquitectural de cambios en los 5 activos (incremento 15% por obligacion de transferencia de codigo fuente a la SPS)**: 55.0% agilizable — La documentacion tecnica es alta en volumen por el handover formal al Estado.
- **E4 - Pruebas, documentacion y entrega de codigo / Preparacion de entrega formal de codigo fuente, scripts, configuraciones y credenciales devueltas (seccion 19 del TDR): repositorio, versionado, acta**: 30.0% agilizable — Automatizable parcialmente.
- **E4 - Pruebas, documentacion y entrega de codigo / Plan de verificacion posterior para uso de la SPS tras el cierre (revision periodica, responsables, indicadores)**: 45.0% agilizable — Plantilla + revision humana.
- **E5 - Capacitacion, traspaso y cierre / Preparacion de material de capacitacion en formato editable (operacion del mecanismo de derechos + procedimiento de reporte de vulneraciones)**: 50.0% agilizable — IA acelera redaccion y slides.
- **E5 - Capacitacion, traspaso y cierre / Capacitacion sesion funcional por videoconferencia (hasta 25 usuarios SPS, minimo 3h) + lista de asistencia**: 5.0% agilizable — Sesion sincronica humana.
- **E5 - Capacitacion, traspaso y cierre / Capacitacion sesion tecnica por videoconferencia (hasta 5 profesionales DTI, minimo 3h) + lista de asistencia**: 5.0% agilizable — Sesion sincronica humana.
- **E5 - Capacitacion, traspaso y cierre / Traspaso operativo + acompanamiento durante la ultima semana (incremento ~15% por obligacion de transferencia de codigo fuente)**: 15.0% agilizable — Sesiones de traspaso mayormente humanas.
- **E5 - Capacitacion, traspaso y cierre / Elaboracion y suscripcion del acta de cierre (entregables conformes, credenciales devueltas, destino de datos, inicio de garantia tecnica)**: 40.0% agilizable — Plantilla + firma.
- **Gestion, coordinacion y gobernanza (transversal 18 semanas) / Jefatura de proyecto: planificacion, Gantt, reuniones con Contraparte Tecnica, control de hitos, gestion de riesgos (18 semanas)**: 15.0% agilizable — IA ayuda con minutas e informes; coordinacion humana.
- **Gestion, coordinacion y gobernanza (transversal 18 semanas) / Suscripcion y gestion de acuerdo de tratamiento de datos (art. 15 bis), convenio de confidencialidad y matriz de responsabilidades responsable-encargado**: 25.0% agilizable — Clausulado juridico base reutilizable.
- **Gestion, coordinacion y gobernanza (transversal 18 semanas) / Adhesion a Politica de Ciberseguridad Res. Ex. 614/2025 + declaracion de herramientas, metodologias y componentes preexistentes**: 30.0% agilizable — Documentacion formal.


Reduccion total estimada: **563h** (bajo) / **910h** (alto).

## Sugerencias de precio al partner

Rangos en USD sobre el precio base KLG:

| Margen | USD bajo | USD alto |
|---|---|---|
| +15% | $40756.00 | $66056.00 |
| +20% | $42528.00 | $68928.00 |
| +25% | $44300.00 | $71800.00 |


## Analisis competitivo del precio del pliego

**Modelo:** aplicamos la formula del partner (ratio fijo sobre lo que le paga a KLG). Del techo del pliego se descuentan KLG (horas promedio × rate × TC), impuestos e importe del partner. Lo que sobra es el **margen competitivo** — cuanto podemos bajar el precio de la oferta y seguir cerrando los numeros con la formula pactada.

**Horas KLG (promedio):** 2322 h ≡ **45167544.00 CLP** al rate KLG × TC vigente.

| Concepto | Valor (CLP) | % del total |
|---|---:|---:|
| Total de la licitacion | 62000000.00 | 100.0% |
| — KLG (horas promedio × rate) | 45167544.00 | 72.9% |
| — Impuestos (20% del total) | 12400000.00 | 20.0% |
| — Partner (42.9% de KLG) | 19358809.36 | 31.2% |
| = **Suma comprometida** | **76926353.36** | **124.1%** |
| = **Margen competitivo** | **-14926353.36** | **-24.1%** |

Sin margen competitivo: la suma KLG + impuestos + partner (124.1%) supera el 100% del techo del pliego. Descartar u obtener descuento del partner.

_TC USD → CLP: 972.6000._



## Analisis competitivo — Escenario SDD (Specification-Driven Development)

**Metodo:** aplicamos el metodo SDD KLG (ver `catalogo/sdd-klg.md`): SDDs formales por dominio → codigo generado + verificado desde spec → docs son los SDDs mismos. La reduccion se aplica **tarea por tarea** en base al campo `sdd_reduccion_pct` que el estimador asigna, condicionado por bloqueantes del pliego.

**Estado de viabilidad SDD:** `restringido` (factor de ahorro aplicable: **90%**)

**Bloqueantes detectados en el pliego:**
- B5: confidencialidad estricta extendida a informacion institucional, tecnica, operativa, documental, infraestructura, sistemas, configuraciones, credenciales, vulnerabilidades, informes, registros y documentacion institucional - incluye specs y codigo (fuente: TDR seccion 18 Confidencialidad)
- B5: proveedor actua como Encargado de tratamiento art. 15 bis, solo segun instrucciones escritas de la SPS, prohibicion de usar datos para fines propios ni comunicarlos a terceros (fuente: TDR seccion 16)
- B4: metodologia secuencial por 4 etapas con entregables formales (E1-E5) sujetos a Contraparte Tecnica, con cronograma rigido y plazos de subsanacion acotados (fuente: TDR secciones 4.3, 8 y 9)
- B3: entregables formales con criterios de aceptacion estrictos ingresados por Oficina de Partes (fuente: TDR seccion 8)


### Comparativa Tradicional vs SDD

| Concepto | Tradicional | SDD | Ahorro |
|---|---:|---:|---:|
| Horas KLG (promedio) | 2322 h | 1717 h | **-605 h (26.1%)** |
| KLG en CLP | 45167544.00 | 33390719.64 | -11776824.36 |
| Suma comprometida | 76926353.36 (124.1%) | 60101982.08 (96.9%) | — |
| **Margen competitivo** | **-14926353.36 (-24.1%)** | **1898017.92 (3.1%)** | — |

### Descomposicion del escenario SDD

| Concepto | Valor (CLP) | % del total |
|---|---:|---:|
| Total de la licitacion | 62000000.00 | 100.0% |
| — KLG SDD (horas reducidas × rate) | 33390719.64 | 53.9% |
| — Impuestos (20% del total) | 12400000.00 | 20.0% |
| — Partner (42.9% de KLG SDD) | 14311262.44 | 23.1% |
| = **Suma comprometida SDD** | **60101982.08** | **96.9%** |
| = **Margen competitivo SDD** | **1898017.92** | **3.1%** |

Escenario SDD con margen minimo (3.1%). Cierra apenas — cualquier oferta competitiva similar te saca de la ecuacion.

### Semaforo doble

- **Tradicional:** -24.1% margen — no viable
- **SDD:** 3.1% margen — minimo

_Nota del estimador sobre SDD:_ SDD viable pero restringido: la confidencialidad extendida a codigo, specs e informacion institucional (TDR secciones 16 y 18) obliga a usar IA auto-hospedada o local para componentes sensibles, lo que modera las palancas SDD mas fuertes. Como este proyecto es compliance/adecuacion sobre sistemas legacy heterogeneos (no greenfield), el ahorro global esperado se ubica en 15-22% del total tradicional (muy por debajo del 35-45% de un desarrollo greenfield). Las palancas efectivas estan en la documentacion tecnica y entregables formales (SDDs re-formateados a plantilla institucional), la especificacion de cambios en E2 y los CRUDs/flujos del mecanismo de derechos y publicacion de convenios. En las adecuaciones de cifrado sobre bases legacy, el tratamiento del historial y las pruebas de seguridad, el ahorro es marginal.



## Viabilidad

- **Numerica (rate vs costo):** viable
- **Cualitativa (subagent):** viable
  - Razones: Proyecto de compliance regulatorio con alcance acotado y bien definido (el TDR excluye explicitamente portabilidad, EIPD y pentest). Presupuesto CLP 62M bruto es coherente con un equipo pequeno de 4 perfiles durante 18 semanas en modalidad remota. KLG tiene expertise en los stacks (.NET/SQL Server, PHP/MySQL, PHP/PostgreSQL). No hay presencialidad obligatoria (capacitacion por videoconferencia confirmada). Transferencia de codigo fuente al Estado esta prevista y acotada. Principal riesgo: escasez de perfiles con certificacion vigente en seguridad y experiencia en Titulo IV, mitigable con alianza puntual.
  - Sugerencias: Negociar con el partner que el especialista en proteccion de datos (perfil juridico) sea contratado como alianza externa facturable sobre el proyecto. Fijar en E1 limite claro de alcance de PYR y Aula Previsional condicionado a la declaracion de stack de la SPS. Verificar oportunidad de ampliacion hasta 30% para mantencion post-vigencia.
  

## Supuestos (visibles al partner)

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


## Supuestos internos KLG (no compartidos)

- Rate KLG al partner USD 20/h; costo interno USD 13/h. Presupuesto fijo CLP 62.000.000 = ~USD 63.750 al tipo de cambio del contexto.
- Convenio Marco 2239-19-LR23 exige descuento por tramo UTM: el precio final al cliente ya viene con descuento, afecta el margen disponible para KLG y partner.
- KLG opera 100% remoto desde Argentina; la licitacion no exige presencialidad (confirmado: capacitacion por videoconferencia, Oficina de Partes administrativa por correo). Compatible.
- El modelo SDD se usa pero con confidencialidad reforzada: no se envian specs, codigo ni datos reales a modelos externos. Se trabaja con IA local o auto-hospedada para los componentes sensibles.
- La facturacion se emite recien tras recepcion conforme; el flujo de caja esta diferido en 3 cuotas (semanas 7, 14 y 18 + tiempos administrativos de SPS). Riesgo de capital de trabajo.
- Monto bruto CLP 62M incluye IVA 19% chileno (no 21% argentino); el neto efectivo es ~CLP 52.1M.
- Participamos como subcontratista del partner adjudicado en el Convenio Marco; UTP no se puede modificar durante ejecucion.


## Riesgos (visibles al partner)

- PYR tiene stack 'por declarar': incertidumbre sobre tecnologia y licencia que condiciona el esfuerzo real de la Etapa 3. Mitigacion: E1 fija el alcance definitivo del activo.
- Si Aula Previsional opera sobre software de terceros, el alcance se restringe a configuracion y extensiones permitidas por la licencia; algunos controles pueden requerir workarounds equivalentes.
- Equipo minimo obligatorio con experiencia certificable: Especialista en proteccion de datos con 3+ anios y conocimiento del Titulo IV, Especialista en seguridad con certificacion vigente verificable en registro publico. Cualquier reemplazo requiere aprobacion expresa de la SPS.
- Plazo rigido de 18 semanas con hitos de pago 40-30-30: cada entregable sujeto a aceptacion de Contraparte Tecnica en 5 dias habiles + 5 subsanacion + 3 aprobacion. Un segundo rechazo fundado sobre la misma observacion equivale a incumplimiento de hito.
- Garantia de fiel cumplimiento del 5% del precio neto, vigencia 60 dias habiles posteriores al plazo de termino.
- Prohibicion de datos personales reales en dev/QA/capacitacion: toda la data de prueba debe ser anonimizada/seudonimizada, costo operativo adicional.
- Notificacion de vulneracion al cliente dentro de las 24 horas de tomar conocimiento (art. 14 sexies via SPS).


## Riesgos internos KLG (no compartidos)

- Precio total fijo contra licitacion con 4 perfiles obligatorios y experiencia certificable: cualquier re-asignacion o reemplazo del equipo durante los 4 meses requiere aprobacion expresa de la SPS (seccion 17), reduce flexibilidad interna.
- Factura solo tras recepcion conforme y certificado de obligaciones laborales/previsionales de la Direccion del Trabajo: pagos pueden demorarse mas que las semanas 7/14/18.
- Garantia de fiel cumplimiento 5% + vigencia 60 dias habiles post-termino: KLG/partner debe inmovilizar instrumento financiero.
- El TDR excluye explicitamente portabilidad, EIPD formal y pentest completo; cualquier intento del cliente de ampliarlos durante ejecucion es scope creep.
- Especialista en proteccion de datos y Especialista en seguridad con certificacion vigente: perfiles escasos en el pool KLG, posible necesidad de contratacion externa o alianza con un abogado.
- El servicio se puede aumentar hasta 30% del total adjudicado por resolucion del cliente: oportunidad adicional, pero no comprometida.
- El Boletin 18.623-07 (postergacion de vigencia al 2026-12-01) introduce incertidumbre regulatoria: si se aprueba, parte del incentivo del cliente para cumplir hitos se diluye y puede generar pedidos de renegociacion.


## Transferencia de codigo fuente / IP

> El contrato exige transferencia de código fuente y propiedad intelectual al cliente al finalizar.
>
> **Impacto en estimacion:** mayor esfuerzo de documentacion tecnica, handover formal y capacitacion (~+10-15% en modulos de documentacion y capacitacion).
