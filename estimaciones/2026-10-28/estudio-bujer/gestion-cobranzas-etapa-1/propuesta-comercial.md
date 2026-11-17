# Propuesta Comercial

## Sistema de Gestión de Cobranzas — Etapa 1

**Cliente:** Estudio Bujer
**Proveedor:** KLG
**Fecha de emisión:** 28 de octubre de 2026
**Validez de la propuesta:** 30 días corridos desde la fecha de emisión
**Referencia:** KLG-BUJ-2026-10

---

## 1. Resumen ejecutivo

KLG propone desarrollar la primera etapa del Sistema de Gestión de Cobranzas del Estudio Bujer: una solución a medida construida sobre tecnología moderna, pensada para la operación diaria del estudio y preparada para evolucionar en etapas posteriores.

La primera etapa cubre el **circuito administrativo completo**: desde el registro de un cliente acreedor y su cartera, pasando por el alta del deudor y su expediente, hasta la aplicación de un pago validado y el seguimiento de los pendientes del equipo.

| Dato clave | Valor |
|---|---:|
| **Horas totales de desarrollo** | **1.000 horas** |
| **Valor hora** | **USD 20** |
| **Inversión total** | **USD 20.000** |
| **Plazo de ejecución** | **12 semanas** (aprox. 3 meses) |
| **Modalidad de trabajo** | Remota, con reuniones periódicas vía videoconferencia |
| **Hitos de pago** | 4 cuotas (30% / 30% / 25% / 15%) |
| **Garantía técnica post-entrega** | 2 meses |
| **Propiedad del código fuente** | 100% del Estudio Bujer |

---

## 2. Contexto y problemática

El Estudio Bujer gestiona cobranzas por cuenta de múltiples clientes acreedores. En la operación actual se identifican fricciones recurrentes que impactan la eficiencia diaria y la trazabilidad de la gestión:

- Dispersión de información entre múltiples herramientas y planillas.
- Dificultad para consolidar el estado de cada deudor cuando pertenece a más de una cartera.
- Ambigüedad entre un pago informado y un pago validado como ingreso real.
- Falta de visibilidad consolidada sobre pendientes del día.
- Riesgo de modificaciones no trazables en los planes de pago acordados.

La solución propuesta aborda estos puntos como objetivos de diseño de la primera etapa.

---

## 3. Objetivos del proyecto

### 3.1 Objetivo general

Implementar una plataforma web de uso interno del estudio que **centralice la gestión administrativa de cobranzas**, elimine la fragmentación operativa actual y provea una base técnica robusta sobre la cual incorporar nuevas capacidades en etapas futuras.

### 3.2 Objetivos específicos

1. **Unificar** en una única interfaz la operación cotidiana del equipo (bandeja diaria).
2. **Estructurar** la información de clientes acreedores, carteras, deudores y expedientes.
3. **Formalizar** el ciclo de pagos: desde la carga de un comprobante informado hasta su validación por un usuario autorizado.
4. **Trazabilidad** completa de modificaciones sobre planes de pago, pagos y accesos.
5. **Habilitar** una matriz de roles y permisos acorde a las responsabilidades del equipo.
6. **Garantizar** la autonomía del estudio sobre el sistema post-entrega: cuentas, datos y código fuente bajo control del cliente.

---

## 4. Alcance detallado — Etapa 1

### 4.1 Inicio y bandeja diaria

Central de control unificada que agrupa automáticamente los pendientes del día del equipo.

- Vista consolidada de tareas pendientes con fecha prevista y responsable asignado.
- Pagos y comprobantes que todavía requieren validación.
- Cuotas y compromisos con vencimiento próximo o atrasado.
- Casos sin acción de seguimiento registrada según el criterio acordado con el estudio.
- Indicadores operativos del día (pagos por validar, vencimientos atrasados, cantidad de casos activos).
- Filtros por responsable, por cartera, por estado.

### 4.2 Clientes acreedores y carteras

Estructuración de los clientes para los que el estudio gestiona cobranzas.

