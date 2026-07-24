# Estimacion interna KLG — slep-chiloe

**Fecha:** 2026-07-24
**Modelo comercial detectado:** proyecto
**Moneda original de la licitacion:** CLP
**Tipo de cambio usado:** 2026-07-24

> ⚠ **SANITY CHECK PRESUPUESTO FALLADO**
>
> Precio del pliego insuficiente: en el peor caso KLG solo consume 94851097.60 CLP, dejando -46851097.60 CLP negativos para el partner. Ni siquiera cubre KLG a rate acordado.

## Resumen ejecutivo

El SLEP Chiloé licita el desarrollo integrado de 4 sistemas (Cargas Horarias, Control de Dotación, Módulo PIE/Asistentes, Control de Gestión SCG/UPCG) como extensión de su plataforma institucional 'Minga Educativa', con integraciones obligatorias a SIGE, FUDEI (vía RPA), Clave Única, FirmaGob, Microsoft 365, SharePoint y Power BI. El plazo es de 10 meses con garantía de 12 meses y exige transferencia de código fuente y propiedad intelectual al término del contrato. El presupuesto de CLP 60.000.000 IVA incluido resulta muy ajustado frente al alcance funcional y de integración descrito, especialmente considerando el equipo mínimo fijo exigido (1 PM + 2 desarrolladores + 1 QA) durante todo el proyecto.

## Totales estimados por KLG

| Concepto | Bajo | Alto | Compromiso al partner |
|---|---|---|---|
| Horas hombre | 3340 | 5012 | 3340 |
| Horas con IA | 2615 | 3919 | — |
| USD KLG al partner | $66800.00 | $100240.00 | — |
| Costo interno estimado | $43420.00 | $65156.00 | — |
| Monto en CLP (a TC oficial 946) | 63208832.00 | 94851097.60 | — |



## Vigencia

- Meses de desarrollo: **10**
- Meses de garantia tecnica: **12**


## Ahorro por IA (tareas agilizables)

