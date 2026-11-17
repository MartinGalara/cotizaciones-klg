# Estimacion interna KLG — estudio-bujer

**Fecha:** 2026-10-28
**Modelo comercial detectado:** proyecto
**Moneda original de la licitacion:** ARS
**Tipo de cambio usado:** 2026-10-28

## Resumen ejecutivo

Desarrollo greenfield de sistema de gestion de cobranzas para Estudio Bujer (Argentina), Etapa 1, con stack moderno Supabase (PostgreSQL + Auth + Storage + Edge Functions) y frontend Next.js en Vercel. Alcance: 6 modulos funcionales (bandeja diaria, clientes/carteras, deudores/expedientes, planes/cuotas, pagos/comprobantes, administracion/roles) mas plataforma base, QA, PM y handover. Cuentas de infraestructura y codigo quedan a nombre del estudio al cierre. Proyecto privado sin pliego formal.

## Totales estimados por KLG

| Concepto | Bajo | Alto | Compromiso al partner |
|---|---|---|---|
| Horas hombre | 1116 | 1732 | 1116 |
| Horas con IA | 785 | 1220 | — |
| USD KLG al partner | $22320.00 | $34640.00 | — |
| Costo interno estimado | $14508.00 | $22516.00 | — |
| Monto en ARS a TC oficial (1540) | 34372800.00 | 53345600.00 | — |
| Monto en ARS a TC blue (1560) | 34819200.00 | 54038400.00 | — |
| Monto en ARS a TC mep (1549) | 34566984.00 | 53646968.00 | — |



## Vigencia



## Ahorro por IA (tareas agilizables)

