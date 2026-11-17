# Estimacion interna KLG — subsecretaria-culturas-chile

**Fecha:** 2026-09-21
**Modelo comercial detectado:** proyecto
**Moneda original de la licitacion:** UF
**Tipo de cambio usado:** 2026-09-21

> ⚠ **SANITY CHECK PRESUPUESTO FALLADO**
>
> Suma comprometida (1038.67 UF, 138.5%) supera el techo del pliego (750.00). La formula no cierra — KLG + impuestos + partner (a ratio configurado) excede lo disponible.

## Resumen ejecutivo

Renovacion del Sistema de Gestion del Registro de Especialistas para la Subsecretaria de las Culturas y las Artes (Chile). Alcance efectivo: Etapa 1 (Registro, Convocatoria y Postulacion) con auth ClaveUnica (OIDC), integracion a servicio de pension de alimentos, RBAC, auditoria y stack React+PHP sobre Docker/GitLab CI/CD. Plazo agresivo (40 dias habiles) y presupuesto UF 750 hacen el proyecto economicamente ajustado; SDD aplica y ayuda a comprimir horas de desarrollo rutinario y documentacion.

## Totales estimados por KLG

| Concepto | Bajo | Alto | Compromiso al partner |
|---|---|---|---|
| Horas hombre | 976 | 1684 | 976 |
| Horas con IA | 670 | 1156 | — |
| USD KLG al partner | $19520.00 | $33680.00 | — |
| Costo interno estimado | $12688.00 | $21892.00 | — |
| Monto en UF | 456.48 | 787.62 | — |


## Vigencia

- Meses de desarrollo: **2**
- Meses de garantia tecnica: **12**
- Fecha limite del contrato: **2026-11-27**


## Ahorro por IA (tareas agilizables)

