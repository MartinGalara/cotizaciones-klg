# Desglose por perfil — sag-chile (spr-mejoras-integracion-super)

**Fecha del analisis:** 2026-07-29
**Presupuesto del pliego:** 1400 UF (IVA incluido)
**Margen competitivo actual:** -5.2% (al filo, no viable pero recuperable con ajustes chicos)
**Vigencia:** 8 meses desarrollo (sin garantia contractual explicita)
**Horas KLG (promedio):** 1822 h (bajo 1328 / alto 2316)

_Nota: se ejecuto con `--forzar` porque el margen es negativo. Objetivo: identificar donde bajar horas o renegociar ratios para cerrar el gap de 73 UF (~5%)._

---

## Etapas del pliego

El pliego SAG define **2 hitos de pago funcionales (70% / 30%)** sobre 8 meses de ejecucion. Para el analisis interno los mapeo a 3 etapas logicas que ayudan a ubicar donde vive cada tarea.

| # | Etapa | Meses aprox. | Hito de pago | Descripcion |
|---|-------|--------------|--------------|-------------|
| 1 | Kick-off, analisis y arquitectura | 1-2 | dentro del 70% | Reunion tecnica, lectura Guia Desarrollo SAG, definicion HU/backlog, analisis integracion SUPER y SSO, diseno flujos firma electronica |
| 2 | Desarrollo iterativo por sprint | 3-7 | dentro del 70% | Microservicios NodeJS + Angular por cada requerimiento (A-F), integracion SUPER, SSO, firma electronica, optimizacion, sprints con demo |
| 3 | Cierre productivo, QA formal y handover | 7-8 | 30% final | QA transversal, migracion usuarios, documentacion Wiki Azure DevOps, transferencia codigo fuente e IP al SAG |

_Fuente: `requerimiento-1785158013.md` seccion "PLAZO DE EJECUCION" (8 meses) + campo `resumen_ejecutivo` en agent-output.json ("pagos en 2 hitos 70% + 30%")._

---

## Perfiles participantes

| Perfil | Horas totales (promedio) | % del esfuerzo |
|--------|-------------------------:|---------------:|
| Backend Sr | 600 h | 32.9% |
| PM / Scrum Master | 264 h | 14.5% |
| QA | 238 h | 13.1% |
| Frontend Ssr (Angular) | 186 h | 10.2% |
| Fullstack Sr | 168 h | 9.2% |
| Fullstack Ssr | 134 h | 7.4% |
| DevOps | 132 h | 7.2% |
| Backend Ssr | 100 h | 5.5% |
| **Total** | **1822 h** | **100.0%** |

_Alineacion con equipo minimo obligatorio del pliego (4 seniors): backend-sr + fullstack-sr + pm/scrum-master + qa. Los perfiles ssr y devops son apoyo bajo supervision senior._

---

## Backend Sr — 600 h total (32.9%)

### Etapa 1 — Analisis (164 h)
- **A. Integracion SUPER / Analisis HU + OpenAPI + modelo estados**: 52 h
- **B. SSO / Analisis nuevo servicio institucional SAG + mapeo perfiles**: 32 h
- **D. Firma / Analisis y diseno flujo generacion-revision-firma-almacenamiento**: 32 h
- **E. Retroceso / Diseno del retroceso controlado (reglas, historial)**: 24 h
- **F. Auditoria / Analisis de queries + diagnostico cuellos SQL Server**: 24 h

### Etapa 2 — Desarrollo (392 h)
- **A. Integracion SUPER / Microservicio NodeJS endpoints estados**: 100 h
- **A. Integracion SUPER / Publicacion acto administrativo firmado a SUPER**: 44 h
- **A. Integracion SUPER / Idempotencia + outbox + dead-letter**: 52 h
- **B. SSO / Cliente SSO NodeJS (JWT, sesion 15+3, argon2, captcha)**: 52 h
- **D. Firma / Motor generacion PDF resoluciones parametrizable**: 44 h
- **D. Firma / Integracion firma electronica institucional (FirmaGob)**: 56 h
- **E. Retroceso / Backend endpoints + reglas + integridad transaccional**: 44 h
- **F. Auditoria / Optimizacion SQL Server + refactor paginacion**: 44 h

