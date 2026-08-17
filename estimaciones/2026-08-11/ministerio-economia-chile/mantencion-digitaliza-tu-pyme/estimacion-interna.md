# Estimacion interna KLG — ministerio-economia-chile

**Fecha:** 2026-08-11
**Modelo comercial detectado:** proyecto
**Moneda original de la licitacion:** UF
**Tipo de cambio usado:** 2026-08-11

> ⚠ **SANITY CHECK PRESUPUESTO FALLADO**
>
> Suma comprometida (1233.14 UF, 253.2%) supera el techo del pliego (487.00). La formula no cierra — KLG + impuestos + partner (a ratio configurado) excede lo disponible.

## Resumen ejecutivo

Mantencion evolutiva de la plataforma Chequeo Digital / Digitaliza tu Pyme del Ministerio de Economia de Chile. Contrato bajo Convenio Marco Chilecompra 2239-19-LR23 por 487 UF impuestos incluidos, 16 semanas de ejecucion en 4 etapas (levantamiento, backend/datos/integraciones, frontend/reporteria, validacion y paso a produccion), con 3 informes y pagos 30/40/30. Exige equipo minimo de 5 profesionales (JP Sr, UX/UI, Lider tecnico/Arquitecto, 2 Full Stack) y traspaso completo de codigo, repositorios y credenciales.

## Totales estimados por KLG

| Concepto | Bajo | Alto | Compromiso al partner |
|---|---|---|---|
| Horas hombre | 1376 | 2168 | 1376 |
| Horas con IA | 998 | 1574 | — |
| USD KLG al partner | $27520.00 | $43360.00 | — |
| Costo interno estimado | $17888.00 | $28184.00 | — |
| Monto en UF | 617.34 | 972.66 | — |


## Vigencia

- Meses de desarrollo: **4**
- Fecha limite del contrato: **2026-12-31**


## Ahorro por IA (tareas agilizables)