- **Gestion de proyecto y coordinacion / Carta Gantt, plan de actividades, metodologia agil, definicion de equipo y roles (entregable inicial)**: 30.0% agilizable — Templates de plan y Gantt asistidos
- **Gestion de proyecto y coordinacion / Reuniones de seguimiento, demos por sprint, minutas y coordinacion con TIC/Fomento/Gabinete**: 15.0% agilizable — Minutas automatizadas
- **Analisis funcional y diseño de solucion / Levantamiento AS IS y TO BE, entrevistas con Depto Fomento, definicion de procesos institucionales**: 20.0% agilizable — Estructuracion de hallazgos con IA
- **Analisis funcional y diseño de solucion / Requerimientos funcionales y no funcionales, historias de usuario, reglas de negocio**: 40.0% agilizable — Redaccion de HU y RN asistida
- **Analisis funcional y diseño de solucion / Arquitectura tecnica React+PHP + diseño de API RESTful + modelo de datos**: 30.0% agilizable — Templates de arquitectura
- **Infraestructura, contenedores y CI/CD / Docker + Docker Compose para React/PHP+Nginx, config de servicios y variables**: 40.0% agilizable — Templates Dockerfile/compose
- **Infraestructura, contenedores y CI/CD / Pipeline GitLab CI/CD (build, tests, validaciones, deploy a dev/qa/prod)**: 40.0% agilizable — Boilerplate .gitlab-ci.yml generado
- **Infraestructura, contenedores y CI/CD / Configuracion de 3 ambientes (dev/qa/prod) y estrategia de ramas/tags**: 30.0% agilizable — 
- **Autenticacion y autorizacion / Integracion Clave Unica (SSO OIDC/OAuth2) — flujos, callbacks, refresh, manejo de sesion**: 15.0% agilizable — Documentacion de ClaveUnica requiere lectura humana; IA ayuda en scaffolding OIDC
- **Autenticacion y autorizacion / Registro alternativo por email + verificacion + bloqueo de duplicados por RUT/DNI**: 40.0% agilizable — CRUD estandar con verificacion mail
- **Autenticacion y autorizacion / JWT (Sanctum / TymonJWT) + rate limiting + CORS + guards frontend**: 40.0% agilizable — Patrones bien conocidos
- **Autenticacion y autorizacion / RBAC — perfiles postulante/funcionario/seleccionador + permisos + guardas backend**: 30.0% agilizable — Reglas de permisos especificas
- **Registro de especialistas / Modelo de especialista (chileno/extranjero, con/sin RUT), validaciones de identidad y duplicados**: 30.0% agilizable — 
- **Registro de especialistas / Ficha personal/profesional/administrativa (datos, direccion, discapacidad, etc.)**: 45.0% agilizable — Formularios y validaciones estandar
- **Registro de especialistas / Adjunto de documentos digitales (certificados, antecedentes) con storage seguro**: 40.0% agilizable — Patron upload seguro
- **Registro de especialistas / Mantenedor de perfiles/palabras clave y asignacion multiple a especialistas**: 45.0% agilizable — CRUD + M:N con tags
- **Gestion de convocatorias / Modelo y CRUD de fondos, lineas y modalidades**: 45.0% agilizable — CRUD anidado clasico
- **Gestion de convocatorias / Configuracion de periodos, activacion/desactivacion, requisitos minimos y reglas por convocatoria**: 25.0% agilizable — Reglas dinamicas de negocio
- **Gestion de convocatorias / UI de administracion de convocatorias (frontend)**: 40.0% agilizable — Formularios y tablas
- **Gestion de postulaciones / Formulario dinamico de postulacion con campos y validaciones por fondo/linea/modalidad**: 25.0% agilizable — Motor de forms dinamicos requiere criterio
- **Gestion de postulaciones / Maquina de estados de postulacion (POSTULADO, EN REVISION, NO ADMITIDO, PRESELECCIONADO, SELECCIONADO, DESHABILITADA) con reglas de transicion**: 20.0% agilizable — Logica de negocio central
- **Gestion de postulaciones / Regla anti-duplicado (una postulacion por combinacion fondo/linea/modalidad por convocatoria)**: 30.0% agilizable — 
- **Gestion de postulaciones / Adjunto de nuevos documentos a la postulacion (solo estado POSTULADO)**: 40.0% agilizable — 
- **Gestion de postulaciones / UI de postulante: postular, editar, ver estado (solo lectura post revision)**: 30.0% agilizable — UX especifica del postulante
- **Administracion del sistema / Gestion de usuarios internos y roles/permisos**: 45.0% agilizable — CRUD estandar
- **Administracion del sistema / Configuracion de parametros del sistema**: 45.0% agilizable — 
- **Administracion del sistema / Inhabilitar/habilitar postulante con cascada a postulaciones (DESHABILITADA)**: 25.0% agilizable — Regla de cascada
- **Integracion pension de alimentos / Integracion con servicio institucional/registro publico de deuda de pension de alimentos (consulta por RUT + logica de inhabilitacion)**: 15.0% agilizable — Documentacion externa a validar; parte manual
- **Auditoria y trazabilidad / Registro de auditoria (usuario, fecha, accion, registro afectado, estado anterior/nuevo) transversal**: 40.0% agilizable — Patron audit trail conocido
- **Auditoria y trazabilidad / Consulta de auditoria para usuarios autorizados (UI + filtros)**: 45.0% agilizable — Tabla + filtros
- **Seguridad OWASP ASVS / Hardening: hashing, TLS, headers, sanitizacion, prevencion SQLi/XSS/CSRF, gestion de secretos**: 30.0% agilizable — Checklists automatizables
- **Seguridad OWASP ASVS / SAST + reporte de codigo limpio (Altas/Criticas)**: 30.0% agilizable — Herramientas SAST estandar
- **Seguridad OWASP ASVS / Pentest / ethical hacking + remediaciones**: 10.0% agilizable — Pentest manual
- **QA y testing / Plan de pruebas y casos de prueba funcional**: 40.0% agilizable — Generacion asistida de casos
- **QA y testing / Tests unitarios backend (Laravel/Symfony)**: 50.0% agilizable — Tests repetitivos
- **QA y testing / Tests E2E de flujos criticos (registro, postulacion, admin)**: 30.0% agilizable — Scripts Playwright/Cypress
- **QA y testing / Setup fixtures + seed data**: 40.0% agilizable — 
- **QA y testing / Iteraciones con QA/contraparte del cliente**: 10.0% agilizable — Coordinacion humana
- **Documentacion tecnica y transferencia / Documentacion tecnica (arquitectura, modelo de datos, API, despliegue) — ampliada por exigencia de transferencia de codigo + IP**: 55.0% agilizable — Redaccion tecnica asistida; incluye ~15% adicional por transferencia obligatoria
- **Documentacion tecnica y transferencia / Manuales de operacion, administracion y de usuario**: 55.0% agilizable — Manual asistido con IA
- **Documentacion tecnica y transferencia / Documentacion de integraciones (ClaveUnica, pension alimentos)**: 45.0% agilizable — 
- **Documentacion tecnica y transferencia / Handover formal + capacitacion tecnica al equipo TIC (habilitar operacion autonoma)**: 15.0% agilizable — Sesiones humanas
- **Puesta en produccion y estabilizacion / Plan de despliegue, validacion productiva, informe de puesta en marcha**: 25.0% agilizable — Coordinacion con infra cliente
- **Puesta en produccion y estabilizacion / Estabilizacion 30 dias corridos: atencion de incidentes, correcciones y ajustes**: 20.0% agilizable — Analisis de incidentes reales


