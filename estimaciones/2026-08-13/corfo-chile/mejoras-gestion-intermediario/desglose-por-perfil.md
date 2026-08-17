# Desglose por perfil — corfo-chile (mejoras-gestion-intermediario)

**Fecha del analisis:** 2026-08-13
**Presupuesto del pliego:** 489.64 UF
**Margen competitivo actual:** -33.0% (NEGATIVO — no cierra la formula partner/KLG/impuestos)
**Vigencia:** 4m desarrollo + 6m garantia = 10 meses totales
**Horas KLG (promedio):** 866 h

## Etapas del pliego

El pliego define 2 hitos de pago (60/40) durante los 50 dias habiles de implementacion, seguidos de 20 dias habiles de certificacion QA Corfo mas apoyo al pasaje productivo y 6 meses de garantia. Convertimos ese esquema en 3 etapas operativas para desglosar el esfuerzo, entendiendo que las etapas 1 y 2 son las que gatillan cobro y la etapa 3 es cierre + garantia embebida en el hito 2.

| # | Etapa | Dias habiles | % pago | Descripcion breve |
|---|-------|--------------|--------|-------------------|
| 1 | Hito 1: setup + RF01, RF02, RF03, RF07 + docs iniciales + pauta QA | 1-35 dh | 60% | Analisis, arquitectura de referencia, 4 RFs criticos, documentacion y pauta QA |
| 2 | Hito 2: RF04, RF05, RF06, RF08 + pruebas proveedor | 36-50 dh | 40% | Desarrollo de los 4 RFs restantes y ejecucion de pruebas internas |
| 3 | Cierre: iteraciones QA Corfo + pasaje a produccion + traspaso + garantia | 51-70 dh + 6m | (incluido en hito 2) | 20 dh de QA Corfo con correcciones, traspaso tecnico, capacitacion y garantia correctiva |

_Fuente: `formulario_de_cotizacion-_mejoras_gestion_intermediario_ok-1786455975.md`, secciones "Detalle de hitos y pagos", "Plazos maximos" y "Servicios/productos entregables"._

## Perfiles participantes

| Perfil | Horas totales (promedio) | % del esfuerzo |
|--------|-------------------------:|---------------:|
| Backend Sr | 254 h | 29.3% |
| Frontend Ssr | 224 h | 25.9% |
| Fullstack Sr | 112 h | 12.9% |
| QA | 100 h | 11.5% |
| PM | 84 h | 9.7% |
| Backend Ssr | 70 h | 8.1% |
| DevOps | 22 h | 2.5% |
| **Total** | **866 h** | **100.0%** |

---

## Backend Sr — 254 h total (29.3%)

### Etapa 1 — Hito 1 (138 h)
- **RF02 / Creacion IFI + validacion RUT + integracion SII + contactos**: 32 h — SII con documentacion pobre, poco agilizable con IA (25%)
- **RF02 / Modelo y persistencia bitacora + historial de cambios (audit trail)**: 26 h — patron audit trail conocido (35% IA)
- **RF03 / Formulario portal externo + integracion motor de workflow existente**: 36 h — descubrimiento sobre workflow legacy (20% IA)
- **RF07 / Extender modulo Postulaciones (nuevo tipo, tabla config, etapas configurables)**: 44 h — modificar codigo legacy, poco agilizable (15% IA)

### Etapa 2 — Hito 2 (116 h)
- **RF04 / Endpoints consolidados por pestana (6 pestanas de la ficha)**: 40 h — CRUDs con reglas por perfil (30% IA)
- **RF04 / Cupos vigentes + historico por trimestre + pop-up historico**: 22 h — logica de negocio requiere clarificacion (20% IA)
- **RF06 / Consolidacion Hoja de Vida + generacion Excel y PDF con template Corfo**: 28 h — templating PDF con ajuste fino (30% IA)
- **RF08 / Modelo periodicidad + calculo estado (pendiente/al dia)**: 26 h — logica de calendarizacion custom (20% IA)

