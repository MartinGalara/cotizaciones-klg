# Desglose por perfil — subsecretaria-transportes-chile (mantencion-soporte-seim)

**Fecha del analisis:** 2026-08-13
**Presupuesto del pliego:** 15.000.000,00 CLP (IVA incluido)
**Margen competitivo actual:** -28,4% (NEGATIVO — gap de -4.255.285,10 CLP)
**Vigencia:** 3m desarrollo + 3m garantia = 6 meses totales
**Horas KLG (promedio):** 623 h

## Etapas del pliego

El pliego define explicitamente tres hitos con pagos escalonados 30/50/20 sobre un plazo de ejecucion de 3 meses. Los modulos del `agent-output.json` ya vienen etiquetados por hito, mas dos modulos transversales (SLA y Coordinacion) que se distribuyen en las etapas correspondientes.

| # | Etapa (Hito) | Mes aprox. | % pago | Descripcion breve |
|---|--------------|-----------|--------|-------------------|
| 1 | Hito 1 — Planificacion e inicio del servicio | Mes 1 | 30% | Kickoff, Plan de Trabajo, onboarding tecnico, Modelo de Atencion y Soporte (Anexos 3 y 4) |
| 2 | Hito 2 — Mantencion, estabilizacion y documentacion tecnica | Mes 1-2 | 50% | Correccion de incidencias, estabilizacion BPM/IMIV, apoyo QA/DevOps, pasos a produccion, documentacion tecnica por intervencion |
| 3 | Hito 3 — Transferencia tecnologica e Informe Final | Mes 3 | 20% | Reuniones de transferencia, capacitacion al equipo institucional, Informe Final consolidado |

_Fuente: `resumen_ejecutivo` de `agent-output.json` ("tres hitos 30/50/20") y nombres explicitos de modulos ("(Hito 1)", "(Hito 2)", "(Hito 3)"). La estructura de hitos deriva de las bases administrativas del pliego SEIM/MTT — Convenio Marco 2234535._

## Perfiles participantes

| Perfil | Horas totales (promedio) | % del esfuerzo |
|--------|-------------------------|----------------|
| Full Stack Senior | 327 h | 52,5% |
| PM (Coordinador Tecnico) | 130 h | 20,9% |
| DevOps | 84 h | 13,5% |
| Full Stack Semi-Senior | 41 h | 6,6% |
| QA | 41 h | 6,6% |
| **Total** | **623 h** | **100,0%** |

---

## Full Stack Senior — 327 h total (52,5%)

### Etapa 1 — Hito 1 Planificacion (26 h)
- **Planificacion / Kickoff y levantamiento SEIM**: 26 h — Revision de antecedentes tecnicos/funcionales y componentes en produccion, QA y estabilizacion. IA agilizable 15%.

### Etapa 2 — Hito 2 Mantencion y documentacion (252 h)
- **Mantencion / Correccion de incidencias BPM/IMIV**: 90 h — Debugging sobre motor BPM y reglas de negocio DS 30/2017. IA 15%.
- **Mantencion / Estabilizacion de funcionalidades pendientes de PROD**: 70 h — Refactor guiado sobre modulos legacy. IA 20%.
- **Documentacion / Documentacion tecnica por intervencion**: 46 h — Diagnostico, solucion, scripts, evidencia; incluye +15% por transferencia tecnologica. IA 55% (alta agilizacion).
- **SLA / Atencion de incidencias criticas/altas/medias/bajas**: 46 h — Triage asistido; resolucion sobre codigo BPM humana. IA 15%.

### Etapa 3 — Hito 3 Transferencia (49 h)
- **Transferencia / Reuniones de transferencia tecnologica con MTT**: 31 h — Preparacion de material y actas. IA 30%.
- **Transferencia / Capacitacion sobre BPM y flujos SEIM**: 18 h — Ajuste +15% por transferencia formal. IA 25%.

---

## PM (Coordinador Tecnico) — 130 h total (20,9%)

### Etapa 1 — Hito 1 Planificacion (52 h)
- **Planificacion / Plan de Trabajo aprobado por Contraparte**: 26 h — Metodologia, cronograma, priorizacion. IA 30%.
- **Planificacion / Modelo de Atencion y Soporte (Anexos 3 y 4)**: 16 h — Procedimiento de ingreso, clasificacion, escalamiento. IA 40%.
- **Coordinacion / Overhead de gestion (25% del modulo transversal)**: 10 h — Reuniones semanales, refinamiento, coordinacion equipo.

### Etapa 2 — Hito 2 (38 h)
- **SLA / Registro, clasificacion y reporting de tickets**: 18 h — Reportes periodicos a Contraparte. IA 40%.
- **Coordinacion / Overhead de gestion (50% del modulo transversal)**: 20 h — Reuniones semanales durante fase de mayor carga.