- Alta, consulta y edición de clientes acreedores (empresas o personas).
- Ficha unificada: datos de identificación, contactos institucionales, condiciones comerciales acordadas.
- Gestión de **carteras** como entidad propia: un cliente puede entregar múltiples carteras en distintos períodos.
- Vinculación de expedientes a su cartera y cliente de origen.
- Historial de carteras recibidas por cliente.

### 4.3 Deudores y expedientes

Ficha unificada del deudor con todos los antecedentes de contacto y gestión.

- Búsqueda por DNI, nombre o identificador externo del caso.
- Datos de la persona y sus contactos, con posibilidad de actualización.
- Deudas vinculadas con su acreedor y cartera de origen.
- Importe registrado, pagos confirmados, saldo pendiente.
- Planes de pago, comprobantes y compromisos asociados.
- Notas y gestiones que registran qué se conversó y cuál es la próxima acción.
- **Un mismo deudor puede estar vinculado a múltiples expedientes de distintos acreedores sin que las deudas se crucen.**

### 4.4 Planes de pago y cuotas

Registro estructurado de propuestas de pago y planes acordados.

- Registro de **propuestas** preparadas por un operador, diferenciadas de un **plan ya acordado**.
- Carga de condiciones autorizadas: importe, cantidad de cuotas, fechas de vencimiento.
- Cronograma automático de cuotas con importe, vencimiento y estado.
- Consulta de pagos aplicados y montos pendientes.
- Modificación del plan por usuarios autorizados con **historial completo del cambio** (quién, cuándo, qué).

### 4.5 Pagos y comprobantes

Workflow formal entre la carga de un comprobante informado y la validación del ingreso real.

- Carga manual de pago: importe, fecha, referencia, expediente correspondiente.
- Adjunto del comprobante recibido cuando esté disponible.
- Separación clara entre **"pago informado"** y **"pago validado"**.
- Revisión y validación por un usuario autorizado, identificado como responsable del acto.
- Aplicación del pago validado a la deuda y a la cuota o concepto correspondiente.
- Actualización automática del saldo y del estado de cumplimiento.
- Registro inmutable de los eventos relevantes (carga, validación, corrección).

*Nota de alcance: La verificación del ingreso efectivo del dinero se realiza en los medios que hoy utiliza el estudio. En esta etapa el sistema **no** consulta movimientos bancarios automáticamente ni valida la autenticidad de un comprobante.*

### 4.6 Accesos y administración del sistema

Gestión de usuarios y roles acorde a las responsabilidades del equipo.

- Alta, edición y desactivación de usuarios.
- Definición de roles con permisos agrupados por responsabilidad.
- Separación operativa entre: consultar información, cargar gestiones, validar pagos, modificar planes.
- Bitácora de eventos sensibles (validaciones de pagos, modificaciones de planes, cambios de permisos).
- Matriz definitiva de permisos a acordar con el estudio durante el relevamiento inicial.

---

## 5. Fuera del alcance de la Etapa 1

Para dejar en claro el contorno comercial y técnico, los siguientes elementos **no** están incluidos en esta propuesta y se tratarán como etapas posteriores (sujetas a cotización independiente):

- Integración con WhatsApp u otros canales de mensajería automatizada.
- Generación de cupones de pago con Siro u otros medios digitales.
- Telefonía integrada con Anura u otras plataformas.
- Liquidaciones a clientes acreedores por período.
- Facturación electrónica con ARCA.
- Importación masiva de carteras desde Excel.
- Indicadores gerenciales avanzados y agenda unificada.
- Conexión automática con bancos.
- Reconstrucción de históricos previos a la puesta en producción.
- Gestión judicial (expedientes, oficios, mandamientos).

Estos componentes podrán incorporarse en una **Etapa 2** una vez consolidada la primera.

---

## 6. Enfoque metodológico

### 6.1 Modalidad general

KLG trabaja con **ciclos cortos de entrega** (sprints de dos semanas) con revisión conjunta del avance al cierre de cada ciclo. El objetivo es que el estudio tenga **visibilidad continua** del progreso y pueda ajustar prioridades sin fricción.