### Etapa 3 — Cierre (0 h)
- Sin horas asignadas directamente; el soporte durante iteraciones QA Corfo se absorbe con la reserva de Fullstack Sr en garantia.

---

## Frontend Ssr — 224 h total (25.9%)

### Etapa 1 — Hito 1 (134 h)
- **RF01 / UI React + Fluent 8 con filtros, grilla estandar Corfo, export**: 30 h — componentes Fluent estandar (35% IA)
- **RF02 / Formulario nuevo IFI, edicion, modal contactos, bitacora/historial**: 36 h — formularios con validaciones (35% IA)
- **RF03 / Formulario multi-seccion + antecedentes + carga docs + guardado parcial**: 36 h — formularios largos (30% IA)
- **RF07 / Cambios en interfaz Postulaciones (filtro, columna, export, pop-up, pestana)**: 32 h — ajustes sobre UI existente, riesgo de regresion (25% IA)

### Etapa 2 — Hito 2 (90 h)
- **RF04 / Ficha con 6 pestanas + visibilidad por rol + export Excel**: 42 h — estructura repetitiva, scaffolding con IA (30% IA)
- **RF05 / Pestana reuniones + modal alta con participantes dinamicos**: 26 h — tabulares y modales agilizables (40% IA)
- **RF08 / Pestana Seguimiento + buscador + tabla con subir/descargar**: 22 h — grilla estandar (40% IA)

### Etapa 3 — Cierre (0 h)

---

## Fullstack Sr — 112 h total (12.9%)

### Etapa 1 — Hito 1 (42 h)
- **Setup / Onboarding, VPN, revision codigo existente, configuracion equipos Corfo**: 20 h — dependencias operativas del cliente, 10% agilizable
- **Documentacion / Diseno tecnico y funcional segun plantillas Corfo (parte 1)**: 22 h — redaccion tecnica altamente agilizable (55% IA); asignamos aqui la porcion que acompana RF01-RF03-RF07

### Etapa 2 — Hito 2 (14 h)
- **Documentacion / Diseno tecnico y funcional (parte 2, RFs del hito 2)**: 14 h — cierra la documentacion para el entregable del hito 2

### Etapa 3 — Cierre (56 h)
- **Traspaso / Sesion de presentacion al area + entrega codigo en TFS**: 20 h — handover formal (20% IA)
- **Garantia / Reserva 6 meses correccion de defectos post go-live**: 36 h — debugging asistido por IA (25% IA)

---

## QA — 100 h total (11.5%)

### Etapa 1 — Hito 1 (40 h)
- **QA / Pauta de pruebas para certificacion QA Corfo (documento formal)**: 20 h — exigida como entregable del hito 1 (45% IA)
- **QA / Ejecucion pruebas funcionales por RF (parte 1 — hito 1)**: 20 h — pruebas del proveedor sobre RF01, RF02, RF03, RF07

### Etapa 2 — Hito 2 (24 h)
- **QA / Ejecucion pruebas funcionales por RF (parte 2 — hito 2)**: 24 h — pruebas sobre RF04, RF05, RF06, RF08 + informe formal al cliente

### Etapa 3 — Cierre (36 h)
- **QA / Iteraciones QA Corfo en la ventana de 20 dias habiles**: 36 h — depende de hallazgos del cliente, poco agilizable (10% IA)

---

## PM — 84 h total (9.7%)

### Etapa 1 — Hito 1 (54 h)
- **Setup / Analisis funcional detallado, refinamiento RFs, carta Gantt semanal**: 24 h — IA acelera historias y actas (30%)
- **PM / Coordinacion, reuniones semanales, seguimiento Gantt (parte 1)**: 30 h — mayor carga durante el hito 1 (35 dh, 4 RFs criticos)

### Etapa 2 — Hito 2 (24 h)
- **PM / Coordinacion, reuniones semanales, gestion hito (parte 2)**: 24 h — 15 dh remanentes de desarrollo

### Etapa 3 — Cierre (6 h)
- **PM / Coordinacion iteraciones QA Corfo + cierre**: 6 h — carga residual durante las 20 dh de QA Corfo

