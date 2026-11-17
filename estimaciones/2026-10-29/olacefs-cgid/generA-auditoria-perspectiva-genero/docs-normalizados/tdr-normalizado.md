---
rol: tdr
tipo: pdf-escaneado
origen: inbox/olacefs-cgid/generA-auditoria-perspectiva-genero/TDR-CGID-VF.pdf
codigo: 01/OLACEFS/SE/CGID/2026
version: 26.10.2026
fecha_elaboracion: 2026-10-26
paginas: 17
---

# TDR 01/OLACEFS/SE/CGID/2026 — Sistema Informático Géner.A

**Convocante:** Secretaría Ejecutiva de la OLACEFS
**Contraparte técnica:** Comisión sobre Género, Inclusión y Diversidad (CGID), presidida por la Auditoría General de la Nación Argentina (AGN)
**Objeto:** Diseño, desarrollo, parametrización, implementación, puesta en producción y transferencia del sistema informático web **Géner.A**

---

## I. Antecedentes

Géner.A es una herramienta metodológica orientada a incorporar la perspectiva de género en el control gubernamental mediante criterios homogéneos, procedimientos estandarizados e información comparable. Permite evaluar la incorporación de la perspectiva de género tanto en la estructura institucional de los organismos públicos como en el diseño, implementación, seguimiento y evaluación de las políticas públicas.

La herramienta se compone de dos ejes:
- **Eje N°1:** Índice de Medición de la Perspectiva de Género en el Ámbito Institucional (**IMPGAI**) — versiones nacional y regional.
- **Eje N°2:** Índice de Medición de la Perspectiva de Género en las Políticas Públicas (**IMPGPP**).

La experiencia de aplicación con Entidades Fiscalizadoras (EF) evidenció la conveniencia de contar con una solución informática que simplifique la carga, validación y análisis, automatice el cálculo de los índices, reduzca errores manuales, preserve la trazabilidad y genere reportes estandarizados.

La plataforma deberá ser segura, escalable y operable, **sin dependencia permanente del proveedor**.

## II. Objetivo general

Prestar servicios profesionales para el diseño, desarrollo, parametrización, implementación, puesta en producción y transferencia del sistema informático web Géner.A. El sistema deberá integrar y operacionalizar las metodologías IMPGAI e IMPGPP conforme a las guías entregadas por la contraparte técnica, calcular automáticamente los índices, cargar y validar información, publicar documentos aprobados, generar reportes PDF/Excel con trazabilidad e incluir soporte, actualizaciones y mantenimiento.

## III. Objetivos específicos

- Diseñar y desarrollar un sistema web accesible e intuitivo, alineado con la identidad visual de Géner.A y apto para computadoras, tabletas y dispositivos móviles.
- Implementar y parametrizar las variantes **IMPGAI Argentina, IMPGAI Regional e IMPGPP**, aplicables de forma individual o combinada según defina cada usuario autorizado por EF.
- Automatizar el cálculo del IMPGAI y del IMPGPP, incluyendo dimensiones, subdimensiones, indicadores, categorías y resultados globales, conforme a las fórmulas y reglas metodológicas aprobadas, sin alterarlas.
- Implementar gestión de usuarios, perfiles y permisos.
- Facilitar carga de respuestas, gestión de información, carga de informes de auditoría aprobados por cada EF con mecanismos de validación, guardado de borradores e historial de cambios.
- Desarrollar generación y exportación de reportes estandarizados en PDF y Excel.
- Publicación y comparación de reportes entre EF, períodos, políticas y/u organismos públicos (post-validación).
- Repositorio público de guías metodológicas, novedades, información institucional, preguntas frecuentes y canal de ayuda.
- Mecanismos de seguridad (confidencialidad, integridad, disponibilidad, controles de acceso, respaldo y recuperación).
- Puesta en producción con pruebas funcionales y técnicas (compatibilidad, accesibilidad, seguridad, rendimiento).
- Soporte y mantenimiento conforme a los niveles de servicio establecidos.

## IV. Resultados esperados

