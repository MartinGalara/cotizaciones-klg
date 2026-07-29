---
rol: plantilla
tipo: docx
origen: anexo_n_2_especificaciones_t_cnicas_de_la_soluci_n-1784045843.docx
---
Anexo N°2: Especificaciones Técnicas de la Solución

Contrato De Expropiaciones

Junio/2026

Ministerio de Obras Públicas

DIRECCIÓN DE PLANEAMIENTO

# Disposiciones Generales

El MOP establece que el stack tecnológico para este proyecto será Microsoft .Net Core 8 (C#), bajo el patrón de arquitectura MVC y utilizando el lenguaje de programación C# con un enfoque en el paradigma procedural y Base de Datos Oracle.

Los componentes de software y la aplicación desarrollada deberán implementarse conforme al modelo de arquitectura definido por el MOP. Actualmente, el sistema se basa en una arquitectura lógica de tres capas, descritas de la siguiente forma:

- Capa de Presentación

- Capa de Negocio

- Capa de Datos

# Módulos y Buscadores a Desarrollar

Los módulos y buscadores deberán desarrollarse conforme a la arquitectura, lineamientos técnicos, controles de seguridad, mecanismos de auditoría e integraciones definidas en los apartados siguientes, y su implementación deberá ser considerada en la planificación e hitos de pago del proyecto.

El detalle funcional, operativo y de negocio de cada uno de los módulos y buscadores señalados en el presente apartado se encuentra desarrollado en el documento Anexo N°1 “Funcionalidades SAFI”, el cual forma parte integrante de las presentes Bases. Dicho documento establece el alcance, comportamiento esperado, reglas de negocio y consideraciones funcionales asociadas a cada módulo.

Sin perjuicio de lo anterior, durante la ejecución del proyecto, el detalle funcional podrá ser objeto de ajustes o precisiones, derivados del proceso de levantamiento técnico, validaciones con usuarios, dependencias normativas o restricciones técnicas identificadas, los cuales deberán ser debidamente analizados, documentados y validados por la Contraparte Técnica, sin que ello implique una modificación del alcance global de la contratación, salvo que se establezca formalmente mediante los mecanismos contractuales correspondientes.

# Reglas generales de validación y comportamiento del sistema

| Estos conceptos son aplicables para todo el flujo de cada etapa y proceso del sistema. |

| --- |

| Perfil | Disponer de los perfiles para desarrolladores y perfil para distintos usuarios considerando los módulos a revisar e intervenir. |

| --- | --- |

| Campo fecha | Numeral, dar opción de calendario para elegir la fecha Formato: dd/mm/yyyy), no permitir otro, debe avisar Invalidar una fecha que no corresponda al mes y año aperturado, avisar. |

| Campo numérico | Mostrar con separación de miles y ajustados a la derecha Deben mostrar el monto total al final cuando se trata de varias columnas. Validar si es entero, decimal (cuantos) y si se permiten ceros. Debe permitir copiar y pegar. Debe aceptar puntos y espacios al comienzo y al final. Guardar en $ |

| Campo Alfanumérico | Validar largo según definido en BD. Debe aceptar letras, números, guiones, apostrofes, entre otros. Si se pega un texto más largo se debe cortar Debe permitir copiar y pegar. |

| Rut | Validar, cuando un Rut no exista avisar |

| Auditoría | Guardar auditoría de los cierres de procesos, fecha, hora y responsable sobre los procesos de cierres de las etapas, incluye las auditorías de crear contrato y de programaciones. |

| Grillas | Deben contar con filtro por columna o uno general, en caso de que no se indique lo contrario. Debe estar paginada. Debe dar la opción de cambiar la cantidad de registros que se muestran. En caso de que tengan valores estos se deben de sumar el final de la grilla, excepto que se indique lo contrario. Debe permitir ordenar por columnas que se muestran. Siempre se debe confirmar en qué orden se quiere ver la información que se está mostrando. Los encabezados de las grillas deben estar centrados. |

