---
tipo: informe-comparativo
cliente: olacefs-cgid
proyecto: generA-auditoria-perspectiva-genero
fecha: 2026-10-29
tdr_actual: 01/OLACEFS/SE/CGID/2026 (v. 26.10.2026)
propuestas_previas:
  - klg-propuesta-anterior-v1-completa.docx (abril 2025, USD 15.680, 8 módulos, ~790 h)
  - klg-propuesta-anterior-v2-minima.docx (abril 2025, USD 9.680, 4 módulos, ~450 h)
---

# Informe comparativo — TDR OLACEFS/CGID Géner.A (oct 2026) vs propuestas KLG (abr 2025)

## Resumen ejecutivo

El TDR nuevo (01/OLACEFS/SE/CGID/2026) fija un **presupuesto cerrado de USD 12.000** y un **plazo de 60 días corridos** para 5 productos. Su alcance es **más amplio que la propuesta V2 Mínima** (USD 9.680) pero **más acotado que la V1 Completa** (USD 15.680): elimina módulos secundarios (Modo demo, Landing visual personalizada, Flujo de aprobación complejo, Gráficos avanzados) pero **agrega capacidades estructurales nuevas y de peso**: versionado metodológico, bitácora exportable, autorregistro con aprobación por mail institucional, 2 ambientes (preprod + prod), prueba piloto formal como entregable, garantía correctiva ampliada a 3 meses y requerimiento de cotización separada de 12 meses de soporte post-garantía. Es un TDR **viable para KLG** (reuniones virtuales, sin presencialidad, pago en USD por transferencia internacional) pero con **margen apretado** y plazo exigente.

---

## 1. Alcance funcional: qué cambió

### 1.1 Módulos que SE MANTIENEN (equivalentes a V1/V2)

| Antes (V1/V2) | TDR nuevo | Observación |
|---|---|---|
| M1 - Autenticación y gestión de usuarios | Producto 1. Perfiles de usuarios | Mantenido; cambios en perfiles (ver §2) |
| M2 - Configuración y creación de reportes | Dentro de Producto 2 (motor) | Fusionado con el motor |
| M3 - Formulario de auditoría + puntajes | Producto 2. Motor de cálculo | Mantenido; agrega versionado y simulación |
| M4 - Resultados y exportación PDF/Excel | Producto 3. Reportes de resultados | Mantenido; agrega metadata obligatoria |

### 1.2 Módulos que SE ELIMINAN (presentes en V1 completa, ausentes del TDR nuevo)

- **M5 - Flujo de aprobación complejo:** antes incluía dashboard del Responsable EFS con listado de reportes, acción de "devolver con comentarios al Auditor", notificaciones por email por cambio de estado. **El TDR nuevo lo simplifica**: solo "validar publicación con el informe PDF aprobado" y el proyecto queda cerrado sin modificación posterior.
- **M6 - Gráficos y resultados regionales con visualizaciones personalizadas** (barras comparativas, evolución temporal, distribución por nivel): el TDR solo pide un "panel público con estadísticas agregadas, filtros y acceso a reportes" — más acotado.
- **M7 - Landing pública personalizada con diseño propio e identidad visual Géner.A:** reemplazada por "Repositorio metodológico" con secciones (Guías, Acerca de, FAQ, Novedades, Resultados). El sistema interno sigue usando librerías UI predefinidas (Bootstrap/MUI).
- **M8 - Modo demo** (flujo completo sin persistencia): no está en el TDR nuevo.
- **Diseño UX/UI personalizado de landing** (32h en V1): no está pedido como entregable diferenciado.
- **Editor rich text TipTap para Novedades:** no mencionado específicamente — el TDR dice "publicaciones con título, fecha, resumen, contenido e imágenes" (podría cumplirse con editor simple).

### 1.3 Módulos / capacidades que SE AGREGAN (nuevos vs V1 y V2)

