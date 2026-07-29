---
rol: plantilla
tipo: docx
origen: anexo_n_1_funcionalidades_safi-1784045843.docx
---
Anexo N°1: Funcionalidades SAFI

Contrato De Expropiaciones

Junio/2026

Ministerio de Obras Públicas

DIRECCIÓN DE PLANEAMIENTO

# Contexto

Actualmente, la Dirección de Planeamiento se encuentra en un proceso de migración y modernización del sistema SAFI. En este marco, se aborda particularmente la migración del módulo de Expropiaciones, cuyas funcionalidades asociadas a la creación y modificación de Contratos de Expropiación se describen en el presente documento como apoyo al proceso de migración.

Adicionalmente, y con el fin de evitar dobles digitaciones y mejorar la trazabilidad de la información, se considera la integración del módulo de Expropiaciones de SAFI con el Sistema de Expropiaciones (SIEX), manteniendo a SIEX como sistema maestro de la información de expropiaciones y a SAFI como consumidor de dicha información para la gestión de la etapa financiera.

# Glosario de términos

Para una mayor comprensión del documento aquí hay un listado con todas las terminologías.

SAFI = Sistema de Administración Financiera.

SIEX = Sistema de Expropiaciones (sistema fuente para consulta de datos de expropiaciones).

Ficha de Expropiación = Registro principal del proceso de expropiación en SAFI.

Expediente = Identificador administrativo asociado a una expropiación (campo “N° de Expediente”).

Lote = Unidad asociada a una expropiación (proviene desde SIEX) utilizada para conformar contratos.

Tasación = Valor asociado al lote (campo “Monto de Tasación de Lote”).

Monto Vigente = Monto adjudicado más las modificaciones del contrato.

Tipo de Financiamiento = Tipo de entidad responsable del pago (sectorial / mandantes externos / extrasectorial).

Compromiso de fondos = Registro presupuestario que reserva los montos a un contrato específico o concepto de gasto.

Programación (del contrato) = Registro de programación presupuestaria asociada al contrato.

# Flujo de Contratos de Expropiaciones

La expropiación es el modo que tiene el estado de disponer de una propiedad de un bien o un derecho a una persona particular, a cambio de una compensación; los terrenos se lotean, evalúan y se decreta el pago.

El proceso de gestión de Contratos de Expropiación en el Sistema SAFI se compone de las siguientes etapas, las cuales deberán ejecutarse de manera secuencial, asegurando la trazabilidad y consistencia de la información y su integración con el sistema SIEX

# Funcionalidades Específicas

Las funcionalidades descritas en el presente documento constituyen el alcance mínimo obligatorio para la implementación del sistema.

Las imágenes son referenciales, los flujos y funcionalidades representados en ellas deberán ser respetados. Considerar como referencia el diseño actual.

La integración con SIEX se realizará mediante mecanismos de interoperabilidad disponibles, debiendo el proveedor considerar acceso a servicios o interfaces que permitan la consulta de información.

Todas las validaciones descritas deberán implementarse salvo restricciones técnicas debidamente justificadas.

## Ingreso Ficha de Expropiación

| La expropiación es el modo que tiene el estado de disponer de una propiedad de un bien o un derecho a una persona particular, a cambio de una compensación; los terrenos se lotean, evalúan y se decreta el pago. | La expropiación es el modo que tiene el estado de disponer de una propiedad de un bien o un derecho a una persona particular, a cambio de una compensación; los terrenos se lotean, evalúan y se decreta el pago. |

| --- | --- |

| Campo | Validación |

| Ministerio | Campo por defecto. |

| Servicio | Selector se despliega dependiendo del perfil asignado. Si es sólo un servicio debe aparecer por defecto |

| Centro de Gestión | Selector se despliega dependiendo del perfil asignado. Si es sólo un centro de gestión debe aparecer por defecto |

| Subcentro de Gestión | Selector se despliega dependiendo del perfil asignado. Si es sólo un subcentro de gestión debe aparecer por defecto |

| Imagen Referencial | Al grabar: |

| Se debe presionar botón Grabar y luego ingresar los siguientes campos. | Se debe presionar botón Grabar y luego ingresar los siguientes campos. |

## Buscador de Expediente

| Campo | Validación |

| --- | --- |

| N° de Ficha | Campo se completa de forma automática una vez llenado todos los campos y generando la ficha de expropiación. |

