# Estimacion — olacefs-cgid

**Fecha:** 2026-10-29

## Resumen

Sistema web Gener.A para OLACEFS/CGID: motor de calculo de los indices IMPGAI (AR + Regional) e IMPGPP con versionado metodologico, gestion de usuarios con autorregistro aprobado por mail institucional, reportes PDF/Excel con bitacora exportable, repositorio de guias y panel publico de resultados, prueba piloto como producto formal con pruebas de seguridad/accesibilidad/carga/respaldo. Scope ajustado respecto de propuesta KLG V1 abril 2025 (se eliminan demo, landing personalizada, flujo con emails y graficos avanzados; se suman versionado metodologico, bitacora Excel y piloto formal). Techo duro USD 12.000 bajo modelo pipeline-partner (CUNIX): entra ajustado solo con palanca SDD.

## Compromiso de esfuerzo por modulo



| Modulo | Horas | Perfiles asignados |
|--------|-------|--------------------|
| M0 - Discovery, arquitectura y setup de ambientes | 44 | pm, fullstack-sr, devops |
| M1 - Gestion de usuarios, perfiles y autorregistro | 63 | backend-sr, fullstack-ssr |
| M2 - Motor de calculo IMPGAI AR / Regional / IMPGPP | 137 | backend-sr, fullstack-sr, fullstack-ssr, qa |
| M3 - Reportes PDF/Excel y bitacora de actividad | 65 | fullstack-ssr, backend-sr |
| M4 - Guias, contenidos institucionales y panel publico de resultados | 50 | fullstack-ssr, backend-ssr |
| M5 - Prueba piloto formal (producto 5) | 62 | qa, devops, fullstack-sr |
| M6 - Documentacion, transferencia de codigo y handover | 35 | fullstack-sr, ux, pm |
| **Total** | **456** | |

## Alcance por modulo


### M0 - Discovery, arquitectura y setup de ambientes

- Kickoff, revision metodologica IMPGAI/IMPGPP con contraparte tecnica y plan de trabajo
- Diseno de arquitectura (Next.js + Node/Nest + PostgreSQL), modelo de datos y matriz de permisos
- Setup de repos, CI/CD, ambientes preprod y prod separados


### M1 - Gestion de usuarios, perfiles y autorregistro

- Modelo de datos de usuarios, roles y matriz de permisos (CGID / Responsable EFS / Auditor EF)
- Login mail+pass, recuperacion de contrasena, hardening (hashing, rate limit, sesion)
- Autorregistro de agentes EF con mail institucional + flujo de aprobacion/rechazo por admin CGID
- ABM de cuentas, activar/desactivar, maximo 2 usuarios por proyecto
- Historial de cambios y segregacion estricta de datos por EF (row-level)


### M2 - Motor de calculo IMPGAI AR / Regional / IMPGPP

- Modelo parametrico de versiones metodologicas (codigo, denominacion, vigencia, estado, fecha)
- Formulario dinamico Dimension / Subdimension / Indicador con observaciones (150 chars) y justificacion
- Motor de calculo: formulas, ponderaciones, reglas de aplicabilidad, categorias, parciales y totales
- Versionado metodologico: congelar resultados historicos inalterables por version con la que se calculo
- Simulacion / vista preliminar diferenciada del reporte final aprobado
- Carga de informe PDF aprobado por EF -> estado final e inmutable del proyecto
- Casos de prueba y resultados de referencia aprobados por contraparte tecnica


### M3 - Reportes PDF/Excel y bitacora de actividad

- Templates PDF (identidad Gener.A) con metadata obligatoria (fecha, usuario, ID auditoria, versiones)
- Export Excel con desglose por eje/nivel/dimension/subdimension/indicador y observaciones
- Registro de actividad: log por usuario/fecha/objeto/accion con filtros + export Excel
- Comparacion de reportes entre EF, periodos, politicas y organismos (post-validacion)


### M4 - Guias, contenidos institucionales y panel publico de resultados

- CMS para guias metodologicas (titulo, descripcion, version, fecha, archivo)
- Acerca de Gener.A, FAQ y Novedades administrables
- Panel publico de resultados: estadisticas agregadas, filtros y descarga de reportes validados
- Circuito de validacion para exclusion de borradores/observaciones internas en publicacion


### M5 - Prueba piloto formal (producto 5)

- Preparacion de piloto en preprod con datos de prueba y matriz de casos
- Pruebas de seguridad (OWASP top 10 basico, controles de acceso, inyeccion)
- Pruebas de accesibilidad (WCAG 2.1 AA basico) y compatibilidad cross-browser
- Pruebas de carga/rendimiento basicas y validacion de respaldo + restauracion
- Ajustes derivados del piloto y pase a produccion


### M6 - Documentacion, transferencia de codigo y handover

- Documentacion tecnica (arquitectura, API, BBDD) y de operaciones (deploy, backup, restore)
- Guia de usuario (CGID + Responsable EF) y FAQ interna
- Handover formal + sesion de transferencia de codigo fuente a OLACEFS (IP cedida)



## Supuestos

- KLG reutiliza modelado, prototipos y aprendizajes de las dos propuestas CUNIX previas (abril 2025, V1 completa y V2 minima) para acortar el discovery y el modelo de datos
- El cliente provee las guias metodologicas IMPGAI AR, IMPGAI Regional e IMPGPP con formulas, ponderaciones y categorias cerradas antes de iniciar el desarrollo del Producto 2
- La identidad visual Gener.A y los activos graficos del logo son provistos por la contraparte tecnica
- Metodologia agil con sprints virtuales de 15 dias; sin presencialidad en dependencias del cliente
- El codigo fuente, documentacion y derechos patrimoniales se ceden integramente a OLACEFS al cierre (sin pago adicional, segun TDR seccion XIII)
- Stack basado 100% en software libre (Next.js / Node/Nest / PostgreSQL) sin licencias restrictivas
- El soporte evolutivo/preventivo/adaptativo por 12 meses se cotiza como linea separada y no esta incluido en este alcance
- Hosting / infraestructura cloud a cargo de OLACEFS o cotizado aparte


## Riesgos

- El motor de calculo depende de que las formulas IMPGAI/IMPGPP esten cerradas y aprobadas por escrito antes de desarrollar; cambios metodologicos pueden impactar cronograma
- Plazo de 60 dias corridos es apretado para 5 productos secuenciales con validacion de contraparte tecnica entre cada uno
- El Producto 5 reemplaza el UAT libre del cliente por una prueba piloto formal con pruebas de seguridad, accesibilidad, carga y respaldo; cualquier falla gatilla reciclos
- Dependencia del circuito de aprobacion con mail institucional genera-a-res@ang.gov.ar (configuracion de DNS/SPF a coordinar)