Reduccion total estimada: **306h** (bajo) / **528h** (alto).

## Sugerencias de precio al partner

Rangos en USD sobre el precio base KLG:

| Margen | USD bajo | USD alto |
|---|---|---|
| +15% | $22448.00 | $38732.00 |
| +20% | $23424.00 | $40416.00 |
| +25% | $24400.00 | $42100.00 |


## Analisis competitivo del precio del pliego

**Modelo:** aplicamos la formula del partner (ratio fijo sobre lo que le paga a KLG). Del techo del pliego se descuentan KLG (horas promedio × rate × TC), impuestos e importe del partner. Lo que sobra es el **margen competitivo** — cuanto podemos bajar el precio de la oferta y seguir cerrando los numeros con la formula pactada.

**Horas KLG (promedio):** 1330 h ≡ **622.05 UF** al rate KLG × TC vigente.

| Concepto | Valor (UF) | % del total |
|---|---:|---:|
| Total de la licitacion | 750.00 | 100.0% |
| — KLG (horas promedio × rate) | 622.05 | 82.9% |
| — Impuestos (20% del total) | 150.00 | 20.0% |
| — Partner (42.9% de KLG) | 266.61 | 35.5% |
| = **Suma comprometida** | **1038.67** | **138.5%** |
| = **Margen competitivo** | **-288.67** | **-38.5%** |

Sin margen competitivo: la suma KLG + impuestos + partner (138.5%) supera el 100% del techo del pliego. Descartar u obtener descuento del partner.

_TC USD → UF: 0.0234._



## Analisis competitivo — Escenario SDD (Specification-Driven Development)

**Metodo:** aplicamos el metodo SDD KLG (ver `catalogo/sdd-klg.md`): SDDs formales por dominio → codigo generado + verificado desde spec → docs son los SDDs mismos. La reduccion se aplica **tarea por tarea** en base al campo `sdd_reduccion_pct` que el estimador asigna, condicionado por bloqueantes del pliego.

**Estado de viabilidad SDD:** `viable` (factor de ahorro aplicable: **100%**)

**Bloqueantes detectados en el pliego:**
- B4 (leve): metodologia agil obligatoria — SDD encaja como artefactos de diseño dentro de la metodologia agil, sin perdida significativa de ahorro (fuente: TDR seccion 3.c y 5.1.a)


### Comparativa Tradicional vs SDD

| Concepto | Tradicional | SDD | Ahorro |
|---|---:|---:|---:|
| Horas KLG (promedio) | 1330 h | 859 h | **-471 h (35.4%)** |
| KLG en UF | 622.05 | 401.95 | -220.10 |
| Suma comprometida | 1038.67 (138.5%) | 724.22 (96.6%) | — |
| **Margen competitivo** | **-288.67 (-38.5%)** | **25.78 (3.4%)** | — |

### Descomposicion del escenario SDD

| Concepto | Valor (UF) | % del total |
|---|---:|---:|
| Total de la licitacion | 750.00 | 100.0% |
| — KLG SDD (horas reducidas × rate) | 401.95 | 53.6% |
| — Impuestos (20% del total) | 150.00 | 20.0% |
| — Partner (42.9% de KLG SDD) | 172.28 | 23.0% |
| = **Suma comprometida SDD** | **724.22** | **96.6%** |
| = **Margen competitivo SDD** | **25.78** | **3.4%** |

Escenario SDD con margen minimo (3.4%). Cierra apenas — cualquier oferta competitiva similar te saca de la ecuacion.

### Semaforo doble

- **Tradicional:** -38.5% margen — no viable
- **SDD:** 3.4% margen — minimo

_Nota del estimador sobre SDD:_ SDD aplica plenamente: no hay prohibicion de IA generativa, no hay auditoria formal externa linea-a-linea de codigo, no hay plantilla institucional obligatoria de documentacion (solo contenido minimo). Palancas SDD mas fuertes en este pliego: documentacion tecnica (que ademas se amplia por transferencia obligatoria de IP), tests unitarios derivados de RN de las postulaciones, CRUDs de convocatorias/perfiles/usuarios generados desde spec, y componentes frontend auto-generados desde tipos OpenAPI. Perfil greenfield con dominio claro → reduccion total esperada en el rango 35-40% del escenario tradicional.



## Viabilidad

