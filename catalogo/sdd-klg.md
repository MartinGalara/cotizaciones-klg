# SDD (Specification-Driven Development) — Método KLG

Este documento describe el método SDD que aplica KLG en sus proyectos de software (validado en Clarix y AdminProp). Es la referencia para el estimador cuando evalua el **escenario SDD** de cada licitacion, en paralelo al escenario tradicional.

---

## 1. Qué es SDD en KLG

SDD es un enfoque donde **primero se escribe una especificación formal completa y luego se implementa** siguiendo esa especificacion como fuente de verdad. Cuando el codigo diverge del SDD, **el SDD manda** — se corrige el codigo, no la spec.

En proyectos KLG maduros, cada dominio funcional tiene 4-7 SDDs organizados por capa:

| SDD | Contenido | Impacto en horas |
|---|---|---|
| `sdd_01_prd` | Problem Requirements Document — problema, use cases, MVP, restricciones | Reemplaza documento de vision + carta de proyecto |
| `sdd_02_domain_model` | Entidades + invariantes numeradas (RN-XX) + glosario | Tests salen directamente del SDD |
| `sdd_03_api_contracts` | Endpoints REST, JWT, errores, RBAC (contrato vinculante backend-frontend) | Tipos frontend auto-generados desde OpenAPI. Sin desincronizacion. |
| `sdd_04_nonfunctional` | Performance, seguridad, compliance, observabilidad | Requerimientos no funcionales tratados como first-class desde el inicio |
| `spec_data_model` | Modelo fisico (tablas, RLS, indices) | Migraciones + seed data generados desde el SDD |
| `spec_module_XX` | Un SDD por modulo funcional | Paralelismo real entre modulos |
| `sdd_infra_XXX` | Arquitectura cloud, deploy, observability | Deploy templates re-usables |

**Reglas operativas del método KLG:**
- Toda decision arquitectonica se registra numerada (Decision 1..N) con su fuente.
- Cambios en SDDs compartidos (contratos API, domain model, RNF) requieren coordinacion explicita.
- Un SDD tiene versionado semantico (1.0, 1.x, 2.0 = breaking).
- Antes de tocar codigo, se lee el SDD correspondiente. Sin excepcion.

---

## 2. Reduccion de horas por tipo de tarea

Estas son las tasas de reduccion **empiricas** que aplica KLG. Se usan para calcular el escenario SDD en las estimaciones.

### Tareas que reducen fuerte con SDD (40-70%)

| Tarea | Reduccion | Por que |
|---|---:|---|
| Documentacion tecnica | **60-80%** | Los SDDs SON la documentacion. Se re-formatean al template del cliente. |
| Tests unitarios | **50-70%** | RN-XX invariantes → tests uno a uno. |
| Tests de integracion | **40-60%** | Contratos API definidos → casos de prueba salen del SDD. |
| Desarrollo backend rutinario (CRUDs, endpoints simples) | **50-60%** | Scaffolding + validaciones + serializacion generadas desde spec. |
| Desarrollo frontend rutinario (formularios, tablas, CRUDs) | **50-60%** | Componentes generados desde tipos TS auto-generados de OpenAPI. |
| Boilerplate, scaffolding, migraciones simples | **60-80%** | Templates y generadores. |
| Diseno de API | **40-50%** | Contratos siguiendo un patron ya establecido. |
| Modelado de datos | **30-40%** | Entidades salen de SDD domain model; solo se ajustan indices y RLS. |

### Tareas que reducen medio con SDD (20-40%)

| Tarea | Reduccion | Por que |
|---|---:|---|
| Analisis funcional / levantamiento | **10-20%** | Mejor estructura desde el inicio, pero requiere igual entrevistas y validacion humana. |
| Arquitectura / diseno tecnico | **25-40%** | Templates de decisiones arquitectonicas ya definidos. |
| Desarrollo backend con logica compleja | **25-40%** | La logica de negocio sigue siendo humana; SDD acelera lo circundante. |
| Desarrollo frontend con UX especifica | **25-40%** | Componentes visuales custom siguen siendo humanos. |
| Refactor / limpieza | **30-50%** | IA acelera transformaciones mecanicas. |

### Tareas que reducen poco con SDD (0-15%)

| Tarea | Reduccion | Por que |
|---|---:|---|
| UX research (entrevistas, personas, journey maps) | **0-10%** | 100% humano. |
| Coordinacion con contrapartes / reuniones | **0-5%** | 100% humano. |
| Gestion de proyecto / Scrum Master | **0-10%** | IA solo asiste en minutas e informes. |
| QA formal del cliente (iteraciones con QA interno del organismo) | **5-15%** | Depende del cliente, no de KLG. |
| Migracion de datos legacy | **10-20%** | Datos reales requieren analisis humano. |
| Integraciones con sistemas externos sin docs | **10-15%** | Trial-and-error contra el sistema real, no aceleraciones automaticas. |
| Capacitacion de usuarios finales | **0-10%** | Sesiones humanas. |
| Handover / transferencia formal | **10-25%** | Documentacion se acelera; sesiones humanas no. |
| Puesta en produccion / despliegue final | **5-15%** | Requiere coordinacion real con equipos de infra del cliente. |