- **Plataforma base y seguridad (SSO, RBAC, auditoría, integraciones transversales) / Documento de arquitectura técnica y diagrama general (E1)**: 20.0% agilizable — Boilerplate de documentación con apoyo IA; decisiones de integración con Minga requieren validación humana.
- **Plataforma base y seguridad (SSO, RBAC, auditoría, integraciones transversales) / Modelo de datos y catálogos comunes (RBD, comunas, cargos, calidades jurídicas)**: 30.0% agilizable — Diseño de esquema con generación asistida de migraciones y seeds.
- **Plataforma base y seguridad (SSO, RBAC, auditoría, integraciones transversales) / RBAC, carteras y subrogancias temporales con revocación automática**: 20.0% agilizable — Lógica de permisos y vigencias requiere validación de reglas de negocio específicas.
- **Plataforma base y seguridad (SSO, RBAC, auditoría, integraciones transversales) / Auditoría inmutable transversal (log de solo lectura de toda escritura)**: 25.0% agilizable — Patrón de audit trail reutilizable, boilerplate agilizable.
- **Plataforma base y seguridad (SSO, RBAC, auditoría, integraciones transversales) / Integración Clave Única (OIDC/OAuth2, mapeo RUN a perfil)**: 20.0% agilizable — Integración con API documentada del Estado, pero mapeo de perfiles es custom.
- **Plataforma base y seguridad (SSO, RBAC, auditoría, integraciones transversales) / Integración FirmaGob (firma avanzada atendida/desatendida)**: 15.0% agilizable — API de terceros con documentación limitada; validación de firma requiere pruebas manuales.
- **Plataforma base y seguridad (SSO, RBAC, auditoría, integraciones transversales) / SSO Microsoft 365 / Azure AD para perfiles institucionales**: 30.0% agilizable — Patrón estándar OAuth2 con librerías conocidas.
- **Plataforma base y seguridad (SSO, RBAC, auditoría, integraciones transversales) / Cifrado en tránsito/reposo y hardening OWASP Top 10**: 20.0% agilizable — Checklist conocido pero validación de vulnerabilidades requiere revisión manual.
- **Plataforma base y seguridad (SSO, RBAC, auditoría, integraciones transversales) / Ambientes dev/qa/prod y CI/CD sobre AWS**: 35.0% agilizable — Terraform/pipelines con patrones reutilizables agilizables con IA.
- **Plataforma base y seguridad (SSO, RBAC, auditoría, integraciones transversales) / Plan de contingencia ante indisponibilidad de servicios externos (Clave Única, FirmaGob, SIGE, FUDEI, M365)**: 20.0% agilizable — Diseño de fallback y modo degradado requiere análisis caso a caso.
- **Sistema de Administración de Cargas Horarias / Registro base por establecimiento (RBD, matrícula, prioritarios, NEET/NEEP, programas)**: 40.0% agilizable — CRUD estándar con validaciones.
- **Sistema de Administración de Cargas Horarias / Motor de reglas de proporcionalidad 65/35, 60/40 y JECD-NT Parvularia**: 10.0% agilizable — Lógica normativa compleja, alto riesgo de error, requiere validación experta.
- **Sistema de Administración de Cargas Horarias / Carga por asignatura y conversión automática HA→HC parametrizable**: 15.0% agilizable — Reglas de conversión MINEDUC parametrizables, lógica de negocio no trivial.
- **Sistema de Administración de Cargas Horarias / Gestión de planes de estudio MINEDUC/propios, talleres JEC y validación de horas**: 25.0% agilizable — CRUD con validaciones de negocio moderadas.
- **Sistema de Administración de Cargas Horarias / Vista de horarios con detección de choques e itinerantes**: 20.0% agilizable — UI compleja con lógica de detección de conflictos.
- **Sistema de Administración de Cargas Horarias / Flujo de trabajo de 11 etapas con estados y validaciones (informativas/advertencias/bloqueantes)**: 15.0% agilizable — Máquina de estados custom, lógica de validación extensa.
- **Sistema de Administración de Cargas Horarias / Control de tope de 44h consolidando itinerantes y flujo de excepción**: 15.0% agilizable — Regla de negocio crítica con excepciones auditables.
- **Sistema de Administración de Cargas Horarias / Frontend módulo Director/a de Establecimiento (elaboración y envío)**: 25.0% agilizable — UI extensa pero con patrones de formularios reutilizables.
- **Sistema de Administración de Cargas Horarias / Frontend módulo Nivel Central (revisión, validación técnica, aprobación)**: 25.0% agilizable — UI de revisión con componentes reutilizables del módulo Director.
- **Sistema de Administración de Cargas Horarias / Reportería consolidada exportable Excel/PDF**: 40.0% agilizable — Exports estándar con librerías conocidas.
- **Sistema de Administración de Cargas Horarias / Firma de actas de aprobación y oficios (reuso de integración FirmaGob)**: 30.0% agilizable — Reuso de integración ya construida en plataforma base.
- **Sistema de Control de Dotación / Ficha única de funcionario con semáforo de estado**: 25.0% agilizable — CRUD complejo con estados derivados.
- **Sistema de Control de Dotación / Identificación automática de itinerantes y validación de 44h**: 20.0% agilizable — Lógica de consolidación cross-establecimiento.
- **Sistema de Control de Dotación / Flujo de discrepancias (tickets foliados, escalamiento SUATP, oficio PDF)**: 15.0% agilizable — Flujo con SLA y escalamiento custom.
- **Sistema de Control de Dotación / Modificaciones retroactivas con doble fecha y cierre mensual congelado**: 15.0% agilizable — Versionamiento temporal complejo, riesgo de inconsistencia.
- **Sistema de Control de Dotación / Validación cruzada semanal con reporte de discrepancias por sistema**: 30.0% agilizable — Comparación de datasets con reglas conocidas.
- **Sistema de Control de Dotación / Generación de contratos/resoluciones desde plantillas + firma**: 30.0% agilizable — Generación de documentos desde template, agilizable.
- **Sistema de Control de Dotación / Idoneidad psicológica con alerta bloqueante**: 30.0% agilizable — Regla simple de alerta bloqueante.
- **Sistema de Control de Dotación / Registro de acuerdos sindicales de reducción horaria**: 30.0% agilizable — CRUD con impacto en cálculo de tope.
- **Sistema de Control de Dotación / Portal de autoservicio del funcionario (Clave Única)**: 25.0% agilizable — Portal con reuso de auth de plataforma base.
- **Sistema de Control de Dotación / Alertas automáticas (indefinido, bienios, vencimientos, horas extra)**: 35.0% agilizable — Motor de alertas parametrizable con patrones reutilizables.
- **Sistema de Control de Dotación / Frontend administrativo GDP/SUATP**: 25.0% agilizable — UI extensa con componentes reutilizables de plataforma.
- **Módulo PIE y Asistentes de la Educación / Nómina NEE (6 bloques de evaluación, catálogo Decreto 170/2009)**: 20.0% agilizable — Formularios estructurados con catálogo cerrado, parcialmente agilizable.
- **Módulo PIE y Asistentes de la Educación / Formulario 8162 con cálculo automático de horas (tabla de proporcionalidad)**: 15.0% agilizable — Cálculo normativo complejo de alto riesgo.
- **Módulo PIE y Asistentes de la Educación / Gestión de vigencias, alertas y PAEC obligatorio para diagnóstico TEA**: 30.0% agilizable — Reglas de alerta y validación condicional.
- **Módulo PIE y Asistentes de la Educación / Módulo de Asistentes de la Educación (cargo/función, topes, bienios)**: 30.0% agilizable — CRUD con reglas de topes reutilizables del módulo de Dotación.
- **Módulo PIE y Asistentes de la Educación / Carga documental con trazabilidad completa (usuario, fecha, hora)**: 35.0% agilizable — Upload y auditoría con patrones conocidos.
- **Módulo PIE y Asistentes de la Educación / Frontend Coordinación PIE / Director / Equipo de Inclusión**: 25.0% agilizable — UI extensa, formularios complejos con validaciones NEE.
- **Módulo PIE y Asistentes de la Educación / Exportación del Formulario 8162 en Excel para envío a MINEDUC**: 40.0% agilizable — Export estándar.
- **Sistema de Control de Gestión (SCG / UPCG) / M1 Definiciones estratégicas (mapa BSC)**: 30.0% agilizable — CRUD de definiciones estratégicas.
- **Sistema de Control de Gestión (SCG / UPCG) / M2 Catálogo de instrumentos de gestión y fichas de indicadores**: 25.0% agilizable — Modelo de datos flexible para 8 instrumentos distintos (CGE, PMG, CDC, PEL, etc).
- **Sistema de Control de Gestión (SCG / UPCG) / M3 Roles, permisos y subrogancias específicas del módulo**: 35.0% agilizable — Reuso de RBAC de plataforma base.
- **Sistema de Control de Gestión (SCG / UPCG) / M4 Calendario y alertas configurables (recordatorios, notificaciones)**: 35.0% agilizable — Motor de alertas parametrizable reutilizable.
- **Sistema de Control de Gestión (SCG / UPCG) / M5 Gestión de Medios de Verificación (flujo carga-revisión-subsanación-aprobación)**: 15.0% agilizable — Flujo de negocio con SLA de 2/3 días hábiles y checklist obligatorio.
- **Sistema de Control de Gestión (SCG / UPCG) / M6 Avance y semáforo operativo (reportado vs efectivo, ponderado)**: 20.0% agilizable — Cálculo de avance ponderado y semáforo con reglas específicas.
- **Sistema de Control de Gestión (SCG / UPCG) / M7 Planes, acciones e hitos**: 30.0% agilizable — CRUD con dependencias entre entidades.
- **Sistema de Control de Gestión (SCG / UPCG) / M8 Gestión de riesgos (mitigación obligatoria, notificaciones trimestrales)**: 30.0% agilizable — CRUD con reglas de activación automática.
- **Sistema de Control de Gestión (SCG / UPCG) / M9 Generación de informes DOCX y cierre oficial con FirmaGob**: 20.0% agilizable — Generación de documentos desde plantilla oficial con URLs SharePoint, parcialmente agilizable.
- **Sistema de Control de Gestión (SCG / UPCG) / M10 Auditoría y metacontrol (log de solo lectura, métricas SLA)**: 30.0% agilizable — Reuso parcial de auditoría de plataforma base, con métricas SLA propias.
- **Sistema de Control de Gestión (SCG / UPCG) / M11 Expedientes SharePoint (integración documental)**: 25.0% agilizable — Integración con Microsoft Graph API, patrones conocidos.
- **Sistema de Control de Gestión (SCG / UPCG) / M12 Modelo de datos para Power BI**: 30.0% agilizable — Diseño de modelo de datos consumible sin transformaciones adicionales.
- **Sistema de Control de Gestión (SCG / UPCG) / M13 Configuración y administración del módulo**: 35.0% agilizable — Pantallas de configuración estándar.
- **Sistema de Control de Gestión (SCG / UPCG) / Frontend dashboards, fichas y semáforos (parte 1)**: 25.0% agilizable — UI extensa con 400+ indicadores, componentes de visualización reutilizables.
- **Sistema de Control de Gestión (SCG / UPCG) / Frontend flujos de MV, riesgos e informes (parte 2)**: 25.0% agilizable — UI de flujos de aprobación, reutiliza componentes de parte 1.
- **Automatización RPA (Robot SIGE + Robot FUDEI unificado) / Orquestador unificado (cola de ejecución, credenciales centralizadas, periodicidad configurable)**: 15.0% agilizable — Diseño de orquestación custom, riesgo alto de cambios en interfaces ministeriales.
- **Automatización RPA (Robot SIGE + Robot FUDEI unificado) / Robot SIGE: extracción y comparación de dotación vs SIGE con historial 24 meses**: 10.0% agilizable — RPA contra sitio sin API oficial, alto riesgo de rotura por cambios de interfaz.
- **Automatización RPA (Robot SIGE + Robot FUDEI unificado) / Robot FUDEI: descarga de formularios FU vía RPA con claves SIGE**: 10.0% agilizable — RPA de terceros sin API, manejo de captcha y errores custom.
- **Automatización RPA (Robot SIGE + Robot FUDEI unificado) / Bóveda de credenciales cifrada, rotación de claves y registro de acceso**: 30.0% agilizable — Uso de secrets manager estándar (AWS Secrets Manager).
- **Automatización RPA (Robot SIGE + Robot FUDEI unificado) / Motor de conciliación con severidad, asignación automática y flujo de subsanación**: 20.0% agilizable — Lógica de conciliación custom compleja.
- **Automatización RPA (Robot SIGE + Robot FUDEI unificado) / Tablero de monitoreo de ejecución RPA (estado, tasa de éxito, errores)**: 35.0% agilizable — Dashboard con componentes reutilizables.
- **Automatización RPA (Robot SIGE + Robot FUDEI unificado) / Notificaciones configurables (correo institucional, canal interno)**: 35.0% agilizable — Integración con servicio de notificaciones estándar.
- **Integraciones transversales (Minga, SharePoint, Power BI, M365) / Integración con plataforma institucional Minga Educativa (SSO, modelo de datos, identidad visual)**: 15.0% agilizable — Integración con plataforma legacy (PHP/MySQL) sin documentación técnica provista en el TDR.
- **Integraciones transversales (Minga, SharePoint, Power BI, M365) / SharePoint como repositorio documental oficial (API, expedientes)**: 25.0% agilizable — Integración con Microsoft Graph API, patrones conocidos.
- **Integraciones transversales (Minga, SharePoint, Power BI, M365) / Power BI: modelo de datos normalizado y exportable**: 30.0% agilizable — Diseño de modelo de datos consumible, parcialmente agilizable.
- **Integraciones transversales (Minga, SharePoint, Power BI, M365) / Notificaciones M365/Teams**: 35.0% agilizable — Integración estándar con Graph API.
- **Migración de datos históricos / Migración histórica SCG (2025 completo, 2024 solo PMG)**: 25.0% agilizable — Scripts de migración con transformación de datos, parcialmente agilizable.
- **Migración de datos históricos / Migración e importación masiva desde Excel actuales (dotación, cargas horarias, PIE)**: 30.0% agilizable — Parsers de Excel con validación, patrón reutilizable.
- **Migración de datos históricos / Validación, limpieza y conciliación de datos migrados**: 10.0% agilizable — Validación manual de calidad de datos críticos de funcionarios y estudiantes NEE.
- **Documentación, capacitación y transferencia tecnológica / Manuales de usuario y administrador por componente y perfil (E4)**: 45.0% agilizable — Documentación estructurada altamente agilizable con IA; horas incrementadas por exigencia de transferencia de código fuente al SLEP.
- **Documentación, capacitación y transferencia tecnológica / Plan de capacitación y material de apoyo (E7)**: 40.0% agilizable — Material didáctico agilizable con IA.
- **Documentación, capacitación y transferencia tecnológica / Sesiones de capacitación a equipo administrador y usuarios clave de los 4 componentes**: 10.0% agilizable — Dictado de capacitación requiere presencia humana.
- **Documentación, capacitación y transferencia tecnológica / Documentación técnica final para transferencia (arquitectura, modelo de datos, diccionario de datos - E5/E6)**: 40.0% agilizable — Documentación técnica generable con IA a partir del código; horas incrementadas ~15% por exigencia de transferencia de código fuente e IP.
- **Documentación, capacitación y transferencia tecnológica / Handover formal: transferencia de repositorios, credenciales, código fuente y capacitación técnica al equipo SLEP**: 15.0% agilizable — Sesiones de traspaso formal requieren coordinación humana; horas incrementadas ~15% por transferencia de código fuente exigida en bases.
- **Documentación, capacitación y transferencia tecnológica / Informe de pruebas y certificación (E8)**: 30.0% agilizable — Consolidación de resultados de pruebas, parcialmente agilizable.
- **Documentación, capacitación y transferencia tecnológica / Acta de puesta en producción (E9)**: 30.0% agilizable — Documento administrativo breve.
- **Gestión de proyecto y aseguramiento de calidad transversal / Plan de proyecto detallado, carta Gantt y criterios de aceptación por módulo (E3)**: 35.0% agilizable — Planificación con apoyo de IA para estructuración documental.
- **Gestión de proyecto y aseguramiento de calidad transversal / Coordinación y seguimiento del proyecto durante los 10 meses de ejecución**: 5.0% agilizable — Gestión y coordinación humana continua, no agilizable.
- **Gestión de proyecto y aseguramiento de calidad transversal / Prototipo navegable de módulos críticos (E2)**: 30.0% agilizable — Prototipado con herramientas de diseño asistido por IA.
- **Gestión de proyecto y aseguramiento de calidad transversal / QA de integración cross-módulos (los 4 sistemas comparten auth, datos y auditoría)**: 10.0% agilizable — Pruebas de integración entre 4 sistemas interoperables, alto riesgo de regresión.
- **Gestión de proyecto y aseguramiento de calidad transversal / Pruebas de seguridad (OWASP Top 10, pentesting básico)**: 15.0% agilizable — Escaneo automatizado parcialmente agilizable, análisis manual de hallazgos.