### 6.2 Especificación guiada por documentación

KLG aplica una metodología que combina:

- Documentación técnica elaborada antes de implementar cada módulo.
- Generación acelerada de código base, pruebas unitarias y documentación mediante herramientas especializadas.
- Revisión y verificación humana de cada entregable antes de pasarlo al estudio.

Este enfoque permite entregar más valor en menor tiempo, manteniendo una calidad de código consistente y una documentación siempre actualizada.

### 6.3 Validación con cartera piloto

Al cierre de cada módulo, se ejecutará un **recorrido completo** con una cartera piloto acordada con el estudio: crear un expediente, registrar un plan, cargar un comprobante, validar un pago y consultar el saldo y los pendientes. Esto asegura que la validación operativa precede siempre a la aceptación formal del hito.

### 6.4 Comunicación

- Reunión semanal de seguimiento (30-45 min por videoconferencia).
- Reunión de cierre de sprint cada dos semanas (60 min por videoconferencia).
- Canal asíncrono de consultas durante la ejecución (WhatsApp o email).
- Minuta escrita de cada reunión relevante.

---

## 7. Stack tecnológico

### 7.1 Base técnica

Todo el sistema se despliega sobre **Google Cloud Platform (GCP)**, una infraestructura de clase empresarial, estable y con amplia disponibilidad global.

| Componente | Tecnología | Rol |
|---|---|---|
| **Frontend** | Next.js + React + TypeScript | Interfaz web del sistema |
| **Hosting de la aplicación** | Google Cloud Run | Despliegue del frontend y de la API en contenedores escalables |
| **Base de datos** | Google Cloud SQL (PostgreSQL) | Almacenamiento transaccional del sistema |
| **Autenticación** | Firebase Authentication | Login, usuarios y gestión de sesiones |
| **Almacenamiento de archivos** | Google Cloud Storage | Comprobantes de pago y documentos adjuntos |
| **Funciones de apoyo** | Google Cloud Functions | Tareas programadas y procesos asíncronos puntuales |
| **Logs y monitoreo** | Google Cloud Logging + Monitoring | Observabilidad del sistema en producción |
| **Repositorio de código** | GitHub (privado, acceso al estudio) | Control de versiones |
| **Dominio** | A gestionar con el estudio | URL productiva |

### 7.2 Justificación del stack

- **Infraestructura empresarial Google:** GCP ofrece SLA, seguridad, backups automáticos y disponibilidad regional de clase bancaria, con presencia en Sudamérica (región São Paulo) para baja latencia desde Argentina.
- **Stack moderno y mantenible:** Next.js + PostgreSQL es un stack con amplia disponibilidad de talento técnico argentino para evoluciones futuras.
- **Costos iniciales bajos:** varios componentes de GCP ofrecen tier gratuito suficiente para el volumen inicial del estudio (Cloud Run, Firebase Auth, Cloud Storage); el único costo relevante al arranque es la base de datos.
- **Escalabilidad transparente:** el consumo crece de forma predecible según el uso real del sistema.
- **Portable:** el código es estándar y cualquier equipo full-stack moderno puede retomarlo si el estudio decide cambiar de proveedor técnico en el futuro.

### 7.3 Costos de infraestructura

Los costos de la infraestructura en Google Cloud **no están incluidos** en esta propuesta: el estudio contrata directamente con Google Cloud, con su propio medio de pago y cuenta de facturación bajo su control. KLG asesora en el setup inicial de la cuenta y en la configuración de alertas de presupuesto para evitar sorpresas.

El costo mensual de la infraestructura **depende del uso real del sistema**: cantidad de usuarios activos, volumen de deudores y expedientes cargados, cantidad de comprobantes almacenados, horas de actividad diaria. A continuación, un rango estimativo por etapa de uso:

| Etapa de uso | Costo mensual estimado | Driver principal |
|---|---:|---|
| **Arranque** (primeros meses, carga progresiva) | **desde USD 40 / mes** | Cloud SQL (base de datos PostgreSQL) |
| **Operación estable** (sistema en régimen) | USD 60 – 120 / mes | Base de datos + almacenamiento de comprobantes |
| **Crecimiento** (volumen alto de carteras y adjuntos) | USD 120 – 200 / mes | Base de datos de mayor capacidad + storage |

Las cifras son estimaciones de referencia. Google Cloud factura por consumo real al estudio, mes a mes, con detalle itemizado. KLG recomienda configurar un **presupuesto con alerta al 80%** desde el inicio para que el estudio tenga control de los costos.

---

## 8. Equipo de trabajo asignado

| Rol | Perfil | Dedicación promedio |
|---|---|---|
| **Tech Lead / Backend Senior** | Arquitectura, decisiones técnicas, lógica financiera sensible, API | ~50% durante 12 semanas |
| **Fullstack Developer** | Interfaces, módulos funcionales, integración con Google Cloud | ~50% durante 10 semanas |
| **Project Manager** | Coordinación con el estudio, relevamiento, documentación, QA funcional, handover | ~25% durante 12 semanas |

El equipo trabajará en **modalidad remota** desde Argentina, con disponibilidad en horario comercial para reuniones de coordinación.

---

## 9. Cronograma y hitos

El proyecto se estructura en **12 semanas** divididas en **4 hitos**. Cada hito concluye con una demostración funcional al estudio y la aceptación formal del entregable.

| Hito | Semanas | Alcance principal | % Pago |
|---|---|---|---:|
| **1. Arranque y relevamiento** | 1-2 | Firma de contrato, relevamiento operativo, matriz de permisos acordada, setup de infraestructura, repositorio y ambientes de trabajo | **30%** |
| **2. MVP técnico** | 3-6 | Módulos: *Clientes acreedores y carteras* + *Deudores y expedientes* + base de *Accesos y administración*. Operativos en ambiente de staging. | **30%** |
| **3. MVP funcional** | 7-10 | Módulos: *Planes de pago y cuotas* + *Pagos y comprobantes* + *Inicio y bandeja diaria*. Validación con cartera piloto acordada. | **25%** |
| **4. Entrega y puesta en producción** | 11-12 | Pruebas finales, capacitación al equipo del estudio, puesta en producción, handover formal, documentación completa, transferencia de accesos. | **15%** |

### 9.1 Cronograma detallado

**Semanas 1-2 — Hito 1: Arranque y relevamiento**
- Reunión de kick-off con el estudio.
- Relevamiento de reglas operativas específicas.
- Acuerdo de matriz de permisos y roles.
- Setup de cuenta de Google Cloud y proyecto del estudio (Cloud Run, Cloud SQL, Firebase Auth, Cloud Storage), GitHub y dominio.
- Setup de ambientes de desarrollo, staging y producción.
- Entrega de documento de alcance firmado.

**Semanas 3-6 — Hito 2: MVP técnico**
- Modelo de datos consolidado en Cloud SQL (PostgreSQL).
- Autenticación operativa.
- Módulo *Clientes acreedores y carteras* funcional.
- Módulo *Deudores y expedientes* funcional.
- Primera versión del módulo *Accesos y administración*.
- Entorno de staging accesible por el estudio para pruebas.

**Semanas 7-10 — Hito 3: MVP funcional**
- Módulo *Planes de pago y cuotas* funcional.
- Módulo *Pagos y comprobantes* con workflow de validación.
- Módulo *Inicio y bandeja diaria* consolidado.
- Validación completa con cartera piloto acordada.
- Correcciones de observaciones de los sprints anteriores.

**Semanas 11-12 — Hito 4: Entrega y puesta en producción**
- Pruebas finales de integración.
- Capacitación al equipo del estudio (dos sesiones de 90 minutos cada una por videoconferencia).
- Puesta en producción del sistema.
- Entrega de documentación técnica y de usuario.
- Handover formal, transferencia de todas las cuentas y accesos al estudio.
- Firma del acta de recepción conforme.

---

## 10. Inversión y forma de pago