- **Versionado del motor metodológico** (clave): cada versión del IMPGAI/IMPGPP se parametriza con código, denominación, vigencia, estado y fecha de publicación; **cada proyecto conserva la versión con la que fue calculado** (resultados históricos inalterables). Esto es un cambio estructural del motor, no cosmético.
- **Simulación / vista preliminar** del cálculo antes del cierre, claramente diferenciada del reporte final aprobado.
- **Campo "observaciones" por indicador** (máx 150 caracteres) — nuevo.
- **Autorregistro de usuarios de EF con flujo de aprobación por mail institucional** (genera-a-res@ang.gov.ar): más complejo que el alta manual del admin que había en V1/V2.
- **Reactivación de cuentas** desactivadas (antes solo creación/edición/desactivación).
- **Bitácora exportable en Excel** (Registro de actividad): operaciones filtradas por usuario, fecha, objeto y acción. Es un nuevo entregable.
- **Metadata obligatoria en PDF/Excel**: fecha y hora de generación, usuario emisor, ID de auditoría, versión del reporte, versión metodológica. Antes no estaba especificado.
- **Dos ambientes separados** (preproductivo + productivo) con pase formal. Antes había un solo entorno de staging + prod.
- **Prueba piloto como entregable formal (Producto 5)**: pruebas de seguridad, accesibilidad, compatibilidad, carga, respaldo y restauración. Antes era UAT con el cliente, ahora es responsabilidad del contratista.
- **Repositorio público con FAQ administrable** por temas (antes no estaba).
- **Historial de cambios por proyecto** accesible al Responsable EF (antes implícito, ahora explícito).
- **Panel público con estadísticas agregadas, filtros y acceso a reportes de informes validados** (antes era parte de M6).
- **Máximo 2 usuarios por proyecto, 1 documento final PDF por proyecto** — regla nueva.

### 1.4 Módulos que CAMBIAN DE ESCALA (más chicos o más grandes que en V1/V2)

- **Reportes PDF/Excel:** más exigentes que V1/V2 por metadata obligatoria + mantener diseño asociado al logo de Géner.A + diferenciación entre reporte de auditoría y registro de actividad (dos salidas distintas).
- **Gestión de usuarios:** el autorregistro + flujo de aprobación + reactivación + segregación estricta de datos (admin CGID NO ve datos cargados por EFs) suma complejidad vs la V1/V2.
- **Repositorio metodológico:** más chico que la landing M7 de V1 (sin diseño personalizado) pero más estructurado (versionado de guías, FAQ administrable).

---

## 2. Perfiles de usuario

| V1/V2 (abril 2025) | TDR nuevo (oct 2026) | Cambio |
|---|---|---|
| Admin CGID | Administración general CGID | Mismo rol, nombre más formal |
| Responsable EFS | Responsable de auditoría (EF) | Mismo rol, con nueva restricción: solo accede a información de SU proyecto |
| Auditor de la EF | **No existe diferenciado** — se fusiona con Responsable EF | **Eliminado** como rol separado |
| (implícito) | **Usuario público (sin registrar)** | **Nuevo** rol formalizado |

**Impacto:** la matriz de permisos es más compleja (segregación estricta admin CGID vs EFs) pero la cantidad de perfiles diferenciados pasa de 3 operativos a 2 operativos + 1 público. En horas, el saldo es similar o levemente mayor por el autorregistro con aprobación por mail.

---

## 3. Índices metodológicos

Sin cambios: siguen siendo **IMPGAI Argentina + IMPGAI Regional + IMPGPP**, aplicables individualmente o combinados. Las fórmulas vienen definidas por la contraparte técnica — el proveedor no puede interpretarlas ni modificarlas sin aprobación escrita. El cambio significativo es el **versionado**: cada proyecto queda calculado con la versión metodológica vigente al momento del cierre, y los resultados históricos son inalterables aunque la metodología evolucione.

---