- **Etapa 1 - Levantamiento, analisis funcional y diseno / Kickoff, revision de plataforma vigente (arquitectura, BD, APIs) y relevamiento de integraciones actuales**: 20.0% agilizable — IA acelera lectura de codigo y sintesis de diagramas; el juicio arquitectural sigue humano.
- **Etapa 1 - Levantamiento, analisis funcional y diseno / Analisis funcional, definicion metodologica de subindicadores y algoritmo de madurez con contraparte Minecon**: 15.0% agilizable — Definiciones metodologicas requieren iteracion con Ministerio; IA ayuda a redactar y comparar variantes.
- **Etapa 1 - Levantamiento, analisis funcional y diseno / UX research, definicion de recorridos y maquetas de resultados, recomendaciones y tableros (accesible y responsive)**: 25.0% agilizable — IA agiliza wireframes iniciales y variantes; validacion con usuarios sigue humana.
- **Etapa 1 - Levantamiento, analisis funcional y diseno / Redaccion del Informe I (analisis funcional, diseno tecnico, subindicadores, maquetas, plan de trabajo)**: 45.0% agilizable — Redaccion de informes formales se acelera fuerte con IA.
- **Visualizacion de resultados para empresas usuarias / Pantallas de resultados: madurez global, por dimension, procesos y subindicadores (React/Vue + libreria de graficos)**: 35.0% agilizable — Componentes de dashboard son bien soportados por scaffolding con IA.
- **Visualizacion de resultados para empresas usuarias / Identificacion de fortalezas/brechas y recomendaciones diferenciadas por tamano/rubro/territorio**: 25.0% agilizable — Reglas de negocio: IA propone estructura pero requiere validacion metodologica.
- **Visualizacion de resultados para empresas usuarias / Comparacion con mediciones anteriores y actualizacion del plan de trabajo por empresa**: 30.0% agilizable — Componente clasico de historico con timeline.
- **Visualizacion de resultados para empresas usuarias / Generacion y descarga de informe en PDF (template con branding Minecon, tablas, graficos y recomendaciones)**: 35.0% agilizable — Templates PDF (Puppeteer / wkhtmltopdf) son bien resueltos con IA.
- **Integracion y visualizacion de oferta formativa / Conector / sincronizacion con Chile Emprende y otras fuentes definidas por el Ministerio (documentacion no confirmada)**: 15.0% agilizable — APIs de terceros con documentacion incierta requieren descubrimiento manual.
- **Integracion y visualizacion de oferta formativa / Modelo de asociacion oferta formativa a dimensiones, procesos, subindicadores y perfiles de empresa**: 30.0% agilizable — Modelo relacional estandar.
- **Integracion y visualizacion de oferta formativa / UI de listado priorizado de recomendaciones (cursos, talleres, contenidos) con filtros y jerarquizacion**: 40.0% agilizable — Listados con filtros son bien acelerables con IA.
- **Subindicadores, algoritmo de madurez y busqueda personalizada / Actualizacion del algoritmo de calculo de nivel de madurez (encadenamiento, empleo) y resguardo de comparabilidad historica**: 15.0% agilizable — Logica de negocio con impacto historico: baja acelerabilidad.
- **Subindicadores, algoritmo de madurez y busqueda personalizada / Nuevos subindicadores + exploracion personalizada de indicadores por resultados de pregunta**: 20.0% agilizable — Calculo agregado con muchas variantes; IA ayuda con testing.
- **Subindicadores, algoritmo de madurez y busqueda personalizada / Log de indicadores adicionales consultados por el usuario**: 45.0% agilizable — Auditoria simple.
- **Subindicadores, algoritmo de madurez y busqueda personalizada / Documentacion metodologica de subindicadores y diccionario de datos (entrega al Ministerio, transferencia)**: 50.0% agilizable — Redaccion tecnica con IA. Incluye extra por transferencia de codigo/IP.
- **Tableros y accesos diferenciados para agentes publicos / RBAC con perfiles Ministerio, Corfo, Sercotec, Centros de Negocios, Red Fortalece Pyme y otros**: 30.0% agilizable — Patron RBAC bien conocido.
- **Tableros y accesos diferenciados para agentes publicos / Paneles agregados con filtros combinados (region, comuna, rubro, tamano, sexo, institucion derivadora, fecha, nivel)**: 30.0% agilizable — Dashboards con multiples filtros y drill-down.
- **Tableros y accesos diferenciados para agentes publicos / Exportaciones editables (XLSX/CSV) con reglas de anonimizacion y proteccion de datos personales**: 35.0% agilizable — Export estandar + reglas de anonimizacion.
- **Interoperabilidad, trazabilidad y notificaciones / Revision, documentacion y correccion de APIs/servicios/conectores existentes**: 25.0% agilizable — Analisis de codigo existente.
- **Interoperabilidad, trazabilidad y notificaciones / Historial de mediciones por empresa y motor de comparacion inter-mediciones**: 30.0% agilizable — Modelo estandar de historico.
- **Interoperabilidad, trazabilidad y notificaciones / Registro de origen de derivacion e interaccion de empresas con cursos/instrumentos/programas**: 30.0% agilizable — Trazabilidad estandar.
- **Interoperabilidad, trazabilidad y notificaciones / Automatizacion de correos: recordatorios de nuevo chequeo, entrega de resultados, invitaciones y noticias**: 30.0% agilizable — SES/SendGrid con templates.
- **Interoperabilidad, trazabilidad y notificaciones / Preparacion de condiciones tecnicas para interoperabilidad con PISEE 2.0 (diseno + prueba de concepto)**: 10.0% agilizable — Estandar gubernamental especifico chileno; poco material publico.
- **Etapa 4 - Validacion, QA y paso a produccion / Plan de pruebas, fixtures y seed data para ambiente de prueba/modo test**: 30.0% agilizable — Datos sinteticos con IA.
- **Etapa 4 - Validacion, QA y paso a produccion / Pruebas funcionales, responsivas, de reporteria, integraciones, subindicadores, PDF, perfiles y exportaciones**: 15.0% agilizable — QA exploratorio y validacion con usuarios: humano.
- **Etapa 4 - Validacion, QA y paso a produccion / Pruebas de seguridad basicas (autenticacion, RBAC, datos personales, OWASP top 10)**: 20.0% agilizable — Checklist automatizables + revision humana.
- **Etapa 4 - Validacion, QA y paso a produccion / DevOps: preparacion de ambientes (test/prod), pipeline de deploy, monitoreo basico**: 30.0% agilizable — CI/CD estandar.
- **Etapa 4 - Validacion, QA y paso a produccion / Respaldo de informacion historica, migracion de datos y estabilizacion inicial post go-live**: 20.0% agilizable — Migracion requiere validacion cuidadosa.
- **Documentacion, capacitacion y transferencia / Manuales de uso y administracion, diccionario de datos y documentacion tecnica (API, arquitectura, BD) - incluye extra por transferencia de codigo/IP**: 50.0% agilizable — Redaccion tecnica bien acelerable; se ajusto 15% arriba por exigencia de transferencia formal.
- **Documentacion, capacitacion y transferencia / Capacitacion a contraparte tecnica y usuaria del Ministerio (sesiones + material)**: 25.0% agilizable — Material con IA; ejecucion es presencial/remoto sincronico.
- **Documentacion, capacitacion y transferencia / Handover formal: traspaso de codigo, repositorios, configuraciones, credenciales y respaldos**: 20.0% agilizable — Proceso formal exigido; requiere sesiones con equipo tecnico del Ministerio.
- **Documentacion, capacitacion y transferencia / Redaccion del Informe II (version en pruebas) e Informe III (implementacion final)**: 50.0% agilizable — Informes formales acelerables con IA.
- **Gestion de proyecto y coordinacion / Jefatura de proyecto: planificacion, seguimiento de riesgos, control de plazos y relacion operativa con contraparte (16 semanas)**: 15.0% agilizable — Relacion con cliente publico requiere presencia humana; IA ayuda con reportes de estado.
- **Gestion de proyecto y coordinacion / Reuniones semanales de seguimiento + coordinacion con equipos tecnicos y usuarios Minecon + minutas**: 30.0% agilizable — Minutas y summaries acelerables con IA.
- **Gestion de proyecto y coordinacion / Refinamiento y ajuste de scope tras iteracion de informes (una iteracion admitida por entregable)**: 25.0% agilizable — Retrabajos derivados de observaciones.