### Etapa 3 — Hito 3 Cierre (40 h)
- **Transferencia / Informe Final consolidado**: 30 h — Actividades, componentes, incidencias, riesgos, recomendaciones. IA 55%.
- **Coordinacion / Overhead de gestion (25% del modulo transversal)**: 10 h — Cierre y recepcion conforme.

---

## DevOps — 84 h total (13,5%)

### Etapa 1 — Hito 1 Planificacion (16 h)
- **Planificacion / Onboarding tecnico (repos, ambientes DEV/QA/PROD, pipelines)**: 16 h — IA 20% (scripts de bootstrap).

### Etapa 2 — Hito 2 Mantencion y documentacion (68 h)
- **Mantencion / Preparacion de ambientes de prueba y validacion de despliegues**: 30 h — IA 25%.
- **Mantencion / Apoyo tecnico durante pasos a produccion**: 20 h — Coordinacion en vivo, muy poco automatizable. IA 5%.
- **Documentacion / Runbooks, READMEs, procedimientos de despliegue**: 18 h — IA 50%.

### Etapa 3 — Hito 3 Transferencia (0 h)
- Sin tareas explicitas asignadas al DevOps en el cierre. Ver "Puntos de atencion".

---

## Full Stack Semi-Senior — 41 h total (6,6%)

### Etapa 2 — Hito 2 Mantencion (41 h)
- **Mantencion / Correccion de errores de validacion en formularios y flujos administrativos SEIM**: 41 h — Patron repetitivo de fixes. IA 40% (alta agilizacion).

---

## QA — 41 h total (6,6%)

### Etapa 2 — Hito 2 Mantencion (41 h)
- **Mantencion / Apoyo a pruebas funcionales/tecnicas de la Contraparte, casos y evidencia**: 41 h — Preparacion de matrices, ejecucion y validacion cruzada. IA 25%.

---

## Puntos de atencion

- **[gap operativo]** El DevOps no tiene horas asignadas en Etapa 3 (Hito 3). Si el cierre incluye handover de infra (documentacion de pipelines, transferencia de accesos), habria que reservar 4-8 h ahi. Podrian salir del bloque de "Documentacion / Runbooks" del Hito 2.
- **[posible sobreestimacion — SLA]** El bloque de SLA compromete 46 h de Full Stack Senior + 18 h de PM = 64 h para 3 meses. Con SLA de 6 h corridas para incidencias criticas se genera un compromiso de disponibilidad que quiza no se consuma en horas facturadas reales. Si el pliego permite acotar el volumen de tickets estimado (SLA por respuesta, no por volumen), este bloque podria bajar 20-25 h sin comprometer alcance.
- **[posible sobreestimacion — Coordinacion]** El PM tiene 40 h de overhead puro sobre 3 meses (~13 h/mes = 3 h/semana). Es razonable, pero si se ejecuta modelo part-time explicito (Coordinador 30-40% dedicacion como sugiere `viabilidad.sugerencias`), podria acotarse a 25-30 h.
- **[margen para ajuste — Semi-Senior]** Solo 41 h de fullstack-ssr en todo el proyecto (6,6%). Considerar mover horas de correccion de incidencias del Senior (90 h en Etapa 2) al Semi-Senior — al menos 20-30 h de patrones repetitivos de validacion, que ademas ya estan flageadas con IA 40%. No baja horas totales pero baja costo interno si el rate SSR es menor al SR.
- **[explotacion IA subutilizada]** La reduccion total por IA es de 132 h (bajo) a 210 h (alto), promedio ~171 h. Si se compromete al partner el uso pleno de IA en tareas de documentacion (55%), correccion de validaciones (40%), Informe Final (55%) y Modelo de Atencion (40%), se puede recotizar sobre ~452 h en lugar de 623 h — ver Recomendaciones.

## Recomendaciones para ganar competitividad

**Contexto:** el margen actual es -28,4% (gap de -4.255.285,10 CLP). La formula es:

```
Margen = 15.000.000 - (KLG + 3.000.000 + 0,4286 * KLG) = 12.000.000 - 1,4286 * KLG
Para margen >= 0: KLG <= 8.400.000 CLP  (bajar 2.978.472 CLP = -26,2% del costo KLG actual)
Traducido a horas al rate actual (USD 20 x 913,2 = 18.264 CLP/h): KLG <= 460 h  (recortar 163 h de 623)
```

### Opcion 1 — Explotar IA al maximo (la unica que cierra el gap sola)

La estimacion ya identifica una reduccion promedio de **~171 h** por asistencia IA (bajo 132 h, alto 210 h). Es casi exactamente el recorte necesario (163 h).