Reduccion total estimada: **725h** (bajo) / **1093h** (alto).

## Sugerencias de precio al partner

Rangos en USD sobre el precio base KLG:

| Margen | USD bajo | USD alto |
|---|---|---|
| +15% | $76820.00 | $115276.00 |
| +20% | $80160.00 | $120288.00 |
| +25% | $83500.00 | $125300.00 |


## Descomposicion residual del precio del pliego

Modelo: el partner NO reserva un % fijo. Su margen es residual = precio del pliego − impuestos − costo de KLG al rate acordado. Si el residual queda muy alto, la competencia probablemente baje el precio y KLG pierde la licitacion. Si queda muy bajo, el partner no acepta.

**Estimacion de desarrollo KLG:** 3340 h – 5012 h equivalente a **63208832.00 – 94851097.60 CLP** al rate KLG × TC vigente. Compromiso propuesto: **3340 h ≡ 63208832.00 CLP**.

| Concepto | Valor (CLP) | % del total |
|---|---:|---:|
| Precio total del pliego | 60000000.00 | 100% |
| — Impuestos estimados (20%) | 12000000.00 | 20% |
| = Neto disponible (KLG + partner) | 48000000.00 | 80% |
| — KLG (rango horas × rate) | 63208832.00 – 94851097.60 | 105.3% – 158.1% |
| = **Partner residual** | **-46851097.60 – -15208832.00** | **-78.1% – -25.3%** |