- **Sistema informático web operativo** con interfaz fácil, intuitiva y amigable.
- Implementación de la totalidad de la herramienta Géner.A contemplando los tres índices metodológicos, con documentos de ayuda y canal de comunicación con el equipo responsable.
- **Resultados automáticos** del IMPGAI e IMPGPP mediante reportes PDF/Excel confiables, reproducibles, con historial por usuario y edición de resultados en caso de ser necesario.
- **Administración descentralizada** con perfiles diferenciados para la CGID y para los usuarios de cada EF.
- **Trazabilidad y auditoría**: registro de accesos y operaciones (altas, modificaciones, eliminaciones lógicas, cambios de estado, exportaciones, versiones de cálculo, publicación de resultados).
- **Continuidad operativa**: copias de seguridad, restauración probada, monitoreo, soporte y mantenimiento.
- **Prueba piloto** en ambiente preproductivo + pase a productivo con aprobación del equipo técnico.
- **Ajustes y mejoras** derivados de la prueba piloto.
- Tecnologías ampliamente utilizadas, con soporte vigente, documentación disponible y **sin licencias restrictivas**. Debe evitarse que la solución dependa de herramientas, bibliotecas o servicios pagos no contemplados expresamente en la contratación.

## V. Requerimientos funcionales

Metodología ágil e incremental. El contratista debe proponer plan de trabajo, repositorio de incidencias y tablero de seguimiento accesible para la contraparte técnica. Reuniones de seguimiento, demostraciones y validaciones.

### Gestión de usuarios y perfiles

| Perfil mínimo | Alcance principal |
|---|---|
| **Administración general CGID** | Gestionar plataforma, crear usuarios, contenidos, reportes y estadísticas de informes aprobados y publicados. NO accede a información cargada por Responsables de auditoría de cada EF, pero sí al estado de los proyectos por EF (en carga, borrador y final). |
| **Responsable de auditoría (EF)** | Solicita aprobación de usuarios de su entidad, carga datos para la calculadora, visualiza y descarga reportes, revisa resultados, cambia estado del proyecto, valida publicación del reporte con informe de auditoría aprobado por la EF. Debe tener acceso a historial de cambios del proyecto. Solo accede a información de su propio proyecto. |
| **Usuario público (sin registrar)** | Consulta guías, novedades, información institucional y resultados de informes ya validados. Sin acceso a información preliminar de la EF. |

El sistema debe permitir crear, editar, desactivar y reactivar cuentas; garantizar ingreso seguro; contar con matriz configurable de roles y permisos. Login mediante correo electrónico y contraseña.

**Mecanismo de registro**

- Sistema combinado: la cuenta de administración general CGID aprueba/rechaza/activa/desactiva por mail institucional **genera-a-res@ang.gov.ar**.
- Cada agente de EF entra, completa datos y crea cuenta con mail institucional. Queda pendiente de aprobación por admin CGID. Validada, se le asigna rol y permisos.
- Mecanismo de recuperación de contraseña.
- Al enviar el informe de auditoría aprobado por EF en PDF, el proyecto queda aprobado y **sin posibilidad de modificación**.
- Máximo **2 usuarios por proyecto**, un documento final aprobado por proyecto en formato PDF.

### Motor de cálculo de los índices

Debe calcular IMPGAI e IMPGPP según fórmulas, ponderaciones, reglas de aplicabilidad y categorías definidas por la contraparte técnica. **El proveedor no podrá interpretar ni modificar dichas reglas sin aprobación escrita.**

- **Parametrizar** cada versión metodológica mediante código, denominación, vigencia, estado y fecha de publicación.
- **Mantener inalterables los resultados históricos**: cada proyecto conserva la versión metodológica con la que fue calculado.
- Mostrar **resultados parciales y totales**, desglose por dimensión, subdimensión e indicador, categoría seleccionada, justificación de respuesta (cuando se solicite) y puntaje alcanzado.
- Permitir **simulación o vista preliminar** antes del cierre, diferenciada del reporte final aprobado.
- Registrar fecha, usuario y datos de entrada utilizados en cada cálculo o recálculo.
- Incorporar en cada indicador un campo "observaciones" (hasta 150 caracteres).

### Contenidos de los proyectos de auditoría

- EF/EFS
- Objeto de auditoría
- Organismo auditado
- Período auditado
- Selección del índice / de los índices
- Modalidad de aplicación

### Reportes y analítica

| Salida | Contenido mínimo | Formato |
|---|---|---|
| **Reporte de auditoría** | Alcance, versión metodológica, resultados por eje y por nivel, observaciones y anexos. Estados: en carga, en borrador, final. | PDF y Excel |
| **Registro de actividad** | Operaciones relevantes filtradas por usuario, fecha, objeto y acción. | Excel |