---

## Backend Ssr — 70 h total (8.1%)

### Etapa 1 — Hito 1 (48 h)
- **RF01 / Endpoint busqueda con filtros compuestos + paginado + export Excel**: 26 h — patron CRUD/filtros conocido (40% IA)
- **RF03 / Carga de documentos multi-formato, storage, visualizacion, reemplazo**: 22 h — patron upload conocido (35% IA)

### Etapa 2 — Hito 2 (22 h)
- **RF05 / CRUD reuniones + participantes + adjuntos + export Excel**: 22 h — CRUD estandar, alto ahorro con IA (45%)

### Etapa 3 — Cierre (0 h)

---

## DevOps — 22 h total (2.5%)

### Etapa 1 — Hito 1 (0 h)
### Etapa 2 — Hito 2 (0 h)
### Etapa 3 — Cierre (22 h)
- **Traspaso / Pauta de traspaso entre ambientes + apoyo pasaje a produccion**: 22 h — runbooks agilizables con IA (35%)

---

## Puntos de atencion

- **[distribucion por hito]** El desglose deja Etapa 1 = 436 h (50.3%), Etapa 2 = 290 h (33.5%), Etapa 3 = 140 h (16.2%). El hito 1 concentra el 60% del pago pero solo el 50% del esfuerzo — el 10% de diferencia es caja adelantada favorable para KLG/partner, pero exige entregar 4 RFs criticos + toda la documentacion inicial + pauta QA en 35 dh, con equipo minimo. Sobre un plazo agresivo con desviacion maxima permitida del 5%, hay riesgo de subestimacion aqui.
- **[posible sobreestimacion en garantia]** Reserva de 36 h de Fullstack Sr para 6 meses de garantia. El supuesto interno indica que "historicamente el consumo real es 30-50% de la reserva". Si la garantia se ejecuta al 40%, hay ~22 h de holgura interna real (no visible al partner) que podrian usarse para absorber iteraciones QA Corfo si estas se pasan de 36 h.
- **[posible sobreestimacion en QA iteraciones]** 36 h para iteraciones QA Corfo es el promedio; el rango alto son 48 h. En un pliego de 8 RFs bien acotados y con pauta interna previa, el consumo real podria estar mas cerca de 24-28 h si el hito 1 se entrega limpio.
- **[concentracion en Backend Sr]** 254 h (29.3%) sobre un unico perfil senior es alto para un equipo minimo de 2 desarrolladores full stack. La distribucion es tecnicamente correcta (integraciones, workflow, audit, cupos, PDF), pero operativamente exige que uno de los 2 devs full stack asuma el rol senior full time durante los 50 dh — sin margen para vacaciones ni imprevistos.
- **[gap potencial]** No hay horas explicitas de DBA/data ni de arquitecto en el desglose. Las decisiones de modelado (bitacora, audit trail, periodicidad, cupos historicos) se resuelven dentro de las horas de Backend Sr; si Corfo exige revision de modelo por su DBA, no hay reserva. Considerar si conviene marcarlo como supuesto explicito.
- **[etapa 3 sin Backend]** Ni Backend Sr ni Backend Ssr tienen horas asignadas a la etapa 3 (iteraciones QA Corfo). Las correcciones caen sobre la reserva de garantia de Fullstack Sr y sobre las iteraciones de QA. Si los hallazgos son de logica de negocio (RF04 cupos, RF07 workflow, RF08 calendarizacion), hay que descontar horas de garantia — o abrir gap.

## Recomendaciones para ganar competitividad

**Situacion actual:** margen competitivo -161.37 UF (-33.0%). Techo del pliego 489.64 UF, KLG 387.15 UF (79.1%), impuestos 97.93 UF (20%), partner 165.93 UF (33.9%) a ratio 42.86%. La formula devuelve 651.01 UF vs 489.64 UF disponibles.

**Objetivo minimo (margen = 0):** KLG <= 274.20 UF, es decir, bajar el costo KLG en **112.95 UF (~29% del KLG actual)**, o **~253 h** al rate de USD 20/h con TC 0.0224 UF/USD.