**Semaforo del partner residual:** `ROJO_BAJO`

Partner residual negativo (peor caso -78.1%, mejor caso -25.3%). El precio del pliego no alcanza para pagar KLG al rate acordado — no viable.

_TC USD → CLP: 946.2400._



## Viabilidad

- **Numerica (rate vs costo):** viable
- **Cualitativa (subagent):** no-viable
  - Razones: El presupuesto de CLP 60.000.000 IVA incluido (≈USD 63.400 brutos, ≈USD 53.300 netos de IVA) para 4 sistemas de gestión educativa complejos con reglas normativas exhaustivas, 2 robots RPA contra plataformas ministeriales sin API oficial, integraciones con Clave Única, FirmaGob, M365/SharePoint/Power BI, migración histórica y transferencia de código fuente + IP en 10 meses, resulta muy por debajo del esfuerzo real estimado. La suma de horas_bajo por módulo (~3.300h) ya consume prácticamente todo el presupuesto al rate KLG, y el escenario alto (~4.700-5.000h) supera ampliamente el costo interno, generando margen negativo. El equipo mínimo fijo (1 PM + 2 dev + 1 QA) exigido por 10 meses es además una restricción estructural que no permite escalar el equipo si el esfuerzo real resulta mayor.
  - Sugerencias: Negociar con el SLEP una ampliación de presupuesto o una reducción de alcance por fases (priorizar Cargas Horarias y Dotación en una primera etapa, PIE y SCG en una segunda), o evaluar participación como subcontratista técnico de un oferente que absorba el riesgo comercial. Alternativamente, replantear el modelo como staff-augmentation con bolsa de horas ampliada si el SLEP flexibiliza el mecanismo de contratación.
  

