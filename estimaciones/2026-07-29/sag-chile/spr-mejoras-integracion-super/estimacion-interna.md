# Estimacion interna KLG — sag-chile

**Fecha:** 2026-07-29
**Modelo comercial detectado:** proyecto
**Moneda original de la licitacion:** UF
**Tipo de cambio usado:** 2026-07-29

> ⚠ **SANITY CHECK PRESUPUESTO FALLADO**
>
> Suma comprometida (1473.17 UF, 105.2%) supera el techo del pliego (1400.00). La formula no cierra — KLG + impuestos + partner (a ratio configurado) excede lo disponible.

## Resumen ejecutivo

Mejoras funcionales e integracion del Sistema SPR (Subdivision de Predios Rusticos) del SAG con la plataforma SUPER (Sistema Unificado de Permisos), sumado a cambio de mecanismo de autenticacion institucional (SSO) y cinco mejoras funcionales adicionales. Stack impuesto por SAG: NodeJS + Angular + SQL Server + microservicios + Kubernetes, todo gestionado en Azure DevOps institucional. Contrato bajo Convenio Marco Chilecompra, presupuesto 1400 UF IVA incluido, 8 meses de ejecucion, pagos en 2 hitos (70% + 30%). Equipo minimo obligatorio de 4 profesionales senior (arquitecto, desarrollador, scrum master, QA) todos con 5+ anios de experiencia.

## Totales estimados por KLG

| Concepto | Bajo | Alto | Compromiso al partner |
|---|---|---|---|
| Horas hombre | 1328 | 2316 | 1328 |
| Horas con IA | 971 | 1694 | — |
| USD KLG al partner | $26560.00 | $46320.00 | — |
| Costo interno estimado | $17264.00 | $30108.00 | — |
| Monto en UF | 608.75 | 1061.65 | — |


## Vigencia

- Meses de desarrollo: **8**


## Ahorro por IA (tareas agilizables)