- **Setup y plataforma base / Setup inicial repos, Next.js, Vercel, Supabase, convenciones**: 45.0% agilizable — Scaffolding Next.js y configuracion de proveedores es altamente boilerplate.
- **Setup y plataforma base / Modelo de datos PostgreSQL (tablas, FKs, RLS, indices) e iteracion**: 30.0% agilizable — Esquema inicial se acelera; afinamiento de RLS requiere criterio.
- **Setup y plataforma base / Auth con Supabase Auth, sesiones y guards en frontend**: 35.0% agilizable — Flujos estandar de Supabase.
- **Setup y plataforma base / CI/CD GitHub Actions, ambientes dev/staging/prod en Vercel**: 35.0% agilizable — Workflows YAML repetibles.
- **Setup y plataforma base / Design system minimo (tokens, componentes base, layout, navegacion)**: 40.0% agilizable — Componentes base generables con asistencia.
- **Inicio y bandeja diaria / Queries agregadas (tareas, pagos por validar, cuotas vencidas, casos sin seguimiento, indicadores)**: 25.0% agilizable — Queries SQL agregadas con criterio de negocio.
- **Inicio y bandeja diaria / UI bandeja/dashboard con widgets, filtros y accesos directos a expediente**: 30.0% agilizable — UX especifica del flujo diario del estudio.
- **Inicio y bandeja diaria / Reglas de 'caso sin seguimiento' y configuracion de umbrales con el estudio**: 15.0% agilizable — Requiere validacion con usuarios reales.
- **Clientes acreedores y carteras / CRUD clientes acreedores (persona/empresa) con contactos institucionales**: 45.0% agilizable — CRUD estandar con validaciones.
- **Clientes acreedores y carteras / Modelo y gestion de carteras + vinculacion con expedientes**: 35.0% agilizable — Relaciones N-N con reglas de negocio moderadas.
- **Clientes acreedores y carteras / UI listado + ficha cliente + ficha cartera + navegacion a expedientes**: 40.0% agilizable — Formularios y tablas estandar.
- **Deudores y expedientes / Modelo deudor + ficha unificada + contactos (vinculacion N-N con expedientes de distintos acreedores)**: 25.0% agilizable — Modelo con invariantes de no-cruce de deudas entre acreedores.
- **Deudores y expedientes / Busqueda por DNI, nombre e identificador externo con indices y UX**: 40.0% agilizable — Full-text o trigram estandar.
- **Deudores y expedientes / Expediente: estructura, saldos calculados, importes/pagos/saldo, estados**: 20.0% agilizable — Logica de saldos sensible, requiere precision.
- **Deudores y expedientes / UI ficha deudor + ficha expediente (tabs, saldo, planes, pagos, notas)**: 30.0% agilizable — UX especifica del flujo del estudio.
- **Deudores y expedientes / Notas y gestiones con historial y proxima accion**: 40.0% agilizable — Patron de timeline/notas conocido.
- **Planes de pago y cuotas / Modelo plan + cuotas, estados (propuesta/acordado) y cronograma automatico**: 25.0% agilizable — Calculo de cronograma con reglas de redondeo y fechas.
- **Planes de pago y cuotas / Workflow propuesta preparada -> plan acordado con autorizaciones**: 25.0% agilizable — Maquina de estados simple.
- **Planes de pago y cuotas / Modificacion de planes con registro de cambios (quien, cuando, que)**: 30.0% agilizable — Audit trail con criterio sobre que campos trackear.
- **Planes de pago y cuotas / UI planes: listado, detalle, cronograma, edicion con historial**: 35.0% agilizable — Componentes tabla + formulario + timeline.
- **Pagos y comprobantes / Carga manual de pago (importe, fecha, referencia, expediente) + adjunto a Supabase Storage**: 35.0% agilizable — Upload + validaciones; patron conocido.
- **Pagos y comprobantes / Workflow de validacion de pagos por usuario autorizado**: 25.0% agilizable — Autorizacion + estados.
- **Pagos y comprobantes / Aplicacion de pago validado a deuda/cuota + recalculo de saldos y estados**: 15.0% agilizable — Logica financiera sensible, requiere pruebas rigurosas.
- **Pagos y comprobantes / UI pagos: carga, listado, cola de validacion, aplicacion y visor de comprobante**: 35.0% agilizable — Formulario, tabla, preview de archivos.
- **Pagos y comprobantes / Registro de eventos de carga/validacion/correccion (bitacora especifica)**: 45.0% agilizable — Patron audit log.
- **Accesos y administracion del sistema / RBAC: roles, permisos granulares (consultar/cargar/validar/modificar) y asignacion a usuarios**: 30.0% agilizable — Permisos acordados con cliente; estructura conocida.
- **Accesos y administracion del sistema / UI administracion de usuarios, roles y matriz de permisos**: 40.0% agilizable — Formularios y tablas estandar.
- **Accesos y administracion del sistema / Bitacora de eventos sensibles (validacion de pagos, modificacion de planes, cambios de permisos)**: 35.0% agilizable — Audit log transversal.
- **Accesos y administracion del sistema / Visor/consulta de bitacora con filtros**: 40.0% agilizable — Tabla filtrable.
- **QA / Tests unitarios de reglas de negocio (saldos, cronogramas, aplicacion de pagos)**: 40.0% agilizable — Patrones repetitivos a partir de RN.
- **QA / Tests de integracion sobre endpoints principales**: 35.0% agilizable — Patrones conocidos.
- **QA / E2E flujos criticos (crear expediente -> plan -> pago -> validacion -> saldo)**: 25.0% agilizable — Playwright/Cypress; setup inicial + flujos.
- **QA / QA manual con el estudio (cartera piloto y ejemplos reales)**: 5.0% agilizable — Sesiones humanas con el cliente.
- **PM, documentacion y handover / PM, coordinacion con el estudio, refinamientos, demos**: 10.0% agilizable — Minutas e informes asistidos; coordinacion humana.
- **PM, documentacion y handover / Analisis funcional / relevamiento de reglas y matriz de permisos con el estudio**: 20.0% agilizable — Templates de levantamiento acelerados.
- **PM, documentacion y handover / Documentacion tecnica (arquitectura, API, modelo de datos, operacion) ampliada por transferencia de codigo**: 55.0% agilizable — Doc tecnica genera buenos drafts asistidos.
- **PM, documentacion y handover / Capacitacion de usuarios del estudio (sesiones + material)**: 25.0% agilizable — Material acelerado; sesiones humanas.
- **PM, documentacion y handover / Handover formal: transferencia de cuentas, codigo, accesos, documentacion al estudio**: 25.0% agilizable — Checklists y documentacion asistida.
- **PM, documentacion y handover / Puesta en produccion y estabilizacion inicial**: 20.0% agilizable — Checklists de deploy.


Reduccion total estimada: **331h** (bajo) / **512h** (alto).

## Sugerencias de precio al partner

Rangos en USD sobre el precio base KLG:

| Margen | USD bajo | USD alto |
|---|---|---|
| +15% | $25668.00 | $39836.00 |
| +20% | $26784.00 | $41568.00 |
| +25% | $27900.00 | $43300.00 |