### Reduccion por tipo de licitacion (rango del TOTAL de horas)

| Perfil de licitacion | Reduccion total tipica |
|---|---:|
| Desarrollo greenfield con dominio claro | **35-45%** |
| Rediseno + migracion de dominio conocido | **25-35%** |
| Mantencion evolutiva sobre sistema existente | **20-30%** |
| Integracion con legacy sin docs | **15-25%** |
| Prototipado / diseno sin construccion productiva | **20-30%** |

---

## 3. Bloqueantes SDD — que buscar en el pliego

El estimador debe leer el pliego y detectar clausulas que impidan o restrinjan el uso del método SDD. Estos son los 5 bloqueantes reales, ordenados por impacto:

### Bloqueantes DUROS (SDD no aplica)

**B1. Prohibicion explicita de IA generativa externa**
- Frases tipicas: "no se podra utilizar herramientas de IA generativa externas que impliquen transferencia de informacion institucional", "prohibicion de servicios de terceros para procesamiento de datos", "modelos de lenguaje externos".
- Ley 21.719 de Datos Personales Chile puede motivar clausulas asi.
- **Efecto:** SDD queda restringido a IA hosteada por KLG (Ollama local, etc.) — el ahorro cae ~50% del ahorro previsto.

**B2. Auditoria formal de codigo por auditores externos**
- Frases: "auditoria de codigo por consultora externa", "revision manual linea a linea del codigo entregado".
- **Efecto:** codigo SDD-generado puede requerir intervencion humana adicional para adaptarse a patrones especificos del auditor. Ahorro cae ~30%.

### Bloqueantes SUAVES (SDD aplica con restricciones)

**B3. Documentacion obligatoria en plantillas institucionales**
- Frases: "documentacion siguiendo plantilla institucional", "manual en formato del cliente", "informes segun Anexo Y".
- **Efecto:** el SDD sigue siendo el borrador de trabajo, pero se re-formatea al final. Ahorro se conserva ~90%.

**B4. Metodologia especifica obligatoria**
- Frases: "metodologia Scrum obligatoria", "gestion por RUP", "PMI".
- **Efecto:** SDD encaja como "artefactos de diseno" dentro de la metodologia declarada. Ahorro se conserva ~95%.

**B5. Confidencialidad estricta de informacion institucional**
- Frases: "informacion confidencial", "prohibicion de compartir con terceros".
- **Efecto:** si aplica SOLO a datos productivos (comun): sin impacto en SDD. Si aplica a specs y codigo: obliga a IA local (similar a B1 pero mas leve).

### Estados de viabilidad SDD

- **`viable`** — sin bloqueantes duros. Ahorro completo aplicable.
- **`restringido`** — hay bloqueantes suaves (B3, B4, B5). Ahorro se aplica al 90-95%.
- **`no-aplica`** — hay bloqueantes duros (B1, B2). Ahorro cae al 30-50% del previsto o se descarta SDD.

---

## 4. Como el estimador aplica esto

Cuando el subagent `estimador-klg` procesa un pliego:

1. **Detecta bloqueantes SDD** — busca las frases del punto 3 en `docs-normalizados/*.md`. Rellena el campo `bloqueantes_sdd` con las clausulas encontradas (verbatim, con cita de la seccion). Fija `sdd_viabilidad` en base a lo detectado.

2. **Por cada tarea, asigna `sdd_reduccion_pct`** — usando la tabla del punto 2. El % refleja **cuanto se reduce la tarea con SDD**, condicionado por el estado de viabilidad global (si es `restringido`, se multiplica el % por 0.9-0.95; si es `no-aplica`, por 0.3-0.5).

3. **El pipeline downstream** calcula 2 escenarios:
   - **Tradicional:** con horas originales.
   - **SDD:** con horas reducidas por `sdd_reduccion_pct`.

Ambos escenarios se muestran side-by-side en la estimacion interna, con su propio margen competitivo. El semaforo se muestra doble: `tradicional: X% / SDD: Y%`.

---

## 5. Regla dorada del estimador

**Nunca inflar la reduccion.** Si dudas entre 40% y 50% de reduccion para una tarea, usa 40%. El escenario SDD debe ser **defendible y ejecutable**, no aspiracional. Si no podes justificar el numero apuntando a una tabla del punto 2, poner cero.