## 4. Stack técnico

| V1/V2 | TDR nuevo |
|---|---|
| React/Next.js + Bootstrap/MUI | **No especifica framework**, deja a criterio del contratista |
| Node.js/NestJS | **No especifica**, deja a criterio del contratista |
| PostgreSQL | **No especifica base de datos** |
| JWT con refresh tokens | Email + password (login simple) |
| Puppeteer (PDF) + ExcelJS | **No especifica herramienta** |
| SendGrid (emails) | **No especifica proveedor de emails** |
| Docker (contenedores) | **No especifica**, deja a criterio del contratista |

**Requisitos del TDR sobre el stack (soft constraints):**
- Tecnologías **ampliamente utilizadas, con soporte vigente, documentación disponible y SIN licencias restrictivas**.
- Debe **evitarse** que la solución dependa de herramientas, bibliotecas o servicios **pagos** no contemplados.
- Experiencia del contratista exige "desarrollo e implementación de soluciones informáticas **con software libre**".

**Impacto:** el stack React/Next + Nest + PostgreSQL que proponíamos en V1/V2 es **plenamente compatible** con los requisitos (software libre, mainstream, open source). El TDR da **más libertad técnica** que V1/V2 (deja al criterio del oferente). Importante: evitar servicios pagos opcionales que no estén cotizados (SendGrid podría descartarse si no se incluye su costo o si se opta por SMTP propio).

---

## 5. Plazo

| Dimensión | V1 completa | V2 mínima | TDR nuevo |
|---|---|---|---|
| Duración total | 14 semanas (~98 días) | 11 semanas (~77 días) | **60 días corridos** (~8.5 sem) |
| Fecha tope | Fines de julio 2025 | Fines de julio 2025 | Sin fecha calendario — "desde firma del contrato" |
| UAT | 2 semanas | 2 semanas | **No existe UAT formal del cliente**; se reemplaza por el Producto 5 (prueba piloto a cargo del contratista) |

**Cronograma por entregable del TDR:**
- Producto 1 (Perfiles): a los **15 días hábiles** desde la firma (~21 días corridos)
- Producto 2 (Motor): +15 días corridos
- Producto 3 (Reportes): +15 días corridos
- Producto 4 (Repositorio): +7 días corridos
- Producto 5 (Prueba piloto): +7 días corridos
- **Total: 65 días corridos aprox.** (el TDR dice "60 días corridos" totales — hay un desfase de ~5 días que probablemente se absorbe en el solape de los dos últimos productos).

**Impacto:** el plazo es **~40 % más corto que V1** (98 → 60 días) para un alcance que, en promedio, requiere horas similares o mayores. Requiere **más FTE paralelos** o jornadas más intensas. Factible con 2-3 personas full-time.

---

## 6. Presupuesto

| Variable | V1 completa | V2 mínima | TDR nuevo |
|---|---|---|---|
| Monto | USD 15.680 | USD 9.680 | **USD 12.000 (cerrado)** |
| Modalidad | Precio cerrado KLG | Precio cerrado KLG | **Precio cerrado por OLACEFS** |
| Rate implícito | ~USD 19,85/h sobre 790 h | ~USD 21,50/h sobre 450 h | A definir según horas estimadas |
| Hitos de pago | 40 % firma / 30 % M5 / 30 % prod | 40 % firma / 30 % M3 / 30 % prod | **80 % entrega P1-P4 / 20 % P5** |
| Moneda | USD | USD | USD |
| Modalidad pago | A acordar | A acordar | **Transferencia internacional en USD, 10 días hábiles (Chile)** |
| Impuestos | — | — | **A cargo del contratista** |
| Costos bancarios | — | — | Origen por OLACEFS; intermediario y receptor por el contratista |