Reduccion total estimada: **378h** (bajo) / **594h** (alto).

## Sugerencias de precio al partner

Rangos en USD sobre el precio base KLG:

| Margen | USD bajo | USD alto |
|---|---|---|
| +15% | $31648.00 | $49864.00 |
| +20% | $33024.00 | $52032.00 |
| +25% | $34400.00 | $54200.00 |


## Analisis competitivo del precio del pliego

**Modelo:** aplicamos la formula del partner (ratio fijo sobre lo que le paga a KLG). Del techo del pliego se descuentan KLG (horas promedio × rate × TC), impuestos e importe del partner. Lo que sobra es el **margen competitivo** — cuanto podemos bajar el precio de la oferta y seguir cerrando los numeros con la formula pactada.

**Horas KLG (promedio):** 1772 h ≡ **795.00 UF** al rate KLG × TC vigente.

| Concepto | Valor (UF) | % del total |
|---|---:|---:|
| Total de la licitacion | 487.00 | 100.0% |
| — KLG (horas promedio × rate) | 795.00 | 163.2% |
| — Impuestos (20% del total) | 97.40 | 20.0% |
| — Partner (42.9% de KLG) | 340.74 | 70.0% |
| = **Suma comprometida** | **1233.14** | **253.2%** |
| = **Margen competitivo** | **-746.14** | **-153.2%** |

Sin margen competitivo: la suma KLG + impuestos + partner (253.2%) supera el 100% del techo del pliego. Descartar u obtener descuento del partner.

_TC USD → UF: 0.0224._



## Viabilidad

- **Numerica (rate vs costo):** viable
- **Cualitativa (subagent):** no-viable
  - Razones: El presupuesto tope de 487 UF (IVA incluido, con descuento adicional obligatorio por tramo del Convenio Marco) es sensiblemente inferior al esfuerzo tecnico necesario para cumplir los 6 objetivos y 3 informes en 16 semanas con equipo minimo de 5 profesionales y transferencia formal de codigo. El rango de horas estimado (~1.150-1.800 h) por si solo ya excede lo que el precio permite pagar al rate KLG-partner, antes incluso de aplicar margen del partner y descuento del Convenio Marco.
  - Sugerencias: Opcion A: negociar reduccion de scope con el Ministerio antes de ofertar (acotar tableros para agentes publicos, dejar PISEE 2.0 fuera, simplificar integraciones a Chile Emprende). Opcion B: presentarse solo si el partner acepta margen minimo o nulo y KLG opera cerca del costo interno como caso de referencia sector publico chileno. Opcion C: no participar; la ecuacion horas/precio no cierra en un contrato con contraparte publica exigente y una sola iteracion admitida por informe.
  

## Supuestos (visibles al partner)

