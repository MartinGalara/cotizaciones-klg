# Estimacion interna KLG — olacefs-cgid

**Fecha:** 2026-10-29
**Modelo comercial detectado:** proyecto
**Moneda original de la licitacion:** USD
**Tipo de cambio usado:** 2026-10-28 (⚠ 1 dias de antiguedad)

> ⚠ **SANITY CHECK PRESUPUESTO FALLADO**
>
> Suma comprometida (15428.83 USD, 128.6%) supera el techo del pliego (12000.00). La formula no cierra — KLG + impuestos + partner (a ratio configurado) excede lo disponible.

## Resumen ejecutivo

Sistema web Gener.A para OLACEFS/CGID: motor de calculo de los indices IMPGAI (AR + Regional) e IMPGPP con versionado metodologico, gestion de usuarios con autorregistro aprobado por mail institucional, reportes PDF/Excel con bitacora exportable, repositorio de guias y panel publico de resultados, prueba piloto como producto formal con pruebas de seguridad/accesibilidad/carga/respaldo. Scope ajustado respecto de propuesta KLG V1 abril 2025 (se eliminan demo, landing personalizada, flujo con emails y graficos avanzados; se suman versionado metodologico, bitacora Excel y piloto formal). Techo duro USD 12.000 bajo modelo pipeline-partner (CUNIX): entra ajustado solo con palanca SDD.

## Totales estimados por KLG

| Concepto | Bajo | Alto | Compromiso al partner |
|---|---|---|---|
| Horas hombre | 368 | 544 | 368 |
| Horas con IA | 261 | 386 | — |
| USD KLG al partner | $7360.00 | $10880.00 | — |
| Costo interno estimado | $4784.00 | $7072.00 | — |



## Vigencia

- Meses de desarrollo: **2**
- Meses de garantia tecnica: **3**


## Ahorro por IA (tareas agilizables)