| Buscadores | Los buscadores no son sensibles a las mayúsculas y minúsculas y si tienen o no acentos. Acepta palabras claves o medias frases. |

| Excel | Debe permitir opción de bajar a Excel en cualquier búsqueda |

| Selector | Pre-seleccionar un valor en caso de que solo tenga una opción. Para el caso del servicio, centro de gestión y subcentro de gestión (si existe), validar si es necesario filtrar según perfil de usuario. |

| Cabecera | La cabecera debe ser bien definida, alineada, estandarizada y congruente de acuerdo con la información que se ha ido incorporando. |

| Campo vacío | Avisar cuando el formulario de la página se encuentre vacío e indicar el campo a ingresar |

| Ventana Emergente | Las ventanas emergentes, salvo se diga lo contrario, deben contar con los botones al menos de: Volver y Grabar y en la esquina derecha “X” para cerrar. |

| Botón Modificar | Debe ir en cada proceso de creación del contrato y debe modificar el dato, salvo se indique lo contrario, hasta el cierre de proceso. |

| Botones en general | Estos deben estar funcionales cuando se abre una ventana emergente y regresa, solo se inhabilitan cuando se indica. Los botones deben ser estandarizados, es decir, que ocupen la misma posición en todas las páginas, mismo color y nombre. |

| Buscadores | De los documentos que se están creando deben existir buscadores, estos pueden ser por campos a seleccionar, por Nº, por nombre u otro concepto, esto dependerá del tipo de documento. |

# Arquitectura de la Solución

## Capa de Presentación

La Capa de Presentación se encarga de desplegar los componentes de software que permiten la interacción de los usuarios con las funcionalidades y servicios de la plataforma, a través de la aplicación web. Esta capa es responsable de la experiencia de usuario (UX) y la interfaz gráfica de usuario (GUI).

Los componentes de software correspondientes a esta capa deberán cumplir con los siguientes lineamientos:

- No se deberá implementar lógica de negocio ni de persistencia de datos en esta capa. La lógica de negocio debe residir en la Capa de Negocio.

- Se deberá utilizar HTML5 y frameworks de JavaScript, como Bootstrap, para la creación de interfaces responsivas y accesibles.

- La aplicación deberá ser completamente funcional y compatible con los navegadores Google Chrome y Microsoft Edge, garantizando una experiencia de usuario consistente en ambos.

- Se deberá utilizar JavaScript para la captura de eventos y la validación de la información introducida por el usuario en formularios y otros componentes de entrada.

- No se deben crear Clases Ficticias en la Capa de Presentación. En su lugar, se deberá utilizar Enumerable cuando sea necesario para la manipulación de datos en esta capa.

- Restricciones de datos:

- La longitud máxima de las cadenas de texto será de 4.000 caracteres.

- El tamaño máximo de los datos que se procesen no deberá superar los 3 MB.

- Los tipos de archivos que los usuarios podrán adjuntar en la aplicación deben ser previamente validados y aprobados por la Contraparte Técnica. Esta validación busca garantizar la seguridad y el correcto manejo de los archivos dentro del sistema.

## Capa de Negocio

La Capa de Negocio es responsable de implementar las reglas de negocio, la lógica operativa y los flujos de trabajo que rigen el funcionamiento de la aplicación. Esta capa actúa como intermediaria entre la Capa de Presentación y la Capa de Datos, garantizando la separación de responsabilidades.

Los componentes de software desarrollados para esta capa deberán cumplir con los siguientes lineamientos técnicos:

- Toda la lógica de negocio, las validaciones y los procesos automáticos deberán ser implementados exclusivamente en esta capa, evitando la duplicación de lógica en otras capas.

- No se permitirá la creación ni el uso de Páginas Intermedias para la ejecución de lógica de negocio. Todas las interacciones y flujos deberán pasar obligatoriamente por esta capa para garantizar la trazabilidad y su correcta implementación.