**Dato nuevo del TDR:** se exige declarar un **"Monto del cofinanciamiento"** en la propuesta técnica. **Ambigüedad crítica**: el TDR no define si el cofinanciamiento es (a) aporte propio del oferente, (b) aporte de un tercero (p. ej. AGN Argentina), (c) estimación del valor que excede los USD 12.000 que el oferente cubre con su estructura. **Debe aclararse con la contraparte técnica antes de ofertar.**

**Impacto financiero:** el presupuesto cerrado está entre V1 y V2, pero más cerca de V2 por abajo. Para un alcance intermedio-superior a V2 (ver §1.3), **el margen es apretado**. A rate KLG estándar (USD 20/h), los USD 12.000 compran 600 horas.

---

## 7. Entregables, hitos de pago, garantía, confidencialidad

### 7.1 Entregables técnicos finales

| V1/V2 | TDR nuevo |
|---|---|
| Código fuente completo en Git | Idem (implícito — producto software funcional) |
| Documentación técnica + manual usuario | Idem (en los productos entregables, no explicitado por separado) |
| Sesión de transferencia | Implícito en "transferencia del sistema" |
| Ambiente de producción configurado | **2 ambientes: preprod + prod** |
| — | **Repositorio de incidencias** + **tablero de seguimiento** accesibles para la contraparte |
| — | **Pruebas de seguridad, accesibilidad, compatibilidad, carga, respaldo y restauración** como entregable (Producto 5) |
| — | **Manual metodológico y documentación operativa** dentro del Producto 4 |

### 7.2 Garantía

- V1/V2: **30 días calendario** desde pase a producción
- TDR nuevo: **3 meses mínimos** correctivos desde puesta en producción

**Impacto:** triplica la ventana de corrección sin costo. Suma ~5-10 % de contingencia al presupuesto.

### 7.3 Soporte post-garantía (NUEVO en TDR)

El oferente debe **cotizar por separado** el soporte **correctivo + adaptativo + preventivo + evolutivo menor por 12 meses, con opción de renovación**. Esto NO estaba en V1/V2 (que explícitamente excluían soporte post-lanzamiento). **Es una línea de ingresos nueva que debe cotizarse aparte** del desarrollo.

### 7.4 Confidencialidad

- V1/V2: no estaba explicitada (lo típico es acuerdo durante el proyecto)
- TDR nuevo: **confidencialidad indefinida**, con responsabilidad solidaria sobre personal, asesores y subcontratistas, subsistente después del término del contrato.

### 7.5 Propiedad intelectual

- V1/V2: código fuente entregado al cliente en repo Git (cesión práctica, no explícita jurídicamente)
- TDR nuevo: **cesión total, exclusiva, indefinida y sin limitación territorial de todos los productos, bases de datos y derechos patrimoniales de autor a OLACEFS**, desde su creación, sin pago adicional. El contratista NO puede usar, publicar, reproducir ni divulgar los productos sin autorización escrita. Debe declarar y garantizar autoría original + indemnidad frente a reclamos de terceros.

**Impacto:** cesión mucho más fuerte y jurídicamente formal. Impide, por ejemplo, reutilizar código del motor de cálculo en otros proyectos sin autorización. Compatible con KLG como contratista; limitante si quisiéramos armar un producto comercial a partir del desarrollo.

---

## 8. Perfil del contratista exigido

| Requisito | Cumplimiento KLG |
|---|---|
| Título ingeniería informática / sistemas / comp. / IT | Cumple (equipo con formación técnica) |
| Experiencia TI con software libre | Cumple (stack React/Next/Node/PG open source) |
| Experiencia en capacitación/transferencia | A documentar (cartas de referencia de proyectos previos) |
| Experiencia en liderazgo + equipos multidisciplinarios | Cumple |
| Persona natural o jurídica según país de residencia | **KLG = persona jurídica argentina** → documentación societaria + CUIT |
| Datos bancarios para recibir USD | **A verificar:** KLG necesita cuenta que reciba transferencias USD internacionales (banco local con cuenta USD o cuenta en el exterior) |

