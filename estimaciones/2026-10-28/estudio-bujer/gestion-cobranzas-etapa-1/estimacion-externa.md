# Estimacion — estudio-bujer

**Fecha:** 2026-10-28

## Resumen

Desarrollo greenfield de sistema de gestion de cobranzas para Estudio Bujer (Argentina), Etapa 1, con stack moderno Supabase (PostgreSQL + Auth + Storage + Edge Functions) y frontend Next.js en Vercel. Alcance: 6 modulos funcionales (bandeja diaria, clientes/carteras, deudores/expedientes, planes/cuotas, pagos/comprobantes, administracion/roles) mas plataforma base, QA, PM y handover. Cuentas de infraestructura y codigo quedan a nombre del estudio al cierre. Proyecto privado sin pliego formal.

## Compromiso de esfuerzo por modulo



| Modulo | Horas | Perfiles asignados |
|--------|-------|--------------------|
| Setup y plataforma base | 172 | fullstack-sr, backend-sr, devops, frontend-ssr |
| Inicio y bandeja diaria | 108 | backend-sr, frontend-sr, fullstack-ssr |
| Clientes acreedores y carteras | 98 | backend-ssr, frontend-ssr |
| Deudores y expedientes | 198 | backend-sr, backend-ssr, frontend-sr, fullstack-ssr |
| Planes de pago y cuotas | 146 | backend-sr, frontend-ssr |
| Pagos y comprobantes | 154 | backend-sr, frontend-ssr, backend-ssr |
| Accesos y administracion del sistema | 114 | backend-sr, frontend-ssr |
| QA | 156 | qa |
| PM, documentacion y handover | 278 | pm, fullstack-sr, fullstack-ssr, devops |
| **Total** | **1424** | |

## Alcance por modulo


### Setup y plataforma base

- Setup inicial repos, Next.js, Vercel, Supabase, convenciones
- Modelo de datos PostgreSQL (tablas, FKs, RLS, indices) e iteracion
- Auth con Supabase Auth, sesiones y guards en frontend
- CI/CD GitHub Actions, ambientes dev/staging/prod en Vercel
- Design system minimo (tokens, componentes base, layout, navegacion)


### Inicio y bandeja diaria

- Queries agregadas (tareas, pagos por validar, cuotas vencidas, casos sin seguimiento, indicadores)
- UI bandeja/dashboard con widgets, filtros y accesos directos a expediente
- Reglas de 'caso sin seguimiento' y configuracion de umbrales con el estudio


### Clientes acreedores y carteras

- CRUD clientes acreedores (persona/empresa) con contactos institucionales
- Modelo y gestion de carteras + vinculacion con expedientes
- UI listado + ficha cliente + ficha cartera + navegacion a expedientes


### Deudores y expedientes

- Modelo deudor + ficha unificada + contactos (vinculacion N-N con expedientes de distintos acreedores)
- Busqueda por DNI, nombre e identificador externo con indices y UX
- Expediente: estructura, saldos calculados, importes/pagos/saldo, estados
- UI ficha deudor + ficha expediente (tabs, saldo, planes, pagos, notas)
- Notas y gestiones con historial y proxima accion


### Planes de pago y cuotas

- Modelo plan + cuotas, estados (propuesta/acordado) y cronograma automatico
- Workflow propuesta preparada -> plan acordado con autorizaciones
- Modificacion de planes con registro de cambios (quien, cuando, que)
- UI planes: listado, detalle, cronograma, edicion con historial


### Pagos y comprobantes

- Carga manual de pago (importe, fecha, referencia, expediente) + adjunto a Supabase Storage
- Workflow de validacion de pagos por usuario autorizado
- Aplicacion de pago validado a deuda/cuota + recalculo de saldos y estados
- UI pagos: carga, listado, cola de validacion, aplicacion y visor de comprobante
- Registro de eventos de carga/validacion/correccion (bitacora especifica)


### Accesos y administracion del sistema

- RBAC: roles, permisos granulares (consultar/cargar/validar/modificar) y asignacion a usuarios
- UI administracion de usuarios, roles y matriz de permisos
- Bitacora de eventos sensibles (validacion de pagos, modificacion de planes, cambios de permisos)
- Visor/consulta de bitacora con filtros


### QA

- Tests unitarios de reglas de negocio (saldos, cronogramas, aplicacion de pagos)
- Tests de integracion sobre endpoints principales
- E2E flujos criticos (crear expediente -> plan -> pago -> validacion -> saldo)
- QA manual con el estudio (cartera piloto y ejemplos reales)


### PM, documentacion y handover

- PM, coordinacion con el estudio, refinamientos, demos
- Analisis funcional / relevamiento de reglas y matriz de permisos con el estudio
- Documentacion tecnica (arquitectura, API, modelo de datos, operacion) ampliada por transferencia de codigo
- Capacitacion de usuarios del estudio (sesiones + material)
- Handover formal: transferencia de cuentas, codigo, accesos, documentacion al estudio
- Puesta en produccion y estabilizacion inicial



## Supuestos

- Stack acordado: Next.js en Vercel, PostgreSQL + Auth + Storage + Edge Functions en Supabase, CI/CD en GitHub Actions.
- Las cuentas de infraestructura (Vercel, Supabase, Render, dominio) se crean a nombre del estudio con su correo y medio de pago; Pragma recibe accesos de colaboracion durante el desarrollo.
- Al finalizar la etapa se entrega codigo fuente, documentacion y accesos administrativos para que el estudio pueda operar o continuar con otro equipo.
- Capa gratuita de proveedores suficiente para la etapa inicial; cualquier plan pago requiere aprobacion previa del estudio.
- La carga inicial de datos es manual; importacion masiva de Excel queda fuera del alcance.
- La matriz definitiva de roles y permisos se define en la fase de relevamiento con el estudio.
- La verificacion del ingreso real del dinero se realiza por fuera del sistema (no hay integracion bancaria en esta etapa).
- Capacitacion incluida es orientativa sobre el uso de los modulos entregados (no reemplaza manuales productivos extendidos).
- Fuera de alcance Etapa 1: WhatsApp, Siro, Anura, liquidaciones a acreedores, facturacion electronica ARCA, importacion masiva de carteras, indicadores gerenciales avanzados, reconstruccion de historicos, integracion bancaria.


## Riesgos

- Reglas de aplicacion de pagos y recalculo de saldos son sensibles: errores en logica financiera impactan directo en rendicion al acreedor. Requiere QA con ejemplos reales del estudio.
- La vinculacion N-N deudor/expedientes de distintos acreedores obliga a aislar saldos por acreedor; mal diseno genera errores administrativos.
- La matriz de permisos y las reglas de 'caso sin seguimiento' no estan definidas; cambios tardios en estos criterios pueden impactar bandeja y RBAC.
- Dependencia de limites de capa gratuita de Vercel/Supabase/Render; si el volumen crece durante el desarrollo puede requerir migrar a plan pago antes de lo previsto.