- **Setup y kickoff del proyecto / Reunion tecnica con SAG, revision de Guia de Desarrollo, estandares de arquitectura/seguridad, plantillas y CI/CD Azure DevOps**: 10.0% agilizable — Reuniones y absorcion de estandares institucionales; IA acelera relectura y resumen de la guia.
- **Setup y kickoff del proyecto / Kick off, planificacion general, Carta Gantt, backlog priorizado, definicion de sprints**: 30.0% agilizable — Genera Gantt/planning desde templates.
- **Setup y kickoff del proyecto / Onboarding en Azure DevOps del SAG, licencias VS Professional, clonado inicial de repos y setup local**: 20.0% agilizable — Scripts de bootstrap del entorno.
- **A. Integracion SPR - plataforma SUPER / Analisis HU, modelo de intercambio con SUPER, contrato de integracion, OpenAPI/Swagger, modelo de estados alineado a SUPER**: 30.0% agilizable — Generacion de OpenAPI y documentacion asistida; reglas de negocio y trazabilidad son humanas.
- **A. Integracion SPR - plataforma SUPER / Microservicio NodeJS de integracion: endpoints envio/actualizacion de estados de solicitudes (secuencialidad, exhaustividad de estados, responsable por etapa)**: 30.0% agilizable — Scaffolding agilizable; logica de estados y consistencia requiere criterio.
- **A. Integracion SPR - plataforma SUPER / Publicacion del acto administrativo final firmado hacia SUPER, encoding Base64 y trazabilidad**: 25.0% agilizable — Manejo de documentos y transmision segura.
- **A. Integracion SPR - plataforma SUPER / Reintento, idempotencia, correlacion y logging entre SPR y SUPER (patron outbox/dead-letter)**: 30.0% agilizable — Patrones conocidos; ajuste al flujo real de SUPER es humano.
- **A. Integracion SPR - plataforma SUPER / Angular SPR: consumo/visualizacion del estado sincronizado con SUPER, indicadores y avisos**: 40.0% agilizable — Componentes de UI de estado agilizables.
- **A. Integracion SPR - plataforma SUPER / Pruebas de integracion punta a punta con ambiente/mock de SUPER, sincronizacion/desincronizacion, matriz de trazabilidad**: 15.0% agilizable — QA con validacion humana; IA ayuda a generar casos iniciales.
- **B. Cambio de mecanismo de autenticacion institucional (SSO) / Analisis del nuevo servicio SSO institucional SAG, definicion de flujo (OIDC/SAML), mapeo a perfiles/permisos existentes**: 20.0% agilizable — Analisis con contraparte SAG; IA ayuda con documentacion.
- **B. Cambio de mecanismo de autenticacion institucional (SSO) / Cliente SSO en backend NodeJS (JWT, sesion 15 min + alerta reactivacion 3 min, argon2/bcrypt, trazabilidad UTC, captcha, 3 intentos, bloqueo)**: 35.0% agilizable — Patrones estandar con parametros SAG especificos.
- **B. Cambio de mecanismo de autenticacion institucional (SSO) / Front Angular: login/redireccion SSO, modal de continuar sesion, logout seguro**: 40.0% agilizable — Componentes UI estandar.
- **B. Cambio de mecanismo de autenticacion institucional (SSO) / Migracion de usuarios y roles existentes al nuevo mecanismo, compatibilidad y continuidad operativa**: 20.0% agilizable — Scripts de migracion + validacion humana.
- **C. Reasignacion de solicitudes entre funcionarios / HU y diseño: autorizacion para reasignar, conservacion de trazabilidad e historia**: 30.0% agilizable — Diseño simple, patron conocido.
- **C. Reasignacion de solicitudes entre funcionarios / Backend NodeJS: endpoints de reasignacion, registro de accion, permisos y tabla de historial**: 45.0% agilizable — CRUD extendido con audit trail.
- **C. Reasignacion de solicitudes entre funcionarios / Frontend Angular: UI de reasignacion (buscador funcionarios, motivo, historial visible)**: 45.0% agilizable — CRUD-like UI agilizable.
- **D. Generacion y firma electronica de resoluciones / Analisis y diseño del flujo generacion -> revision -> aprobacion -> firma -> almacenamiento; plantillas**: 25.0% agilizable — Workflow especifico del SAG.
- **D. Generacion y firma electronica de resoluciones / Motor de generacion de PDF de resoluciones parametrizable (template + datos)**: 40.0% agilizable — Patron conocido de PDF con template.
- **D. Generacion y firma electronica de resoluciones / Integracion con firma electronica institucional (FirmaGob u equivalente segun Ley 19.799)**: 15.0% agilizable — Documentacion tipicamente pobre; mucha prueba iterativa.
- **D. Generacion y firma electronica de resoluciones / Almacenamiento seguro del documento firmado, versioning, hash y trazabilidad**: 30.0% agilizable — Patron audit trail.
- **D. Generacion y firma electronica de resoluciones / Angular: pantallas de revision, aprobacion, firma, descarga y historial**: 40.0% agilizable — UI de workflow conocido.
- **E. Retroceso de solicitudes a etapa anterior / Diseño del retroceso controlado: reglas por rol, etapas permitidas, motivo obligatorio, historial de actuaciones**: 20.0% agilizable — Requiere entender la maquina de estados del tramite.
- **E. Retroceso de solicitudes a etapa anterior / Backend NodeJS: endpoints de retroceso, reglas, registro de motivo, integridad transaccional**: 30.0% agilizable — Reglas custom; boilerplate agilizable.
- **E. Retroceso de solicitudes a etapa anterior / Frontend Angular: UI de retroceso con motivo obligatorio e historial**: 45.0% agilizable — UI acotada.
- **F. Restriccion de visualizacion de auditoria (performance) / Analisis de queries sobre logs de auditoria, diagnostico de cuellos (indices, particionamiento, retencion)**: 25.0% agilizable — Plan de ejecucion SQL Server; validacion humana.
- **F. Restriccion de visualizacion de auditoria (performance) / Optimizacion SQL Server (indices, particionamiento, vista/tabla resumen) + refactor de endpoint con paginacion/filtros**: 30.0% agilizable — Patrones estandar de optimizacion.
- **F. Restriccion de visualizacion de auditoria (performance) / Frontend Angular: ajustes en pantalla de auditoria con filtros obligatorios y paginacion**: 45.0% agilizable — UI acotada.
- **QA transversal (proveedor) / Plan de Pruebas maestro, casos y escenarios por HU, matriz de trazabilidad HU-criterios-casos**: 35.0% agilizable — Generacion inicial de casos desde HUs asistida por IA.
- **QA transversal (proveedor) / Ejecucion de pruebas funcionales, integracion y regresion por Sprint; evidencias y datos de prueba**: 10.0% agilizable — QA manual funcional intensivo.
- **QA transversal (proveedor) / Correccion de observaciones levantadas por QA SAG y Unidad Usuaria (retrabajo por Sprint)**: 20.0% agilizable — Reserva razonable para observaciones tipicas de cliente publico con QA interno.
- **QA transversal (proveedor) / Informes de resultados de pruebas por Sprint y por hito**: 50.0% agilizable — Templates + IA para redaccion.
- **DevOps / CI-CD sobre Azure DevOps / Pipelines CI/CD en Azure DevOps segun plantillas SAG, GitFlow (develop/master/feature/release), PR policies**: 40.0% agilizable — Pipelines desde plantillas SAG.
- **DevOps / CI-CD sobre Azure DevOps / Endpoints health/info por microservicio segun estandar SAG, dockerizacion y manifests Kubernetes**: 45.0% agilizable — Boilerplate agilizable.
- **DevOps / CI-CD sobre Azure DevOps / Apoyo a despliegues y coordinacion con Seccion de Soporte y Despliegue SAG por Sprint**: 10.0% agilizable — Interaccion humana con equipos SAG.
- **Documentacion, handover y transferencia / Documentacion tecnica en Wiki Azure DevOps: componentes, comunicacion, integracion, modelo de datos, endpoints**: 55.0% agilizable — Documentacion muy agilizable con IA. Aumentado ~15% por transferencia de codigo fuente+IP al SAG.
- **Documentacion, handover y transferencia / Documentacion funcional, configuracion, despliegue y rollback por Sprint**: 55.0% agilizable — Templates + IA. +10% por transferencia.
- **Documentacion, handover y transferencia / Handover formal a la Seccion de Soporte y Despliegue SAG, transferencia de conocimiento, protocolo de desvinculacion**: 5.0% agilizable — Sesiones humanas de traspaso, escaladas por exigencia de propiedad plena del codigo por SAG.
- **Gestion agil, ceremonias y coordinacion / Scrum Master: facilitacion de ceremonias (planning, daily, review, retro) durante 8 meses**: 10.0% agilizable — Rol humano de facilitacion; IA solo asiste en informes.
- **Gestion agil, ceremonias y coordinacion / Coordinacion tecnica con SAG, minutas, seguimiento de riesgos, gestion de reemplazos y Anexo N°3**: 20.0% agilizable — Redaccion de minutas asistida.
- **Gestion agil, ceremonias y coordinacion / Sprint Review y demos al SAG, correccion de observaciones formales**: 15.0% agilizable — Preparacion asistida; ejecucion humana.