### Etapa 3 — Cierre (44 h)
- **Correcciones de observaciones QA SAG sobre codigo backend** (parte del retrabajo distribuido)

---

## PM / Scrum Master — 264 h total (14.5%)

### Etapa 1 — Kickoff y planificacion (32 h)
- **Setup / Kick off, Carta Gantt, backlog priorizado, sprints**: 32 h

### Etapa 2 — Facilitacion ceremonias (160 h)
- **Gestion agil / Scrum Master facilitacion planning/daily/review/retro 8 meses**: 160 h (parte proporcional)

### Etapa 3 — Coordinacion + reemplazos (72 h)
- **Gestion agil / Coordinacion SAG, minutas, riesgos, Anexo N°3**: 72 h

---

## QA — 238 h total (13.1%)

### Etapa 1 — Plan maestro (52 h)
- **QA transversal / Plan de Pruebas maestro + matriz trazabilidad HU-criterios**: 52 h

### Etapa 2 — Testing por sprint (110 h)
- **QA transversal / Ejecucion pruebas funcionales, integracion y regresion por sprint**: 110 h

### Etapa 3 — Cierre QA (76 h)
- **A. Integracion SUPER / Pruebas E2E con ambiente/mock de SUPER**: 52 h
- **QA transversal / Informes de resultados por sprint y por hito**: 24 h

---

## Frontend Ssr (Angular) — 186 h total (10.2%)

### Etapa 2 — Desarrollo UI (186 h)
- **A. Integracion SUPER / Consumo estado sincronizado SUPER + indicadores**: 44 h
- **B. SSO / Login/redireccion + modal continuar sesion + logout**: 32 h
- **C. Reasignacion / UI de reasignacion (buscador + motivo + historial)**: 24 h
- **D. Firma / Pantallas revision/aprobacion/firma/descarga**: 44 h
- **E. Retroceso / UI de retroceso con motivo e historial**: 24 h
- **F. Auditoria / Ajustes pantalla con filtros + paginacion**: 18 h

---

## Fullstack Sr — 168 h total (9.2%)

### Etapa 1 — Setup tecnico (32 h)
- **Setup / Reunion tecnica SAG + revision Guia Desarrollo + estandares CI/CD**: 32 h

### Etapa 2 — Demos y correcciones (52 h)
- **Gestion agil / Sprint Review + demos SAG + correcciones formales**: 52 h

### Etapa 3 — Documentacion tecnica + handover (84 h)
- **Documentacion / Wiki Azure DevOps: componentes, integracion, endpoints (+15% por transferencia IP)**: 52 h
- **Documentacion / Handover formal a Seccion Soporte y Despliegue SAG**: 32 h

---

## Fullstack Ssr — 134 h total (7.4%)

### Etapa 2 — Retrabajo por sprint (90 h)
- **QA transversal / Correccion observaciones QA SAG y Unidad Usuaria por sprint**: 90 h

### Etapa 3 — Documentacion funcional (44 h)
- **Documentacion / Docs funcional + configuracion + despliegue + rollback**: 44 h

---

## DevOps — 132 h total (7.2%)

### Etapa 1 — Setup pipelines (24 h)
- **Setup / Onboarding Azure DevOps SAG + licencias + repos + setup local**: 24 h

### Etapa 2 — CI/CD y Kubernetes (72 h)
- **DevOps / Pipelines CI/CD Azure DevOps segun plantillas SAG + GitFlow**: 36 h
- **DevOps / Endpoints health/info + dockerizacion + manifests K8s**: 36 h

