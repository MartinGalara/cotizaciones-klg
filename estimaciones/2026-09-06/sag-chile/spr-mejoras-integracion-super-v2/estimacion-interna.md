# Estimacion interna KLG — sag-chile

**Fecha:** 2026-09-06
**Modelo comercial detectado:** proyecto
**Moneda original de la licitacion:** UF
**Tipo de cambio usado:** 2026-09-06

> ⚠ **SANITY CHECK PRESUPUESTO FALLADO**
>
> Suma comprometida (1482.37 UF, 105.9%) supera el techo del pliego (1400.00). La formula no cierra — KLG + impuestos + partner (a ratio configurado) excede lo disponible.

## Resumen ejecutivo

Desarrollo de 8 mejoras funcionales sobre el Sistema de Subdivision de Predios Rusticos (SPR) del SAG, incluyendo integracion con la plataforma SUPER, nuevo SSO institucional, firma electronica de resoluciones, integracion con mecanismo de IA proporcionado por el SAG y validacion de pagos contra Portal de Pagos. Stack impuesto: NodeJS + Angular + SQL Server + microservicios en Kubernetes, gestionado en Azure DevOps del SAG. Metodologia agil (Scrum) obligatoria. Plazo 8 meses, dos hitos (70/30). Presupuesto 1400 UF IVA incluido.

## Totales estimados por KLG

| Concepto | Bajo | Alto | Compromiso al partner |
|---|---|---|---|
| Horas hombre | 1424 | 2262 | 1424 |
| Horas con IA | 1078 | 1705 | — |
| USD KLG al partner | $28480.00 | $45240.00 | — |
| Costo interno estimado | $18512.00 | $29406.00 | — |
| Monto en UF | 650.30 | 1032.99 | — |


## Vigencia

- Meses de desarrollo: **8**


## Ahorro por IA (tareas agilizables)