## Supuestos (visibles al partner)

- El equipo mínimo obligatorio (1 Jefe de Proyecto, 2 Desarrolladores, 1 Profesional QA) debe participar efectivamente durante toda la ejecución, sin subcontratación del desarrollo principal.
- Se asume desarrollo remoto con reuniones periódicas con las unidades técnicas del SLEP Chiloé distribuidas en 10 comunas insulares.
- El TDR exige transferencia de código fuente y propiedad intelectual completa al SLEP Chiloé al finalizar el contrato, incluyendo documentación técnica, scripts de BD, repositorio Git y handover formal — esto incrementa las horas de documentación y capacitación respecto de un proyecto sin esta exigencia.
- Se asume acceso oportuno por parte del SLEP y MINEDUC a documentación de integración de SIGE, FUDEI, Clave Única y FirmaGob.
- El detalle exhaustivo de reglas de negocio, validaciones, pantallas y catálogos está en los Anexos 1-4 (levantamientos funcionales), no incluidos en el TDR provisto; el alcance real podría variar respecto de esta estimación una vez revisados.
- Garantía post-producción de 12 meses con corrección de errores y vulnerabilidades sin costo adicional, y SLA de primera respuesta de 4 horas hábiles, ya contempladas dentro del precio ofertado.


## Supuestos internos KLG (no compartidos)