### 10.1 Inversión total

| Concepto | Valor |
|---|---:|
| Desarrollo Etapa 1 (1.000 horas) | **USD 20.000** |

Equivalente estimado al dólar MEP del día de emisión de esta propuesta: **ARS 30.974.000** (TC MEP referencial del día: 1.548,7). *El valor en pesos se actualizará al dólar MEP vigente el día de emisión de cada factura.*

### 10.2 Forma de pago

El pago se realizará en **cuatro cuotas** vinculadas a los hitos descritos en el punto 9:

| Hito | Monto USD | Fecha estimada |
|---|---:|---|
| 1 — Al firmar y arrancar | **USD 6.000 (30%)** | Semana 1 |
| 2 — Al cerrar MVP técnico | **USD 6.000 (30%)** | Semana 6 |
| 3 — Al cerrar MVP funcional | **USD 5.000 (25%)** | Semana 10 |
| 4 — Al puesta en producción + handover | **USD 3.000 (15%)** | Semana 12 |

### 10.3 Medios y condiciones de pago

- **Moneda de facturación:** USD con conversión a ARS al dólar MEP del día de emisión de cada factura (modalidad habitual para contratos de desarrollo IT en Argentina).
- **Alternativa:** facturación en USD y pago vía transferencia internacional, criptoactivos estables (USDT/USDC) u otros medios acordados.
- **Plazo de pago:** 7 días corridos desde la emisión de cada factura.
- **No incluye:** IVA, retenciones u otros impuestos nacionales, que se aplicarán según la condición fiscal del estudio al momento de facturar.
- **Costos de infraestructura:** fuera del alcance de esta propuesta (ver punto 7.3).

---

## 11. Entregables

### 11.1 Entregables técnicos

Al cierre del proyecto, el estudio recibirá:

- **Código fuente completo** del sistema (frontend y backend) en el repositorio GitHub del estudio.
- **Base de datos** productiva operativa en Google Cloud SQL.
- **Documentación técnica**: arquitectura general, modelo de datos, decisiones técnicas tomadas, guía de despliegue, configuración de ambientes.
- **Documentación funcional**: manual de usuario con capturas y flujos, matriz de permisos definitiva, guía rápida por rol.
- **Scripts de inicialización** y seeds mínimos para arrancar la operación.
- **Credenciales administrativas** de todas las plataformas (Google Cloud, GitHub, dominio).

### 11.2 Entregables operativos

- **Dos sesiones de capacitación** al equipo del estudio (90 min cada una, por videoconferencia, grabadas).
- **Acta de recepción conforme** firmada por ambas partes.

---

## 12. Garantía técnica post-entrega

KLG garantiza por **dos (2) meses** contados desde la aceptación formal del Hito 4 la **corrección sin costo** de:

- Defectos funcionales reproducibles atribuibles al desarrollo.
- Comportamientos que difieran de lo especificado en los documentos de aceptación.
- Errores que impidan la operación normal del sistema.

**La garantía NO cubre:**

- Nuevas funcionalidades solicitadas después de la aceptación.
- Cambios de alcance o reglas operativas no previstas en Etapa 1.
- Costos de infraestructura (son del estudio desde el inicio).
- Errores derivados de modificaciones hechas por terceros sobre el código entregado.
- Soporte de uso o capacitación adicional al equipo.

### 12.1 Canal de garantía

- Email dedicado o canal de WhatsApp acordado.
- Tiempo de respuesta: **máximo 2 días hábiles** desde el reporte.
- Tiempo de solución: según severidad y complejidad, informado en el diagnóstico.

### 12.2 Continuidad después de la garantía

Al cierre del período de garantía, el estudio puede contratar un **plan mensual de soporte y evolución** del sistema. Las opciones y condiciones están detalladas en la **Sección 13** de esta propuesta.

---

## 13. Planes de soporte y evolución mensual — opcional