- **A. Integracion SPR - SUPER / Analisis funcional de estados, secuencialidad y responsables SUPER; lineamientos SAG**: 20.0% agilizable — IA ayuda a estructurar mapping de estados; validacion humana con SAG
- **A. Integracion SPR - SUPER / Diseno de contratos API de integracion (OpenAPI) SPR<->SUPER**: 40.0% agilizable — OpenAPI + tipos generados
- **A. Integracion SPR - SUPER / Implementacion microservicio de integracion (envio de estados, actualizacion de avance)**: 30.0% agilizable — Boilerplate y serializacion asistidos
- **A. Integracion SPR - SUPER / Envio del acto administrativo final firmado a SUPER (payload + evidencia)**: 20.0% agilizable — Logica de negocio y validaciones custom
- **A. Integracion SPR - SUPER / Consistencia y trazabilidad de la informacion intercambiada (retries, idempotencia, logs)**: 30.0% agilizable — Patrones conocidos
- **A. Integracion SPR - SUPER / Ajustes en front SPR para reflejar estados/avance interoperables**: 40.0% agilizable — Componentes Angular estandar
- **A. Integracion SPR - SUPER / Pruebas de integracion end-to-end contra ambientes SUPER (mock/QA)**: 20.0% agilizable — Casos de prueba semi-automaticos
- **B. Cambio de mecanismo de autenticacion institucional (SSO) / Analisis del nuevo IdP institucional SAG y mapeo con perfiles/permisos existentes**: 20.0% agilizable — Doc oficial
- **B. Cambio de mecanismo de autenticacion institucional (SSO) / Implementacion de flujo SSO (OAuth/SAML) en backend NodeJS**: 40.0% agilizable — Libs establecidas
- **B. Cambio de mecanismo de autenticacion institucional (SSO) / Ajustes en frontend Angular (login, callback, refresh, guards)**: 40.0% agilizable — Boilerplate Angular
- **B. Cambio de mecanismo de autenticacion institucional (SSO) / Migracion y compatibilidad con perfiles y permisos vigentes; continuidad operativa**: 20.0% agilizable — Analisis case-by-case
- **B. Cambio de mecanismo de autenticacion institucional (SSO) / Pruebas funcionales y de seguridad del nuevo SSO**: 20.0% agilizable — 
- **C. Reasignacion de solicitudes entre funcionarios / Diseno funcional y modelo de datos (motivo, historico, actor, timestamp)**: 30.0% agilizable — 
- **C. Reasignacion de solicitudes entre funcionarios / Endpoint reasignacion + validaciones de rol/permiso**: 40.0% agilizable — CRUD guiado
- **C. Reasignacion de solicitudes entre funcionarios / Registro de auditoria y trazabilidad del cambio**: 40.0% agilizable — 
- **C. Reasignacion de solicitudes entre funcionarios / UI Angular: modal reasignacion, listado de reasignaciones, filtros**: 40.0% agilizable — Componentes tabla/form estandar
- **C. Reasignacion de solicitudes entre funcionarios / Pruebas funcionales**: 20.0% agilizable — 
- **D. Generacion y firma electronica de resoluciones / Analisis del flujo (generacion, revision, aprobacion, firma, almacenamiento)**: 20.0% agilizable — 
- **D. Generacion y firma electronica de resoluciones / Motor de generacion documental (plantillas + merge de datos)**: 30.0% agilizable — Templating asistido
- **D. Generacion y firma electronica de resoluciones / Workflow de revision/aprobacion con estados y roles**: 25.0% agilizable — 
- **D. Generacion y firma electronica de resoluciones / Integracion con servicio de firma electronica institucional (FirmaGob / equivalente SAG)**: 15.0% agilizable — Integracion legacy con particularidades
- **D. Generacion y firma electronica de resoluciones / Almacenamiento seguro del documento firmado + trazabilidad completa**: 30.0% agilizable — 
- **D. Generacion y firma electronica de resoluciones / UI Angular: bandeja de resoluciones, editor, botones revision/firma**: 35.0% agilizable — Componentes semicomplejos
- **D. Generacion y firma electronica de resoluciones / Pruebas funcionales del ciclo completo generacion-firma-descarga**: 20.0% agilizable — 
- **E. Retroceso de solicitudes a etapa anterior / Diseno funcional del retroceso controlado (etapas, motivos, autorizaciones)**: 25.0% agilizable — 
- **E. Retroceso de solicitudes a etapa anterior / Endpoint retroceso + validaciones de integridad + motivo**: 35.0% agilizable — 
- **E. Retroceso de solicitudes a etapa anterior / Historial de actuaciones (append-only, versionado del estado)**: 30.0% agilizable — 
- **E. Retroceso de solicitudes a etapa anterior / UI Angular: dialogo de retroceso, seleccion de etapa, motivo obligatorio**: 40.0% agilizable — 
- **E. Retroceso de solicitudes a etapa anterior / Pruebas funcionales y regresion del flujo global de estados**: 20.0% agilizable — 
- **F. Restriccion / optimizacion visualizacion de auditoria / Analisis de performance actual y definicion de politica de acceso a auditoria**: 20.0% agilizable — 
- **F. Restriccion / optimizacion visualizacion de auditoria / Optimizacion consulta (indices, paginacion, filtros server-side, particionado)**: 25.0% agilizable — 
- **F. Restriccion / optimizacion visualizacion de auditoria / Ajustes UI para filtros + paginacion + control de acceso**: 40.0% agilizable — 
- **F. Restriccion / optimizacion visualizacion de auditoria / Pruebas de carga sobre volumen historico**: 10.0% agilizable — 
- **G. Validacion documental mediante IA (mecanismo SAG) / Analisis del mecanismo IA provisto por el SAG (contratos, formatos, seguridad)**: 15.0% agilizable — Documentacion probablemente escasa
- **G. Validacion documental mediante IA (mecanismo SAG) / Cliente de integracion (envio de documentos, recepcion de resultado)**: 25.0% agilizable — 
- **G. Validacion documental mediante IA (mecanismo SAG) / Procesamiento de resultado, incorporacion al flujo de tramitacion**: 25.0% agilizable — 
- **G. Validacion documental mediante IA (mecanismo SAG) / Registro y trazabilidad de validaciones (auditoria)**: 30.0% agilizable — 
- **G. Validacion documental mediante IA (mecanismo SAG) / UI Angular: mostrar resultado de validacion IA en la HU asociada**: 35.0% agilizable — 
- **G. Validacion documental mediante IA (mecanismo SAG) / Pruebas funcionales con documentos reales/simulados**: 15.0% agilizable — 
- **H. Registro y validacion de pagos manuales (SPS + Portal de Pagos) / Analisis funcional del flujo SPS y contrato con Portal de Pagos**: 20.0% agilizable — 
- **H. Registro y validacion de pagos manuales (SPS + Portal de Pagos) / Integracion con Portal de Pagos (consulta estado SPS)**: 20.0% agilizable — Integracion legacy sin docs profundas
- **H. Registro y validacion de pagos manuales (SPS + Portal de Pagos) / Endpoint registro de pago manual + validaciones (existe, corresponde, pagada)**: 35.0% agilizable — 
- **H. Registro y validacion de pagos manuales (SPS + Portal de Pagos) / Transicion automatica a etapa recepcion cuando el pago se valida**: 30.0% agilizable — 
- **H. Registro y validacion de pagos manuales (SPS + Portal de Pagos) / UI Angular: formulario ingreso SPS + feedback de validacion**: 40.0% agilizable — 
- **H. Registro y validacion de pagos manuales (SPS + Portal de Pagos) / Pruebas funcionales end-to-end con Portal de Pagos QA**: 15.0% agilizable — 
- **Overhead de proyecto (setup, kick off, ceremonias, coordinacion) / Reunion tecnica inicial + revision Guia de Desarrollo SAG + kick off**: 10.0% agilizable — 
- **Overhead de proyecto (setup, kick off, ceremonias, coordinacion) / Setup del proyecto en Azure DevOps (repos, pipelines, Wiki, tableros)**: 40.0% agilizable — Templates SAG existentes
- **Overhead de proyecto (setup, kick off, ceremonias, coordinacion) / Carta Gantt y planificacion general de Sprints**: 25.0% agilizable — 
- **Overhead de proyecto (setup, kick off, ceremonias, coordinacion) / Scrum Master: ceremonias (planning, daily, review, retro) durante 8 meses**: 5.0% agilizable — Minutas asistidas
- **Overhead de proyecto (setup, kick off, ceremonias, coordinacion) / Coordinacion tecnica con QA SAG y contrapartes (backlog, refinamiento)**: 10.0% agilizable — 
- **Aseguramiento de calidad (QA propio proveedor) / Plan de Pruebas maestro + estrategia QA**: 30.0% agilizable — Templates reutilizables
- **Aseguramiento de calidad (QA propio proveedor) / Diseno y ejecucion de casos por sprint (funcional + regresion)**: 25.0% agilizable — Casos derivados de HU
- **Aseguramiento de calidad (QA propio proveedor) / Matriz de trazabilidad HU-CA-CP + informes por sprint**: 40.0% agilizable — Semi-automatico
- **Aseguramiento de calidad (QA propio proveedor) / Coordinacion con QA interno SAG (defectos, retesting)**: 10.0% agilizable — 
- **Documentacion, despliegue y garantia / Documentacion tecnica (arquitectura, API, base de datos) en Wiki Azure DevOps**: 50.0% agilizable — Docs asistidas
- **Documentacion, despliegue y garantia / Documentacion funcional, configuracion, despliegue y rollback**: 45.0% agilizable — 
- **Documentacion, despliegue y garantia / Handover formal + sesiones de traspaso al equipo SAG (transferencia codigo fuente + IP)**: 10.0% agilizable — Sesiones humanas
- **Documentacion, despliegue y garantia / Apoyo al paso a produccion (deploy en infra SAG) y ventana de estabilizacion**: 15.0% agilizable — 
- **Documentacion, despliegue y garantia / Reserva de garantia (correccion de bugs post-entrega)**: 25.0% agilizable — 