Reduccion total estimada: **357h** (bajo) / **622h** (alto).

## Sugerencias de precio al partner

Rangos en USD sobre el precio base KLG:

| Margen | USD bajo | USD alto |
|---|---|---|
| +15% | $30544.00 | $53268.00 |
| +20% | $31872.00 | $55584.00 |
| +25% | $33200.00 | $57900.00 |


## Analisis competitivo del precio del pliego

**Modelo:** aplicamos la formula del partner (ratio fijo sobre lo que le paga a KLG). Del techo del pliego se descuentan KLG (horas promedio × rate × TC), impuestos e importe del partner. Lo que sobra es el **margen competitivo** — cuanto podemos bajar el precio de la oferta y seguir cerrando los numeros con la formula pactada.

**Horas KLG (promedio):** 1822 h ≡ **835.20 UF** al rate KLG × TC vigente.

| Concepto | Valor (UF) | % del total |
|---|---:|---:|
| Total de la licitacion | 1400.00 | 100.0% |
| — KLG (horas promedio × rate) | 835.20 | 59.7% |
| — Impuestos (20% del total) | 280.00 | 20.0% |
| — Partner (42.9% de KLG) | 357.97 | 25.6% |
| = **Suma comprometida** | **1473.17** | **105.2%** |
| = **Margen competitivo** | **-73.17** | **-5.2%** |

Sin margen competitivo: la suma KLG + impuestos + partner (105.2%) supera el 100% del techo del pliego. Descartar u obtener descuento del partner.

_TC USD → UF: 0.0229._



## Viabilidad

- **Numerica (rate vs costo):** viable
- **Cualitativa (subagent):** ajustado
  - Razones: El presupuesto de 1400 UF IVA incluido, descontando IVA 19% y el descuento por Gran Compra del Convenio Marco, deja un neto para el proveedor aproximadamente entre 950-1050 UF (~USD 41-46k). Con equipo minimo obligatorio de 4 seniors por 8 meses el proyecto es viable, pero el margen para el partner intermediario queda ajustado si se busca preservar 25% de margen KLG. El alcance funcional esta acotado y bien delimitado (6 requerimientos + integracion + SSO), lo que compensa parcialmente. La integracion con SUPER y con firma electronica son los principales focos de riesgo tecnico.
  - Sugerencias: Confirmar tramo UTM aplicable del Convenio Marco para calcular el descuento exacto antes de definir margen. Validar con el partner la banda de precio final tras descuento. Priorizar en el hito 1 (70%) tareas con menor riesgo tecnico y anclar bien al inicio la integracion con firma electronica para evitar sorpresas.
  