- **Numerica (rate vs costo):** viable
- **Cualitativa (subagent):** ajustado
  - Razones: Presupuesto UF 750 (aprox USD 32k) y plazo de 40 dias habiles calzan de manera muy ajustada con el alcance declarado. Con horas del rango bajo y aplicando escenario SDD, entra dentro del margen minimo del 25%. Sin SDD y con horas del rango alto, el proyecto queda debajo del piso de viabilidad. No hay presencialidad exigida (chequeado: TDR solo describe integraciones tecnicas, gobernanza documental y transferencia de conocimiento; ninguna clausula de reuniones presenciales ni instalacion en dependencias del cliente).
  - Sugerencias: Cerrar Etapa 1 como scope contractual explicito antes de firmar. Negociar Etapa 2 como fase separada. Confirmar que integraciones (ClaveUnica + pension alimentos) tengan documentacion disponible antes de arranque para evitar retrabajo. Apalancar SDD desde el dia 0 para acelerar CRUDs, tests y documentacion tecnica.
  

## Supuestos (visibles al partner)

- Alcance efectivo cotizado: Etapa 1 (Registro, Convocatoria y Postulacion). Etapa 2 (evaluacion/seleccion) queda fuera del monto UF 750 y se aborda como fase posterior contratada por separado.
- Cliente proveera credenciales de integracion con ClaveUnica (produccion y sandbox) dentro de los primeros 5 dias habiles.
- El servicio de consulta de deuda de pension de alimentos esta disponible via API institucional documentada.
- Cliente aporta GitLab institucional operativo y ambientes dev/qa/prod con acceso remoto habilitado desde inicio.
- Todas las reuniones (levantamiento, demos, seguimiento) se realizan por Microsoft Teams o Google Meet. No hay presencial requerido.
- Se entrega transferencia completa de codigo fuente + IP al cierre, con documentacion tecnica ampliada para habilitar operacion autonoma del equipo TIC.
- Metodologia agil segun ceremonias razonables (sprints cortos, demos, backlog), sin exigencia de framework Scrum estricto.
- Contraparte funcional (Departamento de Fomento) disponible para validaciones semanales en ventana acordada.


## Supuestos internos KLG (no compartidos)

- Presupuesto UF 750 (~USD 32k) es muy ajustado para el alcance completo declarado. Solo entra Etapa 1; Etapa 2 y siguientes deben negociarse aparte.
- Aplicar escenario SDD para comprimir horas en documentacion, CRUDs y tests. Sin SDD el proyecto queda debajo del margen minimo (25%).
- Convenio Marco 2234535 puede aplicar tramo de descuento adicional — restar antes de calcular margen final.
- Estabilizacion 30 dias corridos + garantia 1 año post entrega es carga recurrente KLG no facturable directa; distribuir en overhead.
- Transferencia de codigo fuente + IP + capacitacion agresiva reduce chance de mantencion evolutiva posterior con este cliente.


## Riesgos (visibles al partner)

- Plazo agresivo: 40 dias habiles para levantamiento + diseño + desarrollo + QA + puesta en produccion es apretado. Cualquier demora en definiciones de negocio comprime QA y estabilizacion.
- Formulario de postulacion dinamico por fondo/linea/modalidad puede escalar en complejidad segun reglas reales — a validar en levantamiento.
- Integracion con servicio de deuda de pension de alimentos depende de disponibilidad y calidad de documentacion del servicio institucional.
- Pentest y SAST podrian gatillar remediaciones no previstas si el alcance de vulnerabilidades es amplio.
- Fecha objetivo (proceso 2027) presiona por priorizacion agresiva sobre alcance minimo funcional.


## Riesgos internos KLG (no compartidos)

- Rentabilidad marginal: con horas del rango bajo y aplicando SDD, el margen operativo real cae al piso del 25%. Cualquier desvio en integraciones o remediacion pentest lo pone en rojo.
- Cliente exige guia de continuidad tecnologica sin dependencia del proveedor → no hay ancla comercial post-entrega.
- Etapa 2 mencionada pero no incluida: riesgo que el cliente presione durante Etapa 1 para incluir features de evaluacion/seleccion sin recontratacion.
- Estabilizacion 30 dias corridos + garantia 1 año implican dedicacion residual que debe reservarse; no facturable en el hito.
- TDR menciona 'brechas tecnicas y funcionales que impidieron el despliegue completo' de la solucion previa CDC 2024 — sugerente de retrabajo o expectativas altas sobre calidad del entregable.


## Transferencia de codigo fuente / IP

> El contrato exige transferencia de código fuente y propiedad intelectual al cliente al finalizar.
>
> **Impacto en estimacion:** mayor esfuerzo de documentacion tecnica, handover formal y capacitacion (~+10-15% en modulos de documentacion y capacitacion).