**Modalidad de contratación:** no se exige que el contratista sea persona natural, acepta jurídica. Compatible con KLG S.A.

**País:** el TDR no restringe nacionalidad. KLG = Argentina, legislación aplicable Chile (sede OLACEFS). Compatible.

---

## 9. Scope delta en horas: alineación con V1/V2 y estimación nueva

### 9.1 Base: horas de V2 Mínima (M1-M4 + QA + PM)
- Relevamiento y arquitectura: 64 h
- M1 - Autenticación: 48 h
- M2 - Configuración reportes: 56 h
- M3 - Formulario auditoría: 112 h
- M4 - Resultados y exportación: 72 h
- QA, correcciones, documentación: 64 h
- Gestión de proyecto: 34 h
- **Total V2 base: ~450 h**

### 9.2 Deltas requeridos por el TDR nuevo

**Agregados (suman horas):**
- Versionado metodológico del motor + resultados históricos inalterables: **+25 h** (backend + modelo de datos)
- Simulación / vista preliminar diferenciada del reporte final: **+10 h**
- Observaciones por indicador (150 chars): **+6 h**
- Autorregistro con flujo de aprobación por mail institucional + reactivación de cuentas: **+15 h**
- Bitácora exportable en Excel (Registro de actividad): **+18 h**
- Metadata obligatoria en PDF/Excel (fecha, usuario, ID, versiones): **+8 h**
- Historial de cambios por proyecto (accesible al Responsable EF): **+12 h**
- Dos ambientes (preprod + prod) + pase formal: **+20 h** (infra, CI/CD, scripts)
- Prueba piloto como entregable formal (seguridad, accesibilidad, compatibilidad, carga, respaldo, restauración): **+35 h**
- Repositorio metodológico: Guías administrables + versionado, FAQ administrable por temas, Novedades con imágenes, Acerca de: **+40 h** (reemplaza parcialmente a M7 de V1 sin diseño personalizado)
- Panel público con estadísticas agregadas y filtros + acceso a reportes validados: **+30 h** (versión más chica que M6 de V1 pero más que V2)
- Repositorio de incidencias + tablero de seguimiento accesible a contraparte: **+8 h** (herramienta externa o módulo propio)
- Garantía 3 meses (vs 1 mes): provisión interna de bugfix: **+20 h**
- Sprints virtuales quincenales + plan de trabajo documentado: **+10 h** overhead ágil
- **Subtotal agregados: ~257 h**

**Reducciones (restan horas):**
- Sin UAT formal del cliente (2 semanas): **-30 h** (QA en V2 era 64 h, la UAT era adicional)
- Sin diseño UX/UI personalizado de landing: **-10 h** (ya era mínimo en V2)
- Flujo de aprobación simplificado (sin devolver con comentarios ni notificaciones email por cambio de estado): **-20 h** (M5 de V1 no está)
- **Subtotal reducciones: -60 h**

### 9.3 Estimación de horas totales para el TDR nuevo

**~450 h (base V2) + 257 h (agregados) - 60 h (reducciones) = ~647 h**

Equivalente a **~27 jornadas-persona de 8 h** o **5 personas full-time durante 60 días hábiles**. Factible con **2-3 personas trabajando full-time durante 60 días corridos** (asumiendo ~8 h/día netas).

### 9.4 Alineación con V1/V2

- Horas: **más que V2 (~450 h), menos que V1 (~790 h)**. Punto medio con sesgo hacia V2 pero con pisos técnicos elevados.
- Dinero: USD 12.000 implica rate implícito de ~**USD 18,55/h** sobre 647 h — por debajo del rate KLG estándar de USD 20/h.
- Si se baja la estimación a 600 h (optimizando reuso + librerías UI listas): rate implícito **USD 20/h** = perfectamente dentro del rate KLG estándar.
- Si se sube la estimación a 700 h (riesgo o buffer): rate implícito **USD 17,14/h** — ajustado pero defendible.