- Nuevo compromiso: 623 - 171 = **452 h** ≡ **8.255.328,00 CLP** de KLG
- Margen resultante: 12.000.000 - 1,4286 x 8.255.328 = **+207.686,00 CLP (+1,4%)** → **cierra en positivo**
- **Que hay que hacer**: comprometer formalmente al partner que las tareas altamente agilizables se ejecutan con IA. Recortes objetivo por tarea:
  - Documentacion tecnica por intervencion (fullstack-sr): 46 h → 21 h (-25 h)
  - Informe Final (PM): 30 h → 14 h (-16 h)
  - Correccion de validaciones (fullstack-ssr): 41 h → 25 h (-16 h)
  - Modelo de Atencion (PM): 16 h → 10 h (-6 h)
  - Runbooks/despliegue (DevOps): 18 h → 9 h (-9 h)
  - Registro/reporting tickets (PM): 18 h → 11 h (-7 h)
  - **Subtotal recortes IA-plena**: -79 h. Combinado con IA parcial (15-30%) sobre las tareas restantes se alcanzan las 171 h.
- **Riesgo**: si la Contraparte no reconoce entregables producidos con IA como cumplimiento, el compromiso queda expuesto. Mitigable con clausula de "entrega por producto, no por hora hombre".

### Opcion 2 — Bajar rate KLG al partner

Manteniendo las 623 h estimadas, para que KLG cierre en 8.400.000 CLP:

```
Rate objetivo = 8.400.000 / (623 x 913,2) = USD 14,77/h
```

- Bajada requerida: USD 20/h → **USD 14,77/h** (-26,2%)
- Cada USD 1/h de descuento sobre las 623 h x 913,2 = **568.923,60 CLP menos de costo KLG total** ≡ **813.006,52 CLP menos de suma comprometida** (efecto multiplicador 1,4286 por el partner).
- Para cerrar el gap de 4.255.285,10 CLP: bajar **~USD 5,23/h** (de 20 a 14,77).
- **Riesgo**: rate por debajo del piso interno KLG (verificar con finanzas). USD 14,77/h posiblemente rompe la operacion interna. No recomendable como palanca unica.

### Opcion 3 — Renegociar ratio partner

Manteniendo 623 h y rate USD 20/h (KLG = 11.378.472 CLP), para margen >= 0:

```
15.000.000 - (11.378.472 + 3.000.000 + ratio x 11.378.472) = 0
ratio maximo = (15.000.000 - 11.378.472 - 3.000.000) / 11.378.472 = 5,46%
```

- Ratio actual: 42,86% → tendria que bajar a **5,46%** (renuncia casi total del partner a su margen)
- Palanca no realista de forma aislada. Utilizable como componente combinada.

### Opcion 4 — Recorte de scope operativo (SLA / volumen tickets / coordinacion)

Como es MANTENCION y no desarrollo nuevo, hay margen para acotar compromiso operativo sin cambiar entregables formales:

- **Bajar SLA-Fullstack de 46 h → 30 h**: -16 h (comprometer bolsa de horas, no disponibilidad 24/7)
- **Bajar SLA-PM tickets de 18 h → 10 h**: -8 h (reporting quincenal en vez de semanal)
- **Bajar Coordinacion PM de 40 h → 25 h**: -15 h (Coordinador 30% dedicacion explicita segun sugerencia de `viabilidad`)
- **Bajar Documentacion tecnica de 46 h → 30 h por uso pleno de IA (55% ya identificado)**: -16 h
- **Bajar Informe Final de 30 h → 18 h por uso pleno de IA (55%)**: -12 h

Total recortable sin tocar alcance del pliego: **~67 h** ≡ 1.223.688,00 CLP de costo KLG → cierra ~29% del gap. Insuficiente sola.

### Combinacion recomendada (fallback si Opcion 1 no es viable)

| Palanca | Ahorro (h) | Ahorro (CLP costo KLG) |
|---------|-----------:|-----------------------:|
| Recorte SLA + coordinacion + reporting (Opcion 4 parcial) | 39 | 712.296,00 |
| Uso pleno IA en docs + informe final | 28 | 511.392,00 |
| Renegociar ratio partner 42,86% → 30% | — | efecto sobre partner |

Con la combinacion:
- KLG queda en (623 - 67) x 18.264 = **10.154.784,00 CLP**
- Partner al 30% = 3.046.435,20 CLP
- Suma comprometida = 10.154.784 + 3.000.000 + 3.046.435 = **16.201.219,20 CLP**
- Margen = 15.000.000 - 16.201.219 = **-1.201.219,20 CLP (-8,0%)** → mejora pero **sigue negativo**.

**Conclusion operativa:**

1. **La Opcion 1 (explotacion IA plena) es la unica palanca que cierra el gap por si sola** y llega a margen levemente positivo (+1,4%). Requiere compromiso formal partner + clausula de entrega por producto.
2. Si el partner no acepta comprometer entregables con IA, es necesario **combinar Opcion 1 parcial + Opcion 4 + Opcion 3 (ratio 20-25%)**.
3. Si ninguna combinacion viable con el partner: **descartar la licitacion** al techo de 15M CLP o exigir descuento del partner con ratio <=10% (Opcion 3 pura).