Al cierre del período de garantía (mes 5 desde el arranque del proyecto), el estudio puede contratar un **plan mensual** para asegurar la continuidad operativa del sistema y seguir evolucionándolo sin necesidad de contratar un nuevo proyecto. Los planes son **opcionales**, se contratan por mes y se pueden cambiar, pausar o cancelar con 30 días de aviso.

### 13.1 Opciones disponibles

Se ofrecen tres planes, pensados para distintos niveles de evolución del sistema:

| Plan | Horas incluidas | Precio mensual | Valor hora efectivo | Ideal para |
|---|---:|---:|---:|---|
| **Esencial** (correctivo + soporte) | 10 h / mes | **USD 250** | USD 25/h | Sistema estable, pocas mejoras; el estudio solo quiere red de soporte. |
| **Evolutivo Estándar** *(recomendado)* | 20 h / mes | **USD 440** | USD 22/h | Mejoras y ajustes frecuentes, nuevos reportes, pequeñas funcionalidades. |
| **Evolutivo Plus** | 40 h / mes | **USD 800** | USD 20/h | Avanzar sostenidamente hacia Etapa 2 por bloques, sin arrancar un proyecto nuevo. |

### 13.2 Qué incluyen todos los planes

- Resolución de incidentes y bugs reportados sobre el sistema en producción.
- Monitoreo básico de salud del sistema y revisión de errores reportados por la plataforma.
- Actualizaciones de dependencias y parches de seguridad.
- Pequeños ajustes de UX, textos, formularios, reportes, filtros.
- Acompañamiento operativo: dudas del equipo del estudio por canal asíncrono (WhatsApp/email).
- Reunión mensual de seguimiento (30-45 min por videoconferencia) para priorizar las horas del mes siguiente.
- Reporte mensual con horas consumidas, trabajos realizados y backlog pendiente.

### 13.3 Qué agregan los planes Evolutivos (Estándar y Plus)

- Desarrollo de nuevas funcionalidades acordadas en la reunión mensual.
- Avance incremental sobre temas de Etapa 2 (por ejemplo: reportes avanzados, importación de carteras desde Excel, integraciones livianas, mejoras en la bandeja diaria).
- Mejoras de performance y refactorizaciones orientadas a sostener el crecimiento del sistema.
- Priorización conjunta del backlog de mejoras.

### 13.4 Reglas de uso de horas

- Las horas **no consumidas** en un mes se acumulan hasta **un (1) mes adicional** (por ejemplo: un mes con 20 h sin usar se traslada al siguiente, pero no se acumula indefinidamente).
- Las horas **excedidas** se facturan al valor hora del plan contratado, previo aviso al estudio cuando se detecta el excedente.
- No se incluyen desarrollos mayores que superen las **40 h** estimadas: estos se cotizan como proyecto aparte.
- El plan **Plus** mantiene el valor hora del proyecto inicial (USD 20/h) como beneficio del compromiso mensual más alto.

### 13.5 Compromiso mínimo y facturación

- Compromiso mínimo: **3 meses** desde el inicio del plan contratado.
- Facturación: por mes adelantado, en USD con conversión a ARS al dólar MEP del día de emisión de cada factura.
- Modificación de plan: posible una vez cumplido el compromiso mínimo, con 30 días de aviso.
- Pausa o cancelación: con 30 días de aviso después del compromiso mínimo. Los trabajos en curso se completan antes de la pausa.

### 13.6 Fuera del alcance de los planes mensuales

- Nuevas integraciones de terceros que requieran análisis previo (ej. WhatsApp Business API, pasarelas de pago, bancos): se cotizan como proyecto independiente.
- Rediseño integral de módulos existentes.
- Migraciones de datos complejas (ej. carga histórica masiva).
- Soporte on-call 24/7 o SLAs específicos: se definen por separado si el estudio lo requiere.

### 13.7 Cómo contratar

El estudio puede decidir contratar un plan en cualquier momento durante los últimos 30 días del período de garantía, o posteriormente. La contratación se formaliza con la selección del plan y el pago del primer mes. **No es obligatorio decidir ahora**: el estudio puede evaluar su necesidad real una vez el sistema esté en producción.