- El cuestionario vigente del Chequeo Digital NO se modifica; el alcance es sobre la explotacion analitica, visualizacion e integracion de resultados.
- El Ministerio aporta las definiciones metodologicas (subindicadores, algoritmo de madurez, criterios de recomendacion) durante la Etapa 1; el proveedor propone e itera pero no define unilateralmente.
- La contraparte tecnica del Ministerio revisa cada informe en los 5 dias habiles establecidos; retrasos en la revision extienden el cronograma proporcionalmente.
- La plataforma vigente esta documentada y el equipo actual entrega acceso a codigo, repositorios, ambientes de test y credenciales al inicio del proyecto.
- El servicio incluye transferencia formal de codigo fuente, repositorios, configuraciones, credenciales, documentacion tecnica y capacitacion al equipo tecnico del Ministerio (exigencia explicita del TDR).
- Chile Emprende y demas fuentes de oferta formativa exponen APIs o mecanismos de sincronizacion documentados; en caso contrario el scope de integracion se acota a lo minimo viable acordado.
- PISEE 2.0 se aborda como preparacion de condiciones tecnicas (diseno + PoC), no como integracion productiva completa.
- Modalidad de trabajo remota habilitada. Reuniones semanales por videoconferencia y presenciales solo cuando el Ministerio lo requiera explicitamente en Santiago.
- El equipo minimo del TDR (JP Sr, UX/UI, Lider tecnico/Arquitecto, 2 Full Stack) se cumple; un profesional puede cubrir mas de una especialidad cuando acredite experiencia.


## Supuestos internos KLG (no compartidos)

- Presupuesto tope de 487 UF (impuestos incluidos) equivale aproximadamente a USD 21.7K al tipo de cambio del contexto. Al rate KLG-partner de USD 20/h, esto cubre a lo sumo ~1.000-1.100 horas KLG antes del descuento por tramo del Convenio Marco 2239-19-LR23, mientras el trabajo estimado es de ~1.150-1.800 h. Margen para partner queda comprometido.
- El Convenio Marco exige descuento adicional por tramo UTM (487 UF ~ 300 UTM cae en Tramo 1) que reduce mas el precio final; hay que restarlo antes de calcular reservas para partner y KLG.
- El pliego exige IVA incluido (19% Chile) en el monto de 487 UF, lo que reduce la base neta disponible para servicios.
- El equipo minimo de 5 profesionales durante 16 semanas es una restriccion formal; internamente se planificara con dedicaciones parciales para ajustar al presupuesto (no compartir con partner).
- Riesgo cambiario UF/USD durante los 4 meses de ejecucion no esta cubierto en el presupuesto.
- Cliente publico chileno con contraparte tecnica exigente y una sola iteracion admitida por informe: costo de retrabajos no reembolsable.


## Riesgos (visibles al partner)

- Plazo total de 16 semanas es ajustado para 4 etapas encadenadas con revisiones y iteraciones formales del Ministerio; retrasos en aprobacion de Informe I comprimen las etapas siguientes.
- Definicion metodologica de subindicadores y algoritmo de madurez depende de decisiones del Ministerio; iteraciones extensas en Etapa 1 pueden reducir el tiempo disponible para desarrollo.
- Integraciones con Chile Emprende y fuentes externas pueden tener documentacion pobre o requerir coordinacion con terceros que no controla el proveedor.
- Cambios de scope o incorporacion de requerimientos no previstos durante iteraciones (solo se admite una por informe) exponen a rechazo del entregable.
- Cumplimiento de proteccion de datos (Ley 19.628 y Ley 21.719) sobre datos de empresas usuarias exige atencion en anonimizacion, exportaciones y control de accesos por perfil.


## Riesgos internos KLG (no compartidos)

- Modelo economico ajustado: aun sin margen para partner, cubrir el esfuerzo tecnico completo requiere disciplina fuerte en dedicaciones y velocidad de aprobacion de informes.
- Si Ministerio pide profundizar definicion metodologica (indicadores, algoritmo), el esfuerzo de arquitectura crece sin correlato en precio.
- Facturacion contra informes (30/40/30) puede generar dependencia de aprobacion del Informe I antes de que arranque el flujo de caja principal; riesgo de compresion financiera si la Etapa 1 se extiende.
- Participacion via partner intermediario reduce aun mas la base disponible en un contrato ya al limite.


## Transferencia de codigo fuente / IP

> El contrato exige transferencia de código fuente y propiedad intelectual al cliente al finalizar.
>
> **Impacto en estimacion:** mayor esfuerzo de documentacion tecnica, handover formal y capacitacion (~+10-15% en modulos de documentacion y capacitacion).