- **M0 - Discovery, arquitectura y setup de ambientes / Kickoff, revision metodologica IMPGAI/IMPGPP con contraparte tecnica y plan de trabajo**: 20.0% agilizable — Minutas y plan agilizable con IA, revision humana
- **M0 - Discovery, arquitectura y setup de ambientes / Diseno de arquitectura (Next.js + Node/Nest + PostgreSQL), modelo de datos y matriz de permisos**: 25.0% agilizable — Diagramas y ADR agilizables
- **M0 - Discovery, arquitectura y setup de ambientes / Setup de repos, CI/CD, ambientes preprod y prod separados**: 40.0% agilizable — IaC y pipelines con templates y IA
- **M1 - Gestion de usuarios, perfiles y autorregistro / Modelo de datos de usuarios, roles y matriz de permisos (CGID / Responsable EFS / Auditor EF)**: 35.0% agilizable — Modelado estandar
- **M1 - Gestion de usuarios, perfiles y autorregistro / Login mail+pass, recuperacion de contrasena, hardening (hashing, rate limit, sesion)**: 35.0% agilizable — Flujo auth estandar
- **M1 - Gestion de usuarios, perfiles y autorregistro / Autorregistro de agentes EF con mail institucional + flujo de aprobacion/rechazo por admin CGID**: 30.0% agilizable — Workflow estandar
- **M1 - Gestion de usuarios, perfiles y autorregistro / ABM de cuentas, activar/desactivar, maximo 2 usuarios por proyecto**: 45.0% agilizable — CRUD con regla simple
- **M1 - Gestion de usuarios, perfiles y autorregistro / Historial de cambios y segregacion estricta de datos por EF (row-level)**: 25.0% agilizable — Logica de seguridad requiere revision humana
- **M2 - Motor de calculo IMPGAI AR / Regional / IMPGPP / Modelo parametrico de versiones metodologicas (codigo, denominacion, vigencia, estado, fecha)**: 20.0% agilizable — Modelo nuevo, requiere analisis
- **M2 - Motor de calculo IMPGAI AR / Regional / IMPGPP / Formulario dinamico Dimension / Subdimension / Indicador con observaciones (150 chars) y justificacion**: 30.0% agilizable — Formulario dinamico con rules
- **M2 - Motor de calculo IMPGAI AR / Regional / IMPGPP / Motor de calculo: formulas, ponderaciones, reglas de aplicabilidad, categorias, parciales y totales**: 15.0% agilizable — Logica central con reglas metodologicas, cuidado humano
- **M2 - Motor de calculo IMPGAI AR / Regional / IMPGPP / Versionado metodologico: congelar resultados historicos inalterables por version con la que se calculo**: 15.0% agilizable — Logica nueva compleja (snapshot inmutable)
- **M2 - Motor de calculo IMPGAI AR / Regional / IMPGPP / Simulacion / vista preliminar diferenciada del reporte final aprobado**: 30.0% agilizable — UI de preview estandar
- **M2 - Motor de calculo IMPGAI AR / Regional / IMPGPP / Carga de informe PDF aprobado por EF -> estado final e inmutable del proyecto**: 40.0% agilizable — Upload y transicion de estado estandar
- **M2 - Motor de calculo IMPGAI AR / Regional / IMPGPP / Casos de prueba y resultados de referencia aprobados por contraparte tecnica**: 20.0% agilizable — Validacion humana del motor
- **M3 - Reportes PDF/Excel y bitacora de actividad / Templates PDF (identidad Gener.A) con metadata obligatoria (fecha, usuario, ID auditoria, versiones)**: 35.0% agilizable — Templating PDF estandar
- **M3 - Reportes PDF/Excel y bitacora de actividad / Export Excel con desglose por eje/nivel/dimension/subdimension/indicador y observaciones**: 45.0% agilizable — Export Excel con libreria estandar
- **M3 - Reportes PDF/Excel y bitacora de actividad / Registro de actividad: log por usuario/fecha/objeto/accion con filtros + export Excel**: 30.0% agilizable — Auditoria con storage dedicado
- **M3 - Reportes PDF/Excel y bitacora de actividad / Comparacion de reportes entre EF, periodos, politicas y organismos (post-validacion)**: 30.0% agilizable — UI de comparacion estandar
- **M4 - Guias, contenidos institucionales y panel publico de resultados / CMS para guias metodologicas (titulo, descripcion, version, fecha, archivo)**: 45.0% agilizable — CRUD + upload
- **M4 - Guias, contenidos institucionales y panel publico de resultados / Acerca de Gener.A, FAQ y Novedades administrables**: 50.0% agilizable — CMS clasico
- **M4 - Guias, contenidos institucionales y panel publico de resultados / Panel publico de resultados: estadisticas agregadas, filtros y descarga de reportes validados**: 30.0% agilizable — Vista publica agregada
- **M4 - Guias, contenidos institucionales y panel publico de resultados / Circuito de validacion para exclusion de borradores/observaciones internas en publicacion**: 30.0% agilizable — Regla simple
- **M5 - Prueba piloto formal (producto 5) / Preparacion de piloto en preprod con datos de prueba y matriz de casos**: 20.0% agilizable — Diseno de casos
- **M5 - Prueba piloto formal (producto 5) / Pruebas de seguridad (OWASP top 10 basico, controles de acceso, inyeccion)**: 15.0% agilizable — Testing manual
- **M5 - Prueba piloto formal (producto 5) / Pruebas de accesibilidad (WCAG 2.1 AA basico) y compatibilidad cross-browser**: 10.0% agilizable — Testing manual
- **M5 - Prueba piloto formal (producto 5) / Pruebas de carga/rendimiento basicas y validacion de respaldo + restauracion**: 20.0% agilizable — Scripts de load testing
- **M5 - Prueba piloto formal (producto 5) / Ajustes derivados del piloto y pase a produccion**: 20.0% agilizable — Correcciones puntuales
- **M6 - Documentacion, transferencia de codigo y handover / Documentacion tecnica (arquitectura, API, BBDD) y de operaciones (deploy, backup, restore)**: 50.0% agilizable — Docs agilizables con IA
- **M6 - Documentacion, transferencia de codigo y handover / Guia de usuario (CGID + Responsable EF) y FAQ interna**: 45.0% agilizable — Documentacion funcional
- **M6 - Documentacion, transferencia de codigo y handover / Handover formal + sesion de transferencia de codigo fuente a OLACEFS (IP cedida)**: 20.0% agilizable — Sesion humana


Reduccion total estimada: **107h** (bajo) / **158h** (alto).

## Sugerencias de precio al partner

Rangos en USD sobre el precio base KLG:

| Margen | USD bajo | USD alto |
|---|---|---|
| +15% | $8464.00 | $12512.00 |
| +20% | $8832.00 | $13056.00 |
| +25% | $9200.00 | $13600.00 |


## Analisis competitivo del precio del pliego