| N° de Expediente | Campo Alfanumérico Opción buscar en ventana emergente (SIEX) Ingreso manual de no ocupar el buscador Opcional Debe filtrar buscador de acuerdo con perfil |

| Región | Selector (Todas las regiones) Desde SIEX Editable Opcional |

| Fecha Inicio Expropiación | Campo con 2 selectores Mes Año Obligatorio |

| Nombre de la Ficha | Desde SIEX Campo alfanumérico de un máximo de 400 caracteres  Obligatorio Editable |

| Descripción Ficha | Desde SIEX Campo alfanumérico de un máximo de 400 caracteres  Obligatorio Editable |

| N° de resolución | Integración SIEX Buscador por número por aproximación Se pueden agregar más de una Debe filtrar buscador de acuerdo a perfil Al seleccionar resolución debe mostrar el listado de lote por resolución. Grilla desplegable por Resolución. Cada resolución trae mínimo un lote, máximo 20 |

| Botón Grabar Ficha | Después de ingresar todos los campos |

| Imagen Referencial |  |

## Visualización y selección de Lotes

| Campo | Validación |

| --- | --- |

| N° de Lote | Campo Alfanumérico y guiones Se pueden eliminar Integración SIEX |

| Monto de Tasación de Lote | Campo Numérico con separador de miles Obligatorio Integración SIEX |

| Propietario en SII | Campo alfanumérico de un máximo de 400 caracteres Obligatorio Integración SIEX |

| Rol SII | Campo alfanumérico, acepta guiones |

| Etapa del Lote | Integración SIEX Selección de Lotes con los que se requiere trabajar |

| Imagen Referencial | Imagen 1: Ingreso de lote, debe cumplir con la grilla que se defina en el momento del desarrollo.  Imagen 2: Grilla referencia, solo diseño, faltan campos que agregar Resolución N° XXXX |

## Crear Contrato de Expropiación

| En esta sección se realiza la creación del Contrato de Expropiación, se deben seleccionar los lotes por resolución, visualizados de manera horizontal. Información debe venir desde SIEX por búsqueda de Expediente | En esta sección se realiza la creación del Contrato de Expropiación, se deben seleccionar los lotes por resolución, visualizados de manera horizontal. Información debe venir desde SIEX por búsqueda de Expediente |

| --- | --- |

| Campo | Validación |

| Ministerio | Campo por defecto. |

| Servicio | Viene desde la Ficha Por defecto |

| Centro de Gestión | Viene desde la Ficha Por defecto |

| subcentro de Gestión | Viene desde la Ficha Por defecto |

| Fecha Inicio – Fecha Fin | Selector (Mes y Año) Obligatorio Viene desde la Ficha, se puede editar |

| Tipo de contrato | Expropiaciones, por defecto |

| Monto vigente | Monto Vigente: suma del monto de los lotes seleccionados  No editable |

| Nombre Propuesto al Contrato | Campo alfanumérico. Concatena el nombre en automático entre los Lotes seleccionados y el nombre de la ficha Modificable Obligatorio |

| Descripción | Campo alfanumérico de un máximo de 400 caracteres Obligatorio Modificable |

| Botón Grabar | Obligatorio para que aparezca el botón de Finalizar el Proceso. |

| Botón e ícono Editar | Solo para el nombre y descripción Opcional |

| Botón Imprimir Formulario | En cada momento del proceso |

| Imagen referencial | Imagen 1:    Imagen 2:  Imagen 3:  Imagen 4: |

| Para finalizar el proceso la creación del contrato se debe presionar el botón Generar Contrato. (Imagen 2). Con esta acción el contrato queda en estado “Adjudicado”.  (imagen 4) Le debe direccionar a la página de Programación. Luego debe crear el compromiso de Fondos. | Para finalizar el proceso la creación del contrato se debe presionar el botón Generar Contrato. (Imagen 2). Con esta acción el contrato queda en estado “Adjudicado”.  (imagen 4) Le debe direccionar a la página de Programación. Luego debe crear el compromiso de Fondos. |

# Resolución/Decreto Expropiación

| Campo | Validación |

| --- | --- |

| Ministerio de Obras Públicas | Campo por defecto No editable. |

| Ingresar Resolución Original Expropiaciones | Texto No editable. Búsqueda en SIEX por número de ficha o contrato Integración SIEX |