Reduccion total estimada: **346h** (bajo) / **557h** (alto).

## Sugerencias de precio al partner

Rangos en USD sobre el precio base KLG:

| Margen | USD bajo | USD alto |
|---|---|---|
| +15% | $32752.00 | $52026.00 |
| +20% | $34176.00 | $54288.00 |
| +25% | $35600.00 | $56550.00 |


## Analisis competitivo del precio del pliego

**Modelo:** aplicamos la formula del partner (ratio fijo sobre lo que le paga a KLG). Del techo del pliego se descuentan KLG (horas promedio × rate × TC), impuestos e importe del partner. Lo que sobra es el **margen competitivo** — cuanto podemos bajar el precio de la oferta y seguir cerrando los numeros con la formula pactada.

**Horas KLG (promedio):** 1843 h ≡ **841.64 UF** al rate KLG × TC vigente.

| Concepto | Valor (UF) | % del total |
|---|---:|---:|
| Total de la licitacion | 1400.00 | 100.0% |
| — KLG (horas promedio × rate) | 841.64 | 60.1% |
| — Impuestos (20% del total) | 280.00 | 20.0% |
| — Partner (42.9% de KLG) | 360.73 | 25.8% |
| = **Suma comprometida** | **1482.37** | **105.9%** |
| = **Margen competitivo** | **-82.37** | **-5.9%** |

Sin margen competitivo: la suma KLG + impuestos + partner (105.9%) supera el 100% del techo del pliego. Descartar u obtener descuento del partner.

_TC USD → UF: 0.0228._



## Analisis competitivo — Escenario SDD (Specification-Driven Development)