## Supuestos (visibles al partner)

- SAG provee ambientes de Desarrollo, QA, TEST y Produccion, junto con Azure DevOps institucional, plantillas base y pipelines CI/CD.
- El detalle funcional se entrega mediante Historias de Usuario y criterios de aceptacion en Azure DevOps durante la ejecucion.
- Equipo minimo obligatorio de 4 profesionales senior (Arquitecto, Desarrollador, Scrum Master, QA) con 5+ anios de experiencia acreditada.
- Stack tecnologico impuesto por el SAG: NodeJS, Angular, SQL Server, microservicios, Kubernetes, Azure DevOps.
- Ejecucion 100% remota con reuniones por Microsoft Teams; disponibilidad lunes a jueves 07:00-19:00 y viernes 07:00-18:00 hora Chile.
- El SAG mantiene propiedad plena del codigo fuente e IP; documentacion tecnica y funcional se entrega en la Wiki de Azure DevOps al finalizar.
- Metodologia Scrum con sprints de hasta 4 semanas; pagos en 2 hitos (70% + 30%) segun pliego.
- El servicio de firma electronica institucional (FirmaGob o equivalente) esta disponible con documentacion de integracion provista por el SAG.
- La plataforma SUPER expone contratos de integracion documentados y ambiente de pruebas disponible durante todo el proyecto.
- El QA interno del SAG participa en la validacion y coordina calendario de pruebas con el proveedor.
- La oferta considera el descuento por Gran Compra publicado en la Tienda Electronica del Convenio Marco.


## Supuestos internos KLG (no compartidos)

- Modelo llave en mano: KLG dirige el proyecto y se relaciona con el SAG a traves del partner adjudicado.
- El partner opera como intermediario del Convenio Marco Chilecompra; el margen que suma sobre el precio KLG es del 15-25%.
- Presupuesto 1400 UF IVA incluido: tras descuento del Convenio Marco por tramo UTM y IVA 19%, el neto para el proveedor queda ajustado.
- El equipo minimo de 4 seniors no implica 4 full-time durante 8 meses; se rota dedicacion (arquitecto concentrado en inicio y en integracion SUPER/SSO, dev y QA continuos, scrum master fraccional).


## Riesgos (visibles al partner)

- Curva de aprendizaje de la Guia de Desarrollo SAG (arquitectura, seguridad, GitFlow, endpoints health/info, timeouts 15+3 min de sesion) consume esfuerzo inicial no trivial.
- Integracion con plataforma SUPER: especificacion final de estados/eventos y ambiente de pruebas dependen de un tercero; riesgo de bloqueos si la documentacion es incompleta.
- Integracion con firma electronica institucional: proyectos comparables muestran documentacion escasa y multiples iteraciones de prueba.
- El SAG puede repriorizar requerimientos durante la ejecucion; aunque no cambia el alcance, puede reordenar sprints y afectar los hitos 70/30.
- Correccion de observaciones de QA SAG y Unidad Usuaria puede exceder la reserva planificada si las HU son ambiguas.
- Requerimiento de propiedad plena del codigo fuente por parte del SAG obliga a documentacion tecnica exhaustiva (impacta ~10-15% en tareas de docs y handover).


## Riesgos internos KLG (no compartidos)

- Convenio Marco Chilecompra exige descuento por tramo UTM; segun el tramo el precio final al cliente se reduce significativamente antes de calcular reserva del partner.
- Organismos publicos chilenos suelen extender aprobaciones de hitos mas alla del cronograma; cash flow del hito 30% final puede tardar.
- SAG exige reemplazo de perfiles con igual o mayor experiencia y aprobacion previa; rotacion no planificada del equipo KLG genera friccion y posible rechazo del reemplazo.
- Costo de oportunidad de 8 meses con 4 perfiles senior en un contrato de margen ajustado - validar contra otras oportunidades antes de comprometer.


## Transferencia de codigo fuente / IP

> El contrato exige transferencia de código fuente y propiedad intelectual al cliente al finalizar.
>
> **Impacto en estimacion:** mayor esfuerzo de documentacion tecnica, handover formal y capacitacion (~+10-15% en modulos de documentacion y capacitacion).