- No se debe permitir que la Capa de Presentación acceda directamente a la Capa de Datos. Todas las solicitudes de datos deben pasar por esta capa.

## Capa de datos

La Capa de Datos se encarga de la gestión y acceso a las fuentes de información necesarias para el funcionamiento de la aplicación. Esta capa expone los datos exclusivamente a través de la Capa de Negocio, asegurando la separación de responsabilidades y la integridad de la información.

El desarrollo de los componentes de esta capa deberá cumplir con los siguientes lineamientos técnicos:

- No está permitido realizar consultas directas o "en duro" a la base de datos. Todas las consultas deben estar encapsuladas en procedimientos que permitan la reutilización y el control de acceso.

- Cualquier modificación al modelo de datos existente, incluidas la creación, actualización o eliminación de tablas, columnas o relaciones, deberá ser previamente aprobada por la Contraparte Técnica.

- Los procedimientos y funciones de cada módulo deberán estar agrupados en un único Package, lo que facilita la organización, reutilización y control de la lógica de acceso a los datos.

- Todas las tablas nuevas o intervenidas deben contar con:

- Llaves primarias que garanticen la unicidad de los registros.

- Llaves foráneas que aseguren la integridad referencial entre tablas relacionadas.

- Índices que optimicen la velocidad de búsqueda y la eficiencia de las consultas.

- Las consultas deben estar optimizadas para garantizar tiempos de respuesta menores a 5 segundos, informando a la Contraparte Técnica en caso de que una consulta exceda este límite para su evaluación y análisis de optimización.

- Los archivos que se adjunten en la aplicación deberán estar debidamente registrados en la base de datos.

# Herramientas de Desarrollo