**Metodo:** aplicamos el metodo SDD KLG (ver `catalogo/sdd-klg.md`): SDDs formales por dominio → codigo generado + verificado desde spec → docs son los SDDs mismos. La reduccion se aplica **tarea por tarea** en base al campo `sdd_reduccion_pct` que el estimador asigna, condicionado por bloqueantes del pliego.

**Estado de viabilidad SDD:** `no-aplica` (factor de ahorro aplicable: **40%**)

**Bloqueantes detectados en el pliego:**
- B1: prohibicion explicita de enviar codigo fuente propietario, datos sensibles o secretos del SAG a herramientas de IA publicas o no aprobadas (fuente: guia_desarrollo_v6 seccion 11.9.4 'Uso de IA para desarrollar eficientemente')
- B4: metodologia Scrum obligatoria con Sprints, planning, daily, review y retro (fuente: requerimiento pag. 9-11 'Alcance de la contratacion' + Requerimiento Tecnico Minimo 6 'Experiencia del Scrum Master')
- B3: documentacion obligatoria en Wiki de Azure DevOps del SAG y plantillas institucionales (fuente: requerimiento pag. 10-12 'Documentacion' + guia_desarrollo_v6 seccion 11.7)


### Comparativa Tradicional vs SDD

| Concepto | Tradicional | SDD | Ahorro |
|---|---:|---:|---:|
| Horas KLG (promedio) | 1843 h | 1638 h | **-205 h (11.1%)** |
| KLG en UF | 841.64 | 748.11 | -93.53 |
| Suma comprometida | 1482.37 (105.9%) | 1348.74 (96.3%) | — |
| **Margen competitivo** | **-82.37 (-5.9%)** | **51.26 (3.7%)** | — |

### Descomposicion del escenario SDD

| Concepto | Valor (UF) | % del total |
|---|---:|---:|
| Total de la licitacion | 1400.00 | 100.0% |
| — KLG SDD (horas reducidas × rate) | 748.11 | 53.4% |
| — Impuestos (20% del total) | 280.00 | 20.0% |
| — Partner (42.9% de KLG SDD) | 320.64 | 22.9% |
| = **Suma comprometida SDD** | **1348.74** | **96.3%** |
| = **Margen competitivo SDD** | **51.26** | **3.7%** |

Escenario SDD con margen minimo (3.7%). Cierra apenas — cualquier oferta competitiva similar te saca de la ecuacion.

### Semaforo doble

- **Tradicional:** -5.9% margen — no viable
- **SDD:** 3.7% margen — minimo

_Nota del estimador sobre SDD:_ SDD queda en 'no-aplica' por bloqueante duro B1: la normativa SAG 11.9.4 prohibe enviar codigo fuente propietario a herramientas de IA publicas o no aprobadas, lo que restringe SDD a un stack de IA local (Ollama u otras aprobadas por el SAG). El ahorro real cae al 30-50% del previsto. Recomendacion: negociar con el SAG un stack de IA hosteado por KLG (aire-gapped, sin exfiltracion) o declinar el escenario SDD para esta licitacion. Adicionalmente, B4 (Scrum obligatorio) y B3 (docs en plantilla institucional) son suaves y compatibles con SDD como artefactos de diseno + re-formateo final.



## Viabilidad

- **Numerica (rate vs costo):** viable
- **Cualitativa (subagent):** no-viable
  - Razones: Bloqueo estructural: el pliego (pag. 12, Consideraciones Generales punto II) exige que el equipo del proveedor tenga disponibilidad para asistir, cuando el SAG lo requiera, a reuniones presenciales previamente coordinadas. KLG opera 100% remoto desde Argentina y esa clausula, incluso siendo un derecho unilateral del cliente, gatilla el descarte automatico segun la politica interna. Complementariamente, el presupuesto 1400 UF IVA incluido para 8 meses con equipo minimo de 4 senior post-descuento Chilecompra deja margen muy ajustado.
  - Sugerencias: Si el partner puede aclarar/negociar que las reuniones presenciales sean opcionales (o virtuales via Teams como el resto de la comunicacion oficial declarada en el mismo pliego), la licitacion volveria a evaluarse. El detalle de horas por modulo ya esta preparado para esa negociacion.
  

## Supuestos (visibles al partner)