| Responsable | Campo por defecto, Nombre de la persona que ingresa o selecciona la resolución. No Editable |

| Servicio | Selector  Libre, todos los servicios |

| Centro de Gestión | Selector, Libre, de acuerdo al primer nivel. Por defecto |

| N° Resolución | Numérico  Obligatorio |

| Fecha Documento | Campo Fecha  Obligatorio |

| Tipo | Selector Obligatorio |

| Resolución | Por defecto Decreto Exento – Expropiación No Editable |

| Año Resolución | Por defecto de la Fecha Documento |

| Imagen Referencial |  |

| Al rellenar los datos solicitados se presiona botón Grabar Resolución que guarda los datos del encabezado con el siguiente orden: responsable, Servicio, centro de gestión, resolución n° documento, tipo resolución y fecha emisión (Todos los campos por defecto por ruta de ingreso) para luego presionar seleccionar contratos. | Al rellenar los datos solicitados se presiona botón Grabar Resolución que guarda los datos del encabezado con el siguiente orden: responsable, Servicio, centro de gestión, resolución n° documento, tipo resolución y fecha emisión (Todos los campos por defecto por ruta de ingreso) para luego presionar seleccionar contratos. |

| Datos del contrato:  Búsqueda del contrato para asociar a la resolución, se debe ingresar el N° del contrato o buscar por el nombre para luego presionar botón Contrato y que se desplieguen los siguientes campos: | Datos del contrato:  Búsqueda del contrato para asociar a la resolución, se debe ingresar el N° del contrato o buscar por el nombre para luego presionar botón Contrato y que se desplieguen los siguientes campos: |

| --- | --- |

| Campo | Validación |

| Cabecera de Resolución | De acuerdo a Imagen 1 |

| Listado de Contratos | Por número Por nombre Filtro de acuerdo al perfil Contrato debe encontrarse con un compromiso de fondos aprobado. |

| Grilla de Búsqueda | № Contrato. Nombre del Contrato.  Centro Gestión. Año Vigencia. Tipo de Financiamiento. |

| Selección de Contrato | Nombre Contrato. Monto Vigente del Contrato. N° del Contrato. Hipervínculo en N° Y nombre. Campos desplegables de Contrato. Se puede agregar más de un contrato por resolución (imagen 2). |

| Programación del Contrato | Programación Vigente. Botón de “Ir a programación”. |

| N° de Lote Asociados al Contrato | Grilla anteriormente documentada. Se puede eliminar lotes, se debe ajustar el monto del contrato.  Se debe dejar al menos un lote asociado |

| Ingresar Fecha de Resolución | Texto, por defecto |

| Fecha del Tramite (Imagen 3) | Obligatorio Fecha debe ser igual o mayor que fecha de documento (Imagen 4) |

| Tramitar Resolución | Se cambia a estado Tramitada Estado del Contrato modifica al estado de “Resolución o Decreto Tramitado” Fin del flujo. |

| Imágenes referenciales | Imagen 1:  Imagen 2:  Imagen 3:  Imagen 4: |

| Los lotes deben estar seleccionados, si el usuario quiere dejar uno fuera y presiona botón Grabar Contrato debe advertirle que lote es para continuar, si continua el flujo debe ingresar fecha de trámite (no mayor a la fecha actual), si cumple la validación debe presionar Tramitada. El contrato queda en estado “Resolución o Decreto Tramitado”. Con esta acción se pueden generar pagos.  Se deben ocupar las siguientes alertas y las que ya se encuentran implementadas dependiendo de lo que se requiera. | Los lotes deben estar seleccionados, si el usuario quiere dejar uno fuera y presiona botón Grabar Contrato debe advertirle que lote es para continuar, si continua el flujo debe ingresar fecha de trámite (no mayor a la fecha actual), si cumple la validación debe presionar Tramitada. El contrato queda en estado “Resolución o Decreto Tramitado”. Con esta acción se pueden generar pagos.  Se deben ocupar las siguientes alertas y las que ya se encuentran implementadas dependiendo de lo que se requiera. |

# Mensajes o alertas

Campo Vacío, destacado y alerta:

# Buscadores

Por Contrato, Por Centro de Gestión y Por N° de Ficha, Misma Funcionalidades y validaciones ya incorporadas.