## Viabilidad

- **Numerica (rate vs costo):** viable
- **Cualitativa (subagent):** viable
  - Razones: Proyecto greenfield con stack moderno, dominio acotado y bien descrito, sin bloqueantes institucionales, sin restricciones de presencialidad y con alcance Etapa 1 bien delimitado. No existen razones economicas para descartarlo porque la propuesta no fija monto; el precio lo define KLG.
  - Sugerencias: Formalizar el relevamiento inicial (reglas de bandeja + matriz de permisos + reglas de aplicacion de pagos) antes de arrancar el desarrollo para evitar re-trabajo. Cerrar por escrito el alcance de 'Etapa 1' vs 'ampliaciones' para proteger el scope.
  

## Supuestos (visibles al partner)

- Stack acordado: Next.js en Vercel, PostgreSQL + Auth + Storage + Edge Functions en Supabase, CI/CD en GitHub Actions.
- Las cuentas de infraestructura (Vercel, Supabase, Render, dominio) se crean a nombre del estudio con su correo y medio de pago; Pragma recibe accesos de colaboracion durante el desarrollo.
- Al finalizar la etapa se entrega codigo fuente, documentacion y accesos administrativos para que el estudio pueda operar o continuar con otro equipo.
- Capa gratuita de proveedores suficiente para la etapa inicial; cualquier plan pago requiere aprobacion previa del estudio.
- La carga inicial de datos es manual; importacion masiva de Excel queda fuera del alcance.
- La matriz definitiva de roles y permisos se define en la fase de relevamiento con el estudio.
- La verificacion del ingreso real del dinero se realiza por fuera del sistema (no hay integracion bancaria en esta etapa).
- Capacitacion incluida es orientativa sobre el uso de los modulos entregados (no reemplaza manuales productivos extendidos).
- Fuera de alcance Etapa 1: WhatsApp, Siro, Anura, liquidaciones a acreedores, facturacion electronica ARCA, importacion masiva de carteras, indicadores gerenciales avanzados, reconstruccion de historicos, integracion bancaria.


## Supuestos internos KLG (no compartidos)

- Proyecto privado greenfield con dominio claro: aplicable escenario SDD con reducciones altas (35-45%).
- El precio final al cliente lo define KLG; no hay monto declarado en la propuesta.
- Estimacion construida en ARS para un cliente argentino directo (sin partner intermediario).


## Riesgos (visibles al partner)

- Reglas de aplicacion de pagos y recalculo de saldos son sensibles: errores en logica financiera impactan directo en rendicion al acreedor. Requiere QA con ejemplos reales del estudio.
- La vinculacion N-N deudor/expedientes de distintos acreedores obliga a aislar saldos por acreedor; mal diseno genera errores administrativos.
- La matriz de permisos y las reglas de 'caso sin seguimiento' no estan definidas; cambios tardios en estos criterios pueden impactar bandeja y RBAC.
- Dependencia de limites de capa gratuita de Vercel/Supabase/Render; si el volumen crece durante el desarrollo puede requerir migrar a plan pago antes de lo previsto.


## Riesgos internos KLG (no compartidos)

- Monto final no esta declarado en la propuesta; la cotizacion economica la decide KLG en una etapa posterior, con riesgo de desalineacion entre expectativa del estudio y precio ofertado.
- Riesgo cambiario ARS: ejecucion plurimensual en moneda local requiere clausula de ajuste o cotizacion a corto plazo para proteger margen.
- El estudio no tiene equipo tecnico propio: toda la validacion funcional recae en operadores no tecnicos, lo que puede alargar ciclos de QA manual.
- Transferencia de codigo + cuentas al estudio al cierre: ningun lock-in post-entrega; recupero por mantencion no esta garantizado.
- Alcance Etapa 1 explicitamente delimitado: cualquier solicitud dentro de 'crecimiento' (WhatsApp, Siro, ARCA, etc.) debe entrar a Etapa 2 con cotizacion propia, no absorberse en esta.


## Transferencia de codigo fuente / IP

> El contrato exige transferencia de código fuente y propiedad intelectual al cliente al finalizar.
>
> **Impacto en estimacion:** mayor esfuerzo de documentacion tecnica, handover formal y capacitacion (~+10-15% en modulos de documentacion y capacitacion).