Opciones evaluadas (todas fallan por si solas, hay que combinar):

### 1. Bajar el rate KLG (unica palanca — no alcanza)

Con horas fijas en 866 h y ratio partner 42.86%, para llegar a KLG <= 274.20 UF:

- Rate maximo = 274.20 / (866 × 0.0224) = **USD 14.14/h** (bajar de USD 20 a 14.14, **-29.3%**).
- Rate a **costo interno USD 13/h** deja KLG en 252.1 UF y margen = 391.71 - 1.4286 × 252.1 = **+31.6 UF (+6.5%)** — viable pero KLG regala USD 1/h. No sustentable como default.
- Rate USD 15/h → KLG = 290.9 UF → margen = -23.9 UF (-4.9%). Todavia negativo.
- Rate USD 16/h → KLG = 310.4 UF → margen = -51.8 UF (-10.6%). No cierra.

Conclusion: bajar solo el rate no sirve salvo que se acerque a costo (elimina margen KLG).

### 2. Renegociar el ratio partner (no alcanza sola)

Con KLG y horas fijas, para margen 0 dado KLG = 387.15 UF e impuestos = 97.93 UF:

- Partner maximo = 489.64 - 387.15 - 97.93 = **4.56 UF**.
- Ratio partner requerido = 4.56 / 387.15 = **1.18%**. Inviable — ningun partner acepta ese margen.

Conclusion: incluso llevando al partner al 20% (60.7 UF menos), el gap sigue en ~-100.7 UF.

### 3. Explotar tareas AI-agilizables al maximo (palanca real)

`estimacion-interna.md` reporta reduccion por IA de **187 h (bajo) — 306 h (alto)**, promedio **247 h**. Aplicando ese ahorro al total promedio:

- Horas efectivas: 866 - 247 = **619 h** (-28.5%).
- KLG a rate 20: 619 × 0.4468 = **276.6 UF**.
- Margen = 391.71 - 1.4286 × 276.6 = **-3.4 UF (~0%)**. **Cierra casi exacto solo con IA**.

Tareas donde el ahorro por IA es mas rentable (>=35% agilizable):
- Documentacion tecnica (55%) — 36 h × 0.55 = 20 h de ahorro.
- QA pauta (45%) + RF05 backend (45%) — 20 h × 0.45 + 22 h × 0.45 = 19 h.
- RF01 backend (40%) + RF05 frontend (40%) + RF08 frontend (40%) — (26+26+22) × 0.40 = 30 h.
- RF02 audit (35%) + RF02 frontend (35%) + RF03 backend docs (35%) + RF01 frontend (35%) + Devops runbooks (35%) — (26+36+22+30+22) × 0.35 = 47 h.

Con solo estas 10 tareas (~116 h de ahorro) ya se cubre el 46% del gap. El resto del ahorro proyectado (247 h totales) sale de los otros modulos con IA parcial.

**Riesgo:** el ahorro por IA se compromete al partner como horas menores. Si Corfo audita el equipo y exige "dedicacion completa" de los 2 devs los 50 dh, la reduccion no es facturable — el ahorro queda para KLG internamente pero no se puede reducir el compromiso al partner. Hay que decidir si se ofrece con horas nominales o efectivas.

### 4. Simplificar propuesta tecnica de los RFs (palanca acotada)

Los 8 RFs son obligatorios y estan tipificados en el Anexo N°10; no se pueden omitir. Pero hay margen para consolidar/reusar sin dejar de cumplir:

- **RF06 (Hoja de vida en Excel + PDF, 28 h backend-sr):** proponer PDF generado a partir del mismo template Excel (una sola pipeline). Ahorro estimado: **8-10 h**.
- **RF04 cupos historico (22 h backend-sr):** consolidar pop-up historico como vista simplificada del mismo endpoint principal, sin logica separada de agregacion trimestral hasta que Corfo lo pida. Ahorro estimado: **8 h**.
- **RF03 carga de documentos (22 h backend-ssr):** reusar 100% el modulo de upload existente en la plataforma Corfo (asumir componente disponible en el codigo). Ahorro estimado: **6-8 h**.
- **RF08 modelo periodicidad (26 h backend-sr):** modelo tabular simple (tipo_doc, ifi, periodo, estado calculado on-the-fly) en vez de scheduler propio. Ahorro estimado: **6-8 h**.
- **Documentacion (36 h fullstack-sr):** entregar plantillas Corfo minimas con IA + revision, no expandir capitulos opcionales. Ahorro estimado: **8-10 h**.