**Modelo:** aplicamos la formula del partner (ratio fijo sobre lo que le paga a KLG). Del techo del pliego se descuentan KLG (horas promedio × rate × TC), impuestos e importe del partner. Lo que sobra es el **margen competitivo** — cuanto podemos bajar el precio de la oferta y seguir cerrando los numeros con la formula pactada.

**Horas KLG (promedio):** 456 h ≡ **9120.00 USD** al rate KLG × TC vigente.

| Concepto | Valor (USD) | % del total |
|---|---:|---:|
| Total de la licitacion | 12000.00 | 100.0% |
| — KLG (horas promedio × rate) | 9120.00 | 76.0% |
| — Impuestos (20% del total) | 2400.00 | 20.0% |
| — Partner (42.9% de KLG) | 3908.83 | 32.6% |
| = **Suma comprometida** | **15428.83** | **128.6%** |
| = **Margen competitivo** | **-3428.83** | **-28.6%** |

Sin margen competitivo: la suma KLG + impuestos + partner (128.6%) supera el 100% del techo del pliego. Descartar u obtener descuento del partner.


## Analisis competitivo — Escenario SDD (Specification-Driven Development)

**Metodo:** aplicamos el metodo SDD KLG (ver `catalogo/sdd-klg.md`): SDDs formales por dominio → codigo generado + verificado desde spec → docs son los SDDs mismos. La reduccion se aplica **tarea por tarea** en base al campo `sdd_reduccion_pct` que el estimador asigna, condicionado por bloqueantes del pliego.

**Estado de viabilidad SDD:** `viable` (factor de ahorro aplicable: **100%**)

_No se detectaron bloqueantes SDD en el pliego._

### Comparativa Tradicional vs SDD

| Concepto | Tradicional | SDD | Ahorro |
|---|---:|---:|---:|
| Horas KLG (promedio) | 456 h | 282 h | **-174 h (38.3%)** |
| KLG en USD | 9120.00 | 5630.00 | -3490.00 |
| Suma comprometida | 15428.83 (128.6%) | 10443.02 (87.0%) | — |
| **Margen competitivo** | **-3428.83 (-28.6%)** | **1556.98 (13.0%)** | — |

### Descomposicion del escenario SDD

| Concepto | Valor (USD) | % del total |
|---|---:|---:|
| Total de la licitacion | 12000.00 | 100.0% |
| — KLG SDD (horas reducidas × rate) | 5630.00 | 46.9% |
| — Impuestos (20% del total) | 2400.00 | 20.0% |
| — Partner (42.9% de KLG SDD) | 2413.02 | 20.1% |
| = **Suma comprometida SDD** | **10443.02** | **87.0%** |
| = **Margen competitivo SDD** | **1556.98** | **13.0%** |

Escenario SDD con margen apretado (13.0%). Cierra con poco espacio para bajar el precio.

### Semaforo doble

- **Tradicional:** -28.6% margen — no viable
- **SDD:** 13.0% margen — apretado

_Nota del estimador sobre SDD:_ No se detectan bloqueantes duros ni suaves de SDD: el TDR no prohibe IA generativa, no exige auditoria externa de codigo, no fija plantillas institucionales de documentacion ni metodologia especifica mas alla de agil con sprints de 15 dias (compatible con SDD). La confidencialidad del TDR XII aplica a informacion institucional/datos, no bloquea specs tecnicas. Palancas SDD mas fuertes aqui: motor parametrico IMPGAI/IMPGPP desde SDD metodologico, CRUDs de usuarios/CMS, templates de reportes PDF/Excel y audit log derivado de spec. Prueba piloto (M5) tiene baja reduccion SDD por testing manual intrinseco (seguridad, accesibilidad, carga). Ahorro global estimado ~35-45% sobre el escenario tradicional, lo que vuelve el techo USD 12.000 defendible para KLG.



## Viabilidad

- **Numerica (rate vs costo):** viable
- **Cualitativa (subagent):** ajustado
  - Razones: El scope es tecnicamente abarcable (reuso de artefactos CUNIX V1/V2 abril 2025 y stack software libre estandar). El techo USD 12.000 bajo modelo pipeline-partner (ratio 0.4286) deja a KLG con ~USD 5.143 para un rango tradicional de ~270-410 horas, lo que da un precio efectivo por hora muy bajo (~USD 15/h). Solo con palanca SDD (sdd_viabilidad viable para la mayor parte del scope) se logra bajar a ~160-250h y mover el precio por hora a niveles defendibles (~USD 25/h). Plazo de 60 dias es apretado pero factible con sprints de 15 dias alineados a los 5 productos del TDR.
  - Sugerencias: Avanzar solo si se compromete ejecucion SDD agresiva en M1-M4 (CRUDs, motor parametrico, reportes, CMS). Negociar con CUNIX desacoplar el Producto 5 (piloto formal) como linea de QA aparte, o incluirlo con reduccion acotada. Cerrar formalmente formulas IMPGAI/IMPGPP antes de iniciar M2.
  