Los archivos deben incluir fecha y hora de generación, usuario emisor, identificador de auditoría, versión del reporte y versión metodológica. PDF y Excel deben mantener el diseño asociado al logotipo de Géner.A.

### Guías, contenidos y resultados regionales

- **Guías metodológicas**: repositorio administrable para publicar las guías del IMPGAI Argentina, IMPGAI Regional e IMPGPP y criterios de evaluación (título, descripción, versión, fecha, archivo descargable).
- **Acerca de Géner.A**: contenido institucional (objetivos, antecedentes, equipo responsable, canal de difusión).
- **Preguntas frecuentes**: listado administrable organizado por temas.
- **Novedades**: publicaciones con título, fecha, resumen, contenido e imágenes.
- **Resultados**: panel público con estadísticas agregadas, filtros y acceso a reportes Géner.A e informes de auditoría validados por cada EF.
- La publicación debe respetar el circuito de validación institucional y excluir borradores, observaciones internas y datos reservados.

### Soporte, mantenimiento y niveles de servicio

- **Garantía correctiva mínima de 3 meses desde la puesta en producción.**
- El oferente deberá **cotizar por separado** el soporte **correctivo, adaptativo, preventivo y evolutivo menor por 12 meses**, con opción de renovación.

## VI. Actividades a desarrollar por el contratista

5 productos obligatorios:

| N.° | Actividad | Producto | Explicación |
|---|---|---|---|
| 1 | Elaboración de perfiles de usuarios | **Producto 1. Perfiles de usuarios** | Permisos, estados, carga, revisión, validación, publicación, exportación, historial, segregación de datos |
| 2 | Elaboración del motor de cálculo | **Producto 2. Motor de cálculo** | Motor IMPGAI/IMPGPP coincidente con casos de prueba y resultados de referencia aprobados por contraparte técnica |
| 3 | Elaboración de reportes | **Producto 3. Reportes de resultados** | PDF/Excel completos, legibles, consistentes y reproducibles |
| 4 | Elaboración de repositorio metodológico | **Producto 4. Repositorio con material técnico** | Guías metodológicas, criterios, Acerca de, FAQ, Novedades, Resultados por EF/EFS |
| 5 | Revisión final | **Producto 5. Prueba piloto** | Pruebas de seguridad, accesibilidad, compatibilidad, carga, respaldo y restauración |

**El contratista se compromete a:**
- Ejecutar el servicio de buena fe con máximo cuidado y dedicación.
- Conocer y aplicar lo descrito en el documento.
- Sujeción estricta a lo establecido.
- Abstenerse de implementar cambios no considerados o no autorizados por contraparte técnica.
- **Implementar reuniones virtuales (sprints) cada 15 días con metodologías ágiles** (revisión, validación, ajuste y planificación).

## VII. Presupuesto, financiamiento y formas de pago

**Monto total: USD 12.000,00** (doce mil dólares estadounidenses) financiados por la Secretaría Ejecutiva de la OLACEFS, con cargo al presupuesto aprobado mediante Acuerdos 1724 y 1725 de la Reunión Extraordinaria del Consejo Directivo (18-dic-2025), descrito en el Plan Operativo Anual 2026 de la CGID.

Pagos por transferencia electrónica internacional en USD, en plazo no mayor a **10 días hábiles (en Chile)** desde la correcta recepción de:
- Informe técnico de aprobación y satisfacción de conformidad.
- Boleta, factura o nota de venta.
- Productos revisados y validados por la contraparte técnica.

| N° cuota | Productos | Conforme | % total |
|---|---|---|---|
| **Cuota 1** | Productos 1, 2, 3 y 4 | Pago contra entrega y aprobación de los Productos 1-4 | **80 %** |
| **Cuota 2** | Producto 5 (prueba piloto) | Pago contra entrega y aprobación del Producto 5 | **20 %** |
| **TOTAL** | | | 100 % |

- OLACEFS cubre costos bancarios del banco emisor.
- **El contratista** se responsabiliza por costos del banco intermediario, banco receptor, y declaración/pago de impuestos derivados.

## VIII. Plazo de ejecución

**60 días corridos desde la firma del contrato.**