### Etapa 3 — Despliegues (36 h)
- **DevOps / Apoyo despliegues + coordinacion con Seccion Soporte SAG**: 36 h

---

## Backend Ssr — 100 h total (5.5%)

### Etapa 2 — Desarrollo secundario (100 h)
- **B. SSO / Migracion usuarios y roles existentes al nuevo mecanismo**: 24 h
- **C. Reasignacion / HU + diseno**: 18 h
- **C. Reasignacion / Backend endpoints + audit trail + historial**: 32 h
- **D. Firma / Almacenamiento seguro documento firmado + versioning + hash**: 26 h

---

## Resumen por etapa

| Etapa | Horas | % esfuerzo | Hito pago | Alineacion |
|-------|------:|-----------:|:----------|:-----------|
| Etapa 1 — Analisis y arquitectura | 292 h | 16.0% | 70% | equilibrado |
| Etapa 2 — Desarrollo iterativo | 1198 h | 65.7% | 70% | Mucho esfuerzo en el primer hito |
| Etapa 3 — Cierre, QA formal y handover | 332 h | 18.2% | 30% | apropiado para el hito final |
| **Total** | **1822 h** | **100.0%** | | |

**Observacion clave:** el hito 1 (70% de pago) cubre el 82% del esfuerzo (292 + 1198 = 1490 h). Es **favorable al flujo de caja del proyecto** — mucho del trabajo cobrado temprano. El hito 30% final basicamente es QA + handover + docs (332 h). Riesgo: si el SAG demora aprobacion del hito 1, el 82% del esfuerzo queda expuesto sin pago; validar cronograma de facturacion con partner.

---

## Puntos de atencion

- **[concentracion en Backend Sr]** 32.9% del esfuerzo (600 h) esta en el perfil mas caro. Es consecuencia legitima de la complejidad tecnica (integracion SUPER + SSO + firma electronica + optimizacion SQL Server), pero es la primera palanca de rebalanceo si necesitas bajar costo. Aprox 100-150 h podrian moverse a backend-ssr con supervision (por ej. algunas partes del CRUD de Reasignacion, retroceso, storage de firma).

- **[QA-transversal / correcciones]** El modulo QA reserva 90 h (fullstack-ssr) para "correccion de observaciones levantadas por QA SAG y Unidad Usuaria". Es una reserva conservadora para cliente publico con QA interno; si la calidad inicial es alta y las HU llegan claras, esta partida puede rebajarse 30-50% (~40-50 h) sin exponerte.

- **[Scrum Master 160h en 8 meses]** ~5 h/semana de facilitacion pura de ceremonias. Es razonable pero podria fracccionarse (Scrum Master compartido con otro proyecto = -50% ~80h) si el partner tiene un pool de PMs.

- **[Docs y handover intensivos]** 128 h totales en docs (Wiki Azure DevOps + handover + docs funcional). +10-15% por exigencia de propiedad exclusiva del codigo por parte del SAG. Con IA se puede acelerar sustancialmente (agent-output marca 55% agilizable para wiki y docs funcional) — potencial de recuperar 40-60 h aca.

- **[Alta % AI-agilizable no aprovechada]** El agent-output identifica muchas tareas con 30-55% agilizable con IA (UIs Angular, boilerplate NodeJS, wiki, plantillas Gantt, informes QA). Suma total agilizable estimada: ~300 h. Si se ejecuta con esos niveles reales, el costo baja mas del gap de 73 UF.

- **[hito 30% final cash flow]** El hito 30% cubre solo QA formal + handover + docs. Es apropiado en % del esfuerzo real (18%), pero si SAG extiende aprobacion del hito 30% (comun en organismos publicos), impacta cash flow marginal. **No es un problema de viabilidad**, es de flujo de caja.

---

## Recomendaciones para ganar competitividad — cerrar el gap de -73 UF