## Supuestos (visibles al partner)

- KLG reutiliza modelado, prototipos y aprendizajes de las dos propuestas CUNIX previas (abril 2025, V1 completa y V2 minima) para acortar el discovery y el modelo de datos
- El cliente provee las guias metodologicas IMPGAI AR, IMPGAI Regional e IMPGPP con formulas, ponderaciones y categorias cerradas antes de iniciar el desarrollo del Producto 2
- La identidad visual Gener.A y los activos graficos del logo son provistos por la contraparte tecnica
- Metodologia agil con sprints virtuales de 15 dias; sin presencialidad en dependencias del cliente
- El codigo fuente, documentacion y derechos patrimoniales se ceden integramente a OLACEFS al cierre (sin pago adicional, segun TDR seccion XIII)
- Stack basado 100% en software libre (Next.js / Node/Nest / PostgreSQL) sin licencias restrictivas
- El soporte evolutivo/preventivo/adaptativo por 12 meses se cotiza como linea separada y no esta incluido en este alcance
- Hosting / infraestructura cloud a cargo de OLACEFS o cotizado aparte


## Supuestos internos KLG (no compartidos)

- Modelo pipeline-partner con CUNIX: CUNIX factura al cliente final (USD 12.000) y KLG recibe aprox. USD 5.143 (ratio 0.4286)
- Precio efectivo por hora KLG queda bajo en escenario tradicional (~USD 15/h sobre ~340h); el proyecto solo es rentable aplicando SDD agresivo (reduccion ~40% -> ~USD 25/h)
- El reuso de los artefactos CUNIX V1/V2 abril 2025 (modelado conceptual, prototipos de formularios IMPGAI) baja el discovery y acelera M1-M3 en ~15-20%; eso ya esta reflejado en los rangos
- KLG asume carga mental extra del versionado metodologico y la bitacora de auditoria sin reflejarlos como riesgo visible al partner


## Riesgos (visibles al partner)

- El motor de calculo depende de que las formulas IMPGAI/IMPGPP esten cerradas y aprobadas por escrito antes de desarrollar; cambios metodologicos pueden impactar cronograma
- Plazo de 60 dias corridos es apretado para 5 productos secuenciales con validacion de contraparte tecnica entre cada uno
- El Producto 5 reemplaza el UAT libre del cliente por una prueba piloto formal con pruebas de seguridad, accesibilidad, carga y respaldo; cualquier falla gatilla reciclos
- Dependencia del circuito de aprobacion con mail institucional genera-a-res@ang.gov.ar (configuracion de DNS/SPF a coordinar)


## Riesgos internos KLG (no compartidos)

- Versionado metodologico con snapshots inmutables por proyecto es feature nueva y compleja (no estaba en V1/V2); subestimar aqui compromete el margen
- Bitacora de actividad exportable a Excel implica diseno de audit log de alta cardinalidad + storage + consultas con filtros; subestimar impacto en M3
- Prueba piloto como producto entregable formal (reemplaza UAT libre) con pruebas de carga/seguridad/accesibilidad/backup implica trabajo real de QA/DevOps que historicamente no se cobraba
- Techo USD 12.000 es duro, no negociable; cualquier desvio come margen KLG primero (CUNIX factura fijo al cliente)
- Plazo 60 dias con cuota 80/20 pone presion de caja sobre KLG: 80% del cobro queda contra Productos 1-4 y 20% atado al piloto formal
- Confidencialidad indefinida (TDR XII) y responsabilidad solidaria sobre asesores/subcontratistas: KLG hereda la obligacion via CUNIX
- Legislacion Chile aplicable - cualquier disputa se dirime fuera de Argentina


## Transferencia de codigo fuente / IP

> El contrato exige transferencia de código fuente y propiedad intelectual al cliente al finalizar.
>
> **Impacto en estimacion:** mayor esfuerzo de documentacion tecnica, handover formal y capacitacion (~+10-15% en modulos de documentacion y capacitacion).