Las Herramientas de Desarrollo corresponden a los programas, frameworks, librerías y recursos técnicos definidos por el MOP para la creación, mantenimiento de software y aplicaciones integradas en la plataforma .Net Core 8 (C#).

Los lineamientos a seguir para la utilización de estas herramientas son los siguientes:

- Todo programa, herramienta de desarrollo o software de apoyo (ya sea gratuito o de pago) deberá ser validado y aprobado previamente por la Contraparte Técnica antes de su utilización.

- Las librerías externas y los paquetes NuGet que se integren al proyecto deberán ser validados y aprobados por la Contraparte Técnica para garantizar la seguridad, la compatibilidad y la estabilidad del sistema.

- Se recomienda priorizar el uso de librerías oficiales o ampliamente reconocidas para minimizar riesgos de seguridad y facilitar el mantenimiento.

Versionamiento

En el contexto del desarrollo de las aplicaciones y componentes, los lineamientos a seguir para el versionamiento son los siguientes:

- El control de versiones deberá realizarse utilizando las herramientas provistas por el MOP, las cuales serán definidas y entregadas durante la reunión de inicio Kick-Off del proyecto.

- Se deben registrar todas las versiones de los componentes de software, incluidos los cambios realizados en el código fuente, configuraciones y otros archivos críticos para el sistema.

- Es obligatorio documentar, mediante el método que será entregado en el Kick-Off

- Todos los métodos añadidos o modificados en el software.

- Todos los objetos de la base de datos, incluyendo tablas, vistas, procedimientos almacenados, índices y relaciones que hayan sido creados o modificados.

- Cada versión debe permitir la identificación del desarrollador responsable del cambio, la fecha de modificación, la descripción del cambio y el motivo de la actualización.

# Despliegue y Ambientes

Con el objetivo de asegurar la calidad, la seguridad y la estabilidad de la solución antes de su liberación definitiva. Se han definido para este proceso son los siguientes ambientes de despliegue:

● Desarrollo: Ambiente destinado a la construcción, integración y pruebas iniciales de la aplicación por parte de los desarrolladores.

● Pruebas: Ambiente donde se realizan pruebas de calidad, funcionalidad e integración, generalmente gestionado por los equipos de QA.

● Producción: Ambiente final donde la aplicación está disponible para los usuarios finales y opera en condiciones reales.

El tiempo requerido para el despliegue en cada ambiente, excluyendo el proceso de revisión, es el siguiente:

● Desarrollo: 1 día hábil.

● Pruebas: 1 día hábil.

● Producción: 3 días hábiles.

La documentación requerida para el despliegue deberá entregarse antes de las 16:00 horas del día correspondiente.

Si la documentación es entregada después de las 16:00 horas, el proceso de despliegue se realizará al día hábil siguiente.

En la etapa de desarrollo del Aplicativo se requiere entregar los días viernes un despliegue de avance y un archivo con el detalle de lo que contiene la solución.  En caso de ser feriado se ajusta la entrega para el siguiente día hábil.

# Autenticación, Seguridad y Perfilamiento de Usuarios

El sistema debe cumplir con lineamientos de seguridad como tener mecanismos de autenticación y perfilamiento de usuarios que garanticen la integridad, confidencialidad y control de acceso a la aplicación. Estos mecanismos deben cumplir con los lineamientos definidos por el MOP y hacer uso de los recursos y servicios técnicos que este provee.

Autenticación de usuarios

- La autenticación de usuarios deberá realizarse mediante el protocolo LDAP (Protocolo Ligero de Acceso a Directorios), utilizando el Active Directory (AD) como fuente de autenticación.

- Para ello, el sistema deberá integrarse con los Web Services proporcionados por el MOP, que serán responsables de la autenticación y validación de las credenciales del usuario.

- Todos los usuarios deberán ingresar al sistema exclusivamente a través de la página de inicio, donde se realizará la autenticación correspondiente mediante el AD.

Control de sesión

- Todas las páginas que formen parte del sistema deberán implementar controles de sesión activa.

- Se debe verificar que el usuario haya accedido al sistema a través de la página de inicio y que la autenticación en el Active Directory (AD) haya sido exitosa.

- En caso de que no se detecte una sesión activa, el sistema deberá redirigir automáticamente al usuario a la página de inicio de sesión.

Perfilamiento de usuarios

- Cada usuario deberá ser perfilado de acuerdo con los roles o permisos asignados al momento de acceder al sistema.

- Cada página del sistema deberá validar el perfil del usuario para asegurar que solo pueda acceder a las funcionalidades y secciones autorizadas según su perfil.

- El control de perfilamiento debe ser aplicado en cada página, bloqueando o restringiendo el acceso a funcionalidades que no correspondan al perfil del usuario.

# Auditoría y Monitoreo

Con el fin de garantizar la trazabilidad, control y seguridad de los procesos y transacciones realizadas en el sistema, se deberán implementar módulos o funcionalidades de auditoría y monitoreo que permitan el registro y seguimiento de las acciones ejecutadas por cada usuario.

Alcance de la auditoría:

Los procesos ejecutados que deben ser auditados incluyen:

- Creación de datos o documentos.

- Modificación o actualización de datos o documentos.

- Cambios de Estado de Documentos

- Eliminación de datos o documentos.

Datos mínimos que registrar:

Para todas las actividades sujetas a auditoría, se deberá registrar la siguiente información:

- Nombre del usuario que realizó la acción.

- Fecha y hora exacta de la acción realizada, considerando la precisión en segundos.

- Tipo de acción ejecutada (Creación, Modificación, Eliminación).

# Integraciones con Sistemas Institucionales y Externos

Con el objeto de asegurar la interoperabilidad del sistema SAFI con plataformas institucionales y sistemas externos relevantes para la gestión de los procesos asociados a Contratos de Expropiaciones, el proyecto considera la incorporación de integraciones con el sistema de Expropiaciones (SIEX).

El detalle funcional, alcance específico, flujos, validaciones, restricciones y consideraciones técnicas asociadas a cada una de estas integraciones se encuentran descritos en el documento Anexo N°1 “Funcionalidades SAFI”, el cual forma parte integrante de las presentes Bases Técnicas.