**Formula:** margen = 1120 - 1.4286 × KLG. Para margen ≥ 0, se necesita **KLG ≤ 784 UF** (hoy es 835.20 UF). Diferencia: **51 UF menos de KLG** (~111 h menos, o rate mas bajo, o ratio partner mas bajo).

### Opcion 1 — Bajar horas (-111 h, -6.1%)

Reduccion concreta de 111 h sobre los 1822 h totales, sin comprometer alcance:

| Fuente | Justificacion | Horas |
|--------|---------------|------:|
| Reservas QA correcciones (-40 h) | 90h → 50h si HU llegan claras | 40 |
| Wiki + docs funcional con IA maximo (-40 h) | 55% agilizable declarado | 40 |
| Frontend Angular UIs boilerplate con IA (-20 h) | 40-45% agilizable en 5 UIs | 20 |
| Scrum Master facilitacion (-11 h) | 5%: uso IA para minutas/informes | 11 |
| **Total ahorro** | | **111 h** |

**Nuevo margen:** ~0.0% (viable pero justo). Combinar con Opcion 3 para mas colchon.

### Opcion 2 — Bajar rate KLG (USD 18.77/h)

Baja el rate de USD 20/h a **USD 18.77/h** (-6.15%). Efecto directo sobre margen KLG puro (no cambia esfuerzo).

**Riesgo:** erosiona el margen bruto de KLG. Mejor combinarlo con Opcion 4.

**Nuevo margen:** 0.0% justo.

### Opcion 3 — Renegociar ratio partner (34.1%)

Bajar ratio partner de **42.86% → 34.1% de KLG** (-8.76 pp).

**Justificacion:** este es un contrato con partner intermediario de Convenio Marco (no aporta soporte tecnico ni ambiente). El 42.86% (30% del limpio) del Excel C.UNIX aplica a contratos con mas servicio del partner. Aca su rol es puramente comercial + facturacion CM.

**Nuevo margen:** 0.0% justo.

### Opcion 4 — Combo recomendado (viable con colchon)

**Reduccion 5% horas (-90 h) + ratio partner 39% + AI aprovechada al 60% de su potencial**:

- KLG nuevo = 835.20 × 0.95 = 793.44 UF
- Partner = 0.39 × 793.44 = 309.44 UF
- Suma = 793.44 + 280 + 309.44 = 1382.88 UF
- **Margen = 17.12 UF (1.2%)** ✅ viable

**Con AI al 100% de su potencial:** +127 UF adicionales (9.1% margen) → **margen saludable**.

### Opcion 5 — All-in AI (mas agresivo)

Aprovechar al 100% las tareas AI-agilizables identificadas: aprox **300 h de reduccion** (~16% del total).

- Nuevas horas: ~1500 h
- KLG = 1500 × 20 × 0.02316 = **694.80 UF**
- Suma = 694.80 + 280 + 297.83 = 1272.63 UF
- **Margen = 127.37 UF (9.1%)** 🟢 saludable

**Requiere:** ejecucion disciplinada, tooling AI en pipeline (Copilot/Cursor/Claude Code en el equipo dev), y aprobacion humana rigurosa por seguridad — no todos los 300 h son recuperables en la practica.

---

## Recomendacion final

**Opcion 4 (combo)** es la mas defensiva:
1. -90h (5%) recortando reservas QA + docs con IA.
2. Renegociar partner a 39% (-3.86 pp).
3. Aprovechar AI al 60% en tareas ya identificadas.

Deja +1.2% de margen — **viable, con colchon minimo pero real**. Si el partner acepta 34% (Opcion 3 pura) sin necesidad de tocar horas ni AI, es la salida mas limpia.

Prioridad para decision del humano:
1. Confirmar con partner el ratio negociable (esta es la palanca menos disruptiva).
2. Si partner no baja de 42.86%, aplicar Opcion 4.
3. Descartar Opcion 2 (bajar rate KLG) salvo que sea imperativo por otra razon comercial.