- Ambientes de desarrollo, QA y produccion son provistos por el SAG (no se estima infraestructura propia).
- El detalle funcional se recibe como Historias de Usuario con criterios de aceptacion registrados en Azure DevOps del SAG.
- El mecanismo de validacion documental por IA es provisto y hosteado por el SAG; el proveedor solo integra contra el.
- El servicio de firma electronica institucional (o equivalente) esta operativo y con documentacion tecnica disponible.
- El nuevo IdP institucional (SSO) esta operativo con documentacion tecnica de contratos disponible al inicio del proyecto.
- La plataforma SUPER expone los contratos de integracion documentados y ambientes QA/homologacion accesibles.
- El Portal de Pagos expone endpoint de consulta de estado por SPS documentado y con ambiente QA.
- Equipo minimo obligatorio: 4 profesionales senior (Arquitecto, Desarrollador, Scrum Master, QA) con las tecnologias exigidas (NodeJS, Angular, SQL Server, microservicios, Kubernetes, Azure DevOps).
- Todos los profesionales acreditan >= 5 anos de experiencia post-titulacion (requisito minimo del pliego).
- El SAG mantiene la propiedad exclusiva y plena del codigo fuente e IP; incluye handover formal y transferencia al equipo SAG al finalizar (impacto ~10-15% en documentacion y handover ya considerado).
- El codigo se gestiona exclusivamente en Azure DevOps del SAG (prohibido usar repositorios externos).
- Metodologia Scrum obligatoria con Sprints, dailies opcionales, reviews y retros.
- La comunicacion oficial es via correo institucional y Microsoft Teams; las reuniones se ejecutan por Teams.
- El horario de coordinacion es lunes a jueves 07:00-19:00 y viernes 07:00-18:00 hora Chile (aprox 4 hs de solape horario con Argentina).


## Supuestos internos KLG (no compartidos)

- El equipo obligatorio de 4 senior full-dedicacion durante 8 meses es un consumo grande de perfiles caros; margen se comprime.
- El overhead de Scrum Master senior full-dedicado (requisito minimo) es sub-optimo para KLG donde tipicamente Scrum se distribuye.
- El limite de asignacion simultanea (Dev <= 3 proyectos SAG, SM <= 4 proyectos SAG) obliga a declaracion jurada y limita reutilizacion de perfiles.
- El escenario SDD queda restringido: la normativa 11.9.4 SAG prohibe enviar codigo propietario a IA publica, lo que limita nuestras herramientas habituales (Claude Code, Copilot cloud) al codigo del proyecto — el ahorro SDD real cae fuerte.


## Riesgos (visibles al partner)

- El mecanismo de IA del SAG es provisto por el cliente: cualquier cambio de contrato o demora en su disponibilidad impacta el hito 1.
- Integracion con SUPER, Portal de Pagos y firma electronica dependen de terceros; latencia de coordinacion puede afectar el cronograma de 8 meses.
- El pliego exige que el equipo pueda asistir a reuniones presenciales previamente coordinadas — requiere ser aclarado antes de la oferta.
- El pago del hito 1 (70%) esta condicionado a la finalizacion de 4 requerimientos criticos (A, B, D, G); un atraso en cualquiera bloquea el pago mayor.
- Restricciones del Convenio Marco (descuento por tramo UTM Chilecompra) reducen el precio efectivo cobrable respecto al monto nominal 1400 UF.
- Guia de Desarrollo SAG obliga a patrones especificos (microservicios, Kubernetes, plantillas institucionales) — costo de adecuacion a lineamientos.
- Prohibicion expresa del SAG de enviar codigo fuente o datos sensibles a herramientas de IA publicas no aprobadas (Normativa 11.9.4 Guia v6).


## Riesgos internos KLG (no compartidos)

- requerimiento de presencialidad no compatible con KLG (equipo remoto en Argentina) — referencia: Requerimiento pag. 12, seccion 'Consideraciones Generales' punto II: 'El equipo del proveedor debera tener disponibilidad para asistir, cuando el SAG lo requiera, a reuniones presenciales previamente coordinadas'.
- Presupuesto 1400 UF IVA incluido para 8 meses con equipo minimo de 4 senior es ajustado; el descuento Chilecompra por tramo UTM lo comprime aun mas.
- El SAG dispone de QA interno propio, lo que suma iteraciones de correccion no siempre acotadas — riesgo de rework post-QA cliente.
- Firma electronica institucional y Portal de Pagos suelen ser sistemas legacy con documentacion pobre — riesgo de sobrecosto en integraciones G, D y H.
- Dependencia de que el 'mecanismo de IA del SAG' este operativo y estable en el timing del hito 1 (70% del pago).
- Modelo llave en mano dificultado por el hecho de que el codigo se gestiona en Azure DevOps del SAG y hay reglas institucionales estrictas — menor autonomia operativa.


## Transferencia de codigo fuente / IP

> El contrato exige transferencia de código fuente y propiedad intelectual al cliente al finalizar.
>
> **Impacto en estimacion:** mayor esfuerzo de documentacion tecnica, handover formal y capacitacion (~+10-15% en modulos de documentacion y capacitacion).