- El presupuesto de CLP 60.000.000 IVA incluido (≈USD 63.400 al TC de referencia) implica un rate efectivo total cercano o inferior al costo interno de KLG (USD 13/h) al considerar el escenario alto de horas estimadas; el margen es positivo solo en el escenario bajo y aun así por debajo del mínimo de 25%.
- Se evalúa participación de KLG como partner/subcontratista técnico de un oferente que presente la propuesta formal, dado que el equipo mínimo exigido debe declararse nominalmente (con CV y experiencia acreditada) en la oferta ante Chilecompra.
- Riesgo cambiario: presupuesto fijado en CLP con IVA incluido; TC de referencia USD/CLP 946.24 sujeto a variación durante los 10 meses de ejecución más 12 de garantía.
- La distribución de esfuerzo tiene fuerte peso en tareas backend-sr de lógica normativa compleja y RPA (ai_agilizable_pct bajo, 10-20%), lo que limita el ahorro esperado por uso de herramientas de IA generativa frente a proyectos CRUD estándar.
- El equipo mínimo fijo (4 personas) durante 10 meses representa un costo de oportunidad relevante para KLG, reduciendo la flexibilidad de asignar esos recursos a otros proyectos en paralelo.


## Riesgos (visibles al partner)

- Los Robots RPA (SIGE y FUDEI) dependen de plataformas ministeriales sin API oficial documentada; cambios de interfaz, captcha o credenciales pueden afectar el cronograma de forma impredecible.
- La integración con la plataforma legacy institucional 'Minga Educativa' (PHP/MySQL) sin documentación técnica provista puede generar retrabajo de arquitectura.
- El plazo fijo de 10 meses para 4 sistemas interoperables + 2 integraciones RPA + migración histórica + transferencia de código fuente es un cronograma muy ajustado dado el alcance.
- La conectividad limitada del territorio insular de Chiloé puede complicar las pruebas de disponibilidad y el cumplimiento del SLA de 4 horas hábiles durante la garantía.


## Riesgos internos KLG (no compartidos)

- Alta probabilidad de que la suma de horas reales exceda el rango alto estimado dada la naturaleza de organismo público con 4 sistemas normativamente complejos, RPA contra plataformas ministeriales y migración histórica — esto erosionaría aún más el margen ya ajustado.
- La cláusula de ejecución directa sin subcontratación (salvo autorización expresa) limita la posibilidad de tercerizar componentes especializados (RPA, integración FirmaGob) a proveedores más eficientes en costo.
- La garantía de 12 meses con SLA de 4 horas hábiles post-producción no tiene presupuesto explícito adicional en el pliego más allá del monto total ofertado, generando exposición de soporte prolongado sin ingreso incremental.


## Transferencia de codigo fuente / IP

> El contrato exige transferencia de código fuente y propiedad intelectual al cliente al finalizar.
>
> **Impacto en estimacion:** mayor esfuerzo de documentacion tecnica, handover formal y capacitacion (~+10-15% en modulos de documentacion y capacitacion).