Total simplificacion realista: **36-44 h** (~16-20 UF). Ayuda pero no cierra sola.

### 5. Combinaciones que hacen viable el negocio

| Escenario | Horas KLG | KLG (UF) | Ratio partner | Partner (UF) | Total (UF) | Margen (UF) | Margen % |
|---|---:|---:|---:|---:|---:|---:|---:|
| Actual | 866 | 387.15 | 42.9% | 165.93 | 651.01 | -161.37 | -33.0% |
| A: IA maxima + ratio partner 42.9% | 619 | 276.61 | 42.9% | 118.56 | 493.10 | -3.46 | -0.7% |
| **B: IA maxima + ratio partner 35%** | **619** | **276.61** | **35%** | **96.81** | **471.35** | **+18.29** | **+3.7%** |
| C: IA maxima + ratio partner 30% | 619 | 276.61 | 30% | 82.98 | 457.52 | +32.12 | +6.6% |
| D: IA maxima + simplificacion (-40h) + ratio 35% | 579 | 258.74 | 35% | 90.56 | 447.23 | +42.41 | +8.7% |
| E: IA maxima + rate USD 18 + ratio 35% | 619 | 248.95 | 35% | 87.13 | 434.01 | +55.63 | +11.4% |
| F: Rate a costo USD 13 + ratio 42.9% (sin IA) | 866 | 251.65 | 42.9% | 107.86 | 457.44 | +32.20 | +6.6% |

**Recomendaciones concretas priorizadas:**

1. **Ejecutar el proyecto con explotacion maxima de IA (escenario B).** Comprometer las horas reales agilizadas (619 h) al partner y renegociar el ratio partner de 42.9% al **35%** (o menos). Con eso el margen pasa de -33% a +3.7%. Es el camino de menor riesgo comercial.

2. **Si el partner no baja del 42.9%, agregar simplificacion tecnica (escenario D) y rate a USD 18/h (escenario E).** Cada USD 1/h de rebaja en el rate KLG equivale a 866 × 0.0224 = **19.4 UF menos de KLG y +27.7 UF de margen** (por el efecto multiplicador del ratio partner). Bajar rate de USD 20 a USD 18 aporta ~55 UF al margen — mas eficiente que negociar ratio, pero come margen operativo KLG.

3. **Aplicar simplificacion tecnica (~40 h, ~18 UF) aunque cerremos la formula por otro lado.** Da colchon frente al riesgo de descuento del Convenio Marco (tramo 1: <500 UTM) que aun no esta cuantificado y puede erosionar el ingreso neto.

4. **Ratio partner viable maximo (para margen >= 0 con IA maxima):** 42.9% aporta -0.7%, 40% aporta +0.4%, 35% aporta +3.7%. **A 40% de ratio el margen ya no es negativo.** Ese seria el piso a defender en la conversacion con el partner.

5. **Rate KLG minimo para cerrar (sin bajar horas ni ratio):** USD 14.14/h. A ese rate el margen KLG operativo es de solo USD 1.14/h sobre costo interno USD 13/h — practicamente sin ganancia para KLG. **Evitar bajar por debajo de USD 17/h como piso comercial** (deja USD 4/h de margen operativo).

**Conclusion:** el proyecto **NO cierra a horas nominales, ratio 42.9% y rate USD 20/h**. La combinacion viable minima es **explotar IA al maximo (-247 h) + renegociar ratio partner al 35% (o rate KLG a USD 18/h)**. Sin al menos una de las dos palancas, hay que declinar la oportunidad.