| N° | Actividad | Producto | Plazo |
|---|---|---|---|
| 1 | Perfiles de usuarios | Producto 1 | A los 15 días hábiles posteriores a firma |
| 2 | Motor de cálculo | Producto 2 | A los siguientes 15 días corridos |
| 3 | Reportes | Producto 3 | A los siguientes 15 días corridos |
| 4 | Repositorio metodológico | Producto 4 | A los siguientes 7 días corridos |
| 5 | Revisión final / Prueba piloto | Producto 5 | A los siguientes 7 días corridos |

## IX. Perfil del contratista

| Requisito | Medio de verificación |
|---|---|
| Título profesional de pregrado o superior en Ingeniería Informática / Computación / Sistemas / Ciencias de la Computación / Tecnologías de la Información o carreras afines | Copia de títulos del líder de equipo y/o persona que desarrollará el proyecto |
| Experiencia comprobable en consultoría y servicios TI (infraestructura, SO, redes, bases de datos, seguridad informática, **desarrollo e implementación con software libre**) | CV, contratos, órdenes de servicio, certificados, constancias, cartas de recomendación |
| Experiencia en capacitación y transferencia de conocimientos a profesionales y usuarios TI | Certificados de relatoría, constancias de capacitación, programas de formación ejecutados |
| Experiencia en liderazgo, coordinación de equipos y gestión de proyectos tecnológicos, con capacidad de colaborar con equipos multidisciplinarios | CV, certificados laborales, cartas de recomendación |
| Documentación que acredite personalidad natural o jurídica conforme a legislación del país de residencia | Documento de identidad (persona natural) o documentos de legal existencia y facultades del representante (persona jurídica) |
| Datos bancarios | Copia reciente de carátula o estado de cuenta bancaria (últimos 3 meses) con titularidad y recepción en USD |

## X. Propuesta técnica y económica

El contratista deberá presentar propuesta con:

1. Datos de identificación de la persona natural o jurídica y experiencia en proyectos similares.
2. Datos de contacto (dirección, teléfonos, correos).
3. Nombre del proyecto a desarrollar conforme a los TDR.
4. Objeto y resultados en correspondencia con el objetivo general y objetivos específicos.
5. **Monto solicitado en USD.**
6. **Monto del cofinanciamiento.**
7. Duración del proyecto acorde a los TDR.
8. Descripción y justificación del proyecto.
9. Indicadores.
10. Metodología acorde al trabajo, según criterio profesional.
11. Requisitos técnicos, tecnológicos y especificaciones acordes a los TDR.
12. Cronograma y plan de trabajo.
13. CV del líder del equipo y/o persona que desarrollará el proyecto.
14. Documentación que acredite los puntos anteriores y lo señalado en el apartado "Perfil del contratista".

## XI. Coordinación y supervisión

- Coordinación/supervisión: **Presidencia de la CGID**, a cargo de la **Auditoría General de la Nación Argentina (AGN)**.
- La CGID es la "Contraparte técnica": aprueba o rechaza productos y requiere los pagos correspondientes.
- Autorización y gestión final de los pagos: Secretaría Ejecutiva de la OLACEFS.
- Comunicación continua y fluida entre las partes.
- Legislación aplicable: **país sede de la Secretaría Ejecutiva** (Chile).

## XII. Confidencialidad

- Reserva y confidencialidad estricta sobre antecedentes, información y documentación.
- Prohibido darla a conocer a terceros o difundirla sin autorización previa y escrita de la Secretaría Ejecutiva.
- Aplica al contratista, su personal directo e indirecto, asesores, subcontratistas y personal de estos, con **responsabilidad solidaria**.
- Subsiste **indefinidamente** aun después del término del contrato.

## XIII. Propiedad de la información

- Todos los productos, informes, documentos, bases de datos y resultados, así como los **derechos patrimoniales de autor**, son de **propiedad exclusiva de OLACEFS**.
- Cesión total, exclusiva, **indefinida y sin limitación territorial** desde su creación, sin pago adicional.
- El contratista no podrá usar, publicar, reproducir ni divulgar los productos sin autorización escrita de OLACEFS.
- OLACEFS reconocerá la autoría cuando corresponda.
- El contratista declara y garantiza que los productos son de su autoría original, que no infringen derechos de terceros y se obliga a mantener indemne a OLACEFS frente a reclamos.

---

**Fecha de elaboración:** 26 de octubre de 2026