**Conclusión horaria:** el scope del TDR está **~40 % por encima de V2 Mínima** y **~18 % por debajo de V1 Completa**.

---

## 10. Flags de viabilidad

### 10.1 Presencialidad

**✅ VIABLE.** El TDR dice explícitamente: *"Implementar reuniones virtuales (sprints) cada 15 días utilizando metodologías ágiles"*. **No se exige presencialidad** en ninguna sección. El sistema es 100% remoto desde Argentina compatible con KLG. **AGN Argentina es el supervisor técnico** — interlocutor local, mismo huso horario, mismo idioma.

### 10.2 Moneda, cobros y país

**✅ VIABLE con verificación.** Pagos en **USD por transferencia internacional** desde Chile. KLG necesita confirmar que tiene cuenta bancaria operativa para recibir transferencias USD internacionales (CBU USD o cuenta en el exterior). **Costos del banco receptor y declaración/pago de impuestos a cargo del contratista** — a prorratear.

### 10.3 Modalidad de contratación

**✅ VIABLE.** Acepta persona jurídica. Documentación societaria estándar. Legislación aplicable **Chile** (sede OLACEFS SE) — aceptable, no obliga a tener representación legal en Chile.

### 10.4 Alcance vs presupuesto

**⚠️ REVISAR.** El scope entrega del contratista pide 5 productos sustantivos + 12 meses de soporte post-garantía cotizados aparte, por un presupuesto cerrado de USD 12.000 y plazo de 60 días. Horas estimadas: ~647 h → rate implícito USD 18,55/h. **Factible pero con margen apretado** y poco espacio para scope creep.

### 10.5 Garantía 3 meses + cesión IP indefinida + confidencialidad perpetua

**⚠️ REVISAR.** Carga jurídica más alta que V1/V2 (que eran privadas). Compatible con KLG como contratista si no se busca reutilizar artefactos del proyecto.

### 10.6 Cofinanciamiento ambiguo

**⚠️ REVISAR.** El punto 6 de la propuesta técnica obliga a declarar "Monto del cofinanciamiento". No está definido quién lo aporta. **Debe aclararse con la contraparte técnica (AGN/CGID) antes de ofertar.** Posibles interpretaciones:
  - (a) Aporte propio del contratista en especie/dinero → afecta margen
  - (b) Aporte de otra fuente (p. ej. AGN como contraparte técnica)
  - (c) Estimación del valor de mercado del servicio que excede los USD 12.000

### 10.7 Software libre explícito en el perfil del contratista

**✅ VIABLE.** KLG trabaja con stack open source (Node, React, PostgreSQL). Documentable con proyectos previos.

---

## 11. Veredicto preliminar

**VIABLE — con 3 aclaraciones previas obligatorias antes de ofertar:**

1. **Cofinanciamiento:** aclarar qué significa el "Monto del cofinanciamiento" exigido en la propuesta técnica (punto 6).
2. **Datos bancarios USD:** confirmar que KLG puede recibir transferencias internacionales en USD sin complicaciones operativas.
3. **Soporte 12 meses:** definir el modelo comercial del soporte post-garantía (horas incluidas, tarifa por fuera, condiciones de renovación).

**Recomendación comercial:**
- Ofertar por el **techo del TDR (USD 12.000)** para el desarrollo + cotizar aparte **USD 150-250/mes** por el soporte 12 meses (= USD 1.800-3.000 línea anual adicional).
- Equipo propuesto: **1 Tech Lead + 1 Fullstack + 1 QA/PM** a lo largo de 60 días (equivalente a ~2,5 FTE promedio).
- Reutilizar aprendizajes de las propuestas V1/V2 (ya tenemos modelado de dimensiones/subdimensiones/indicadores y flujo de reportes PDF/Excel).

---

**Fin del informe.**
