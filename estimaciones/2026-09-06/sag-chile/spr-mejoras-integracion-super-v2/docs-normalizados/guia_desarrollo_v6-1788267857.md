---
rol: sustancial
tipo: pdf-texto
origen: guia_desarrollo_v6-1788267857.pdf
---
## Pagina 1

DOCUMENTO GENERAL
GUÍA DE DESARROLLO
PARA SOLUCIONES
INFORMÁTICAS
SAG
Departamento de Tecnologías de la Información
D-XXX-XXX-XX-00?-versión
Entrada en vigencia: xx-xx-202? Pág. 1 de 41
0?
5202
orerbef
|
6
nóisreV

## Pagina 2

DOCUMENTO GENERAL
CONTENIDO
Contenido .............................................................. 2
1. Control del documento ............................................ 4
2. Glosario ......................................................... 5
3. Usuario objetivo ................................................. 5
4. Introducción ..................................................... 7
5. Metodología ...................................................... 8
6. Versionamiento ................................................... 9
6.1. Flujo para entregas ........................................... 10
7. Tecnología ...................................................... 12
7.1. Librerías ..................................................... 12
7.2. Back-End y APIS ............................................... 13
7.3. Front-End ..................................................... 16
7.4. Web Service ................................................... 18
7.5. Base de datos ................................................. 18
7.6. Aplicaciones móviles .......................................... 19
8. Seguridad ....................................................... 20
8.1. Marco Legal de Seguridad en el desarrollo ..................... 20
8.2. Prácticas de Seguridad en el Desarrollo ....................... 22
8.3. Consideraciones de seguridad Específicas para sistemas con
Inteligencia Artificial ............................................. 25
9. Ambientes ....................................................... 27
10. Etapas del desarrollo ........................................... 28
10.1. Definición de las historias de usuario ...................... 28
10.2. Comienzo del desarrollo ..................................... 29
10.3. Certificación de calidad (SQA) .............................. 29
10.4. Aprobación de seguridad ..................................... 30
10.5. Aprobación de usuarios ...................................... 30
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 2 de 41

## Pagina 3

DOCUMENTO GENERAL
10.6. Traspaso a la sección de soporte y despliegue de soluciones . 30
10.7. Paso a producción ........................................... 30
11. Normativa de desarrollo ......................................... 31
11.1. Reunión de definición tecnológica y de arquitectura ......... 31
11.2. Definición de patrón de diseño .............................. 31
11.3. Gestión de Logging .......................................... 32
11.4. Manejo de excepciones ....................................... 33
11.5. Auditoría ................................................... 33
11.6. Mecanismo de autenticación .................................. 33
11.6.1. Mecanismos de autenticación autorizados ................. 33
11.6.2. Registro de trazabilidad de accesos ..................... 34
11.6.3. Almacenamiento seguro de datos de identificación ........ 34
11.7. Documentación ............................................... 35
11.8. Buenas prácticas de codificación ............................ 35
12. Garantía ........................................................ 39
12.1. Activación de garantía ...................................... 39
13. Consideraciones ................................................. 40
14. Links útiles .................................................... 40
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 3 de 41

## Pagina 4

DOCUMENTO GENERAL
1. CONTROL DEL DOCUMENTO
Información del documento
Proyecto Documentación Normativas de Desarrollo de Software SAG
Sigla DNDS
Jefe de
Luis Urrea
Proyecto
Luis Urrea, Encargado
Preparado
Sección Desarrollo de Fecha 15-08-2020 Versión 05
por:
Sistemas
Sandra Camus, Jefa del
Revisado
Subdepartamento de Fecha 24-10-2024 Versión 05
por:
Sistemas
Marcelo Santana, Jefe
Aprobado
Departamento Tecnologías Fecha 24-10-2024 Versión 05
por:
de Información
Control de versiones
Versión Modificado por Fecha Descripción
1 Luis Urrea 15-08-2020 Creación del documento.
2 Luis Urrea 18-12-2020 Se agrega más detalle a los
puntos de la guía, pero no
modifica el fondo de lo
solicitado.
3 Luis Urrea 6-01-2021 Se agregan nuevos puntos y
se especifican otros
4 Luis Urrea 16-12-2022 Se actualiza la información
enfatizando más a las
estructuras.
5 Luis Urrea 1-10-2024 Se agrega sección de
ciberseguridad y actualizan
y profundizan los puntos ya
existentes.
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 4 de 41

## Pagina 5

DOCUMENTO GENERAL
6 Luis Urrea 12-02-2025 Se agrega sección que norma
uso en IA para desarrollos
y norma técnica para
autenticación.
2. GLOSARIO
Termino Descripción
HU Historia de usuario
SQA Aseguramiento de calidad de software (Software Quality
Assurance)
TI Tecnologías de la Información
DTI Departamento de Tecnologías de la Información
TS TypeScript, lenguaje de programación
JS JavaScript, lenguaje de programación
RESTful Describe servicios web que siguen los principios de la
arquitectura REST, utilizando métodos HTTP estándar
para operar sobre recursos identificados por URLs
únicas.
WIKI Sistema colaborativo de gestión de contenido que
permite la creación, edición y modificación de Páginas
Web, por múltiples usuarios.
PWA (Progressive
Aplicación Web que utiliza las últimas tecnologías Web
Web App)
para ofrecer una experiencia similar a una aplicación
nativa, incluyendo funcionamiento offline y
notificaciones Push.
API (Application
Interfaz de Programación de Aplicaciones: Conjunto de
Programming
definiciones y protocolos que permite la comunicación
Interface)
entre diferentes componentes de software.
3. USUARIO OBJETIVO
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 5 de 41

## Pagina 6

DOCUMENTO GENERAL
Este documento está orientado a gestores o coordinadores de proyectos, a
proveedores externos que comenzarán un desarrollo en SAG y a los perfiles
técnicos que participarán en proyectos tecnológicos de desarrollo con SAG.
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 6 de 41

## Pagina 7

DOCUMENTO GENERAL
4. INTRODUCCIÓN
Este documento tiene como objetivo definir los lineamientos asociados a los
desarrollos de soluciones tecnológicas del Servicio Agrícola y Ganadero
realizados, tanto de forma interna como externa.
El SAG es protagonista de varios procesos que tienen alto impacto a nivel
nacional, por lo tanto, se requiere constantemente la automatización de
estos procesos y actualizaciones.
Producto de lo anterior, el Departamento de Tecnologías de Información
(DTI) constantemente está realizando desarrollos y mejoras a los sistemas
que se encuentran en operación, por lo tanto, el objetivo de definir un
estándar busca la reutilización de piezas y componentes similares.
Se utilizará como lineamiento base, la Guía de Desarrollo de Software
entregada por la Secretaría de Gobierno Digital, en la que se mencionan
varias tecnologías y metodologías disponibles para ser utilizadas. En esta
guía se especificarán cuáles son las que se utilizarán en el SAG y cómo se
deben implementar. Por lo tanto, para comenzar un desarrollo es necesario
considerar tanto la Guía de Desarrollo de Gobierno Digital como el actual
documento, ya que son complementarios.
En esta guía se abordará lo siguiente:
• Metodología
• Versionamiento
• Tecnología
• Seguridad
• Ambientes
• Etapas del desarrollo
• Normativa de desarrollo
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 7 de 41

## Pagina 8

DOCUMENTO GENERAL
5. METODOLOGÍA
La metodología que se utiliza para llevar a cabo proyectos informáticos es
Scrum. Esta metodología ágil, se basa en el principio de dividir el proyecto
en iteraciones o "sprints" cortos de trabajo, durante los cuales se
desarrollan partes específicas del proyecto. Cada sprint comienza con una
reunión de planeación, en la que se determinan los objetivos y tareas a
realizar durante el sprint. Durante el sprint, se lleva a cabo el trabajo
y se monitorea el progreso a través de reuniones diarias breves llamadas
"stand-up". Al final de cada sprint, se lleva a cabo una revisión del sprint
y una planificación para el próximo sprint. Esta metodología nos permite
entregar valor de forma rápida y adaptarnos a los cambios en las necesidades
del proyecto de manera más eficiente.
Además, utilizamos Azure DevOps como herramienta para llevar a cabo nuestros
proyectos informáticos. Azure DevOps es una plataforma de servicios de
desarrollo de software en la nube de Microsoft que ofrece una amplia gama
de herramientas y servicios para ayudar a los equipos de desarrollo a
planificar, seguir y desplegar proyectos de software de forma más eficiente.
Esto incluye herramientas de planificación y seguimiento, control de código
fuente integrado, integración y entrega continua, y herramientas de prueba
y validación. Al utilizar esta plataforma, podemos colaborar y rastrear
cambios en el código fuente de manera más eficiente, implementar cambios
de forma rápida y sin problemas, y garantizar la calidad del software.
En lo que dice relación a la metodología, la Herramienta Azure DevOps se
utilizará para gestionar los siguientes puntos:
• Épicas, Feature e Historias de usuario (HU)
• Sprint
• Tareas
• Bugs
En el punto de “Etapas del Desarrollo” se especificará el uso de la
herramienta paso a paso.
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 8 de 41

## Pagina 9

DOCUMENTO GENERAL
Para los desarrollos en los cuales exista un proveedor externo, hay que
considerar lo siguiente:
• El proveedor debe contar con al menos un usuario con licencia de
Visual Studio Professional para hacer uso de la herramienta Azure
DevOps de manera completa.
• Al comenzar el proyecto, se deben indicar las cuentas de Microsoft
de los usuarios que interactuarán en el desarrollo para agregarlos a
la plataforma.
6. VERSIONAMIENTO
El versionamiento es el proceso para controlar y registrar cambios en los
archivos de un proyecto a lo largo del tiempo. Permite a los desarrolladores
volver a versiones anteriores de un proyecto si es necesario, y también
facilita la colaboración entre los miembros del equipo, ya que permite ver
quién realizó cada cambio y cuándo se realizó.
Este versionamiento es realizado en la herramienta Azure DevOps, la cual
permite contar con diversos repositorios asociados a un producto o proyecto.
Se debe utilizar Git para realizar esta actividad con el flujo de trabajo
denominado Git Flow, el cual permite trabajar de forma organizada con
diferentes requerimientos.
Es obligatorio trabajar con el flujo de trabajo indicado, versionando
constantemente en la respectiva rama de trabajo.
Con Git Flow todas las ramas a excepción de develop y master deben tener
prefijos. Si existiese alguna rama sin prefijo, esta se puede borrar sin
previo aviso ni coordinación.
Reglas generales del uso del repositorio:
• Siempre se deben actualizar las ramas “master” y “develop” con una
versión funcional, que no tenga errores de compilación que impidan
ejecutar la aplicación. Las ramas de trabajo, tales como feature,
release y hotfix deben ser actualizadas regularmente sin importar que
tenga o no errores de compilación.
• Las ramas “master” y “develop” deben ser actualizadas mediante “pull
requests”.
• En todo momento, al realizar los commit se debe indicar una
descripción clara de lo que se está actualizando.
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 9 de 41

## Pagina 10

DOCUMENTO GENERAL
• No se deben agregar al repositorio las carpetas que contengan archivos
que son subidos a través de la aplicación, tales cómo, PDF que se
adjuntan a una solicitud, logs, exportaciones Excel, etc.
• Sólo se deben versionar las librerías que no estén asociadas a un
gestor de paquetes como NUGET o NPM.
• Se debe contar con un archivo “.gitignore”
• El nombre de los repositorios debe seguir el siguiente patrón.
o sag.[NombreSistema].[TipoComponente].[Funcionalidad]
o Ej. sag.furi.api.registroactas
• No se permite generar un repositorio que contenga una solución con
múltiples proyectos, en estos casos, se deben generar repositorios
por cada uno de los proyectos.
6.1. FLUJO PARA ENTREGAS
A continuación, se indica el procedimiento de entrega de código.
6.1.1. SINCRONIZACIÓN DE RAMAS MASTER Y DEVELOP
Es imperativo que, al comienzo de cualquier desarrollo, la rama master esté
alineada con develop. Esta práctica asegura consistencia y evita
conflictos. En casos excepcionales donde no sea posible, se permite crear
feature directamente desde master.
a) Estructura de Nomenclatura para Feature:
Al generar un nuevo feature, se debe seguir la convención de nomenclatura:
feature/HU[NumeroID]_[Descripción].
Esta convención facilita la trazabilidad y asociación directa con las
Historias de Usuario (HU) correspondientes y da flexibilidad para adaptar
el desarrollo a estrategias de entregas parciales.
El nombre de feature en este contexto sería, por ejemplo:
feature/HU52365_creacion-login.
b) Integración de Feature a Develop:
Para un feature que corresponde a una única HU, su integración a la rama
develop se realizará mediante un Pull Request (PR). Este proceso es crucial
para asegurar la revisión de código y el cumplimiento de las buenas
prácticas establecidas en esta documentación, por lo tanto, se revisará y
validará el cumplimiento.
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 10 de 41

## Pagina 11

DOCUMENTO GENERAL
Una vez que el PR está aprobado y completado, se genera un release con el
mismo nombre del feature, por ejemplo, release/HU52365_creacion-login, para
mantener la consistencia y facilitar el seguimiento.
c) Procedimiento para Finalización de Release:
Conforme a los principios de GitFlow, una vez finalizado el release, se
debe efectuar un pull request hacia master y, tras su aprobación, realizar
un merge o PR hacia develop. Este paso es crítico para mantener la
estabilidad y la integridad del código en la rama principal.
6.1.2. MANEJO DE MÚLTIPLES HISTORIAS DE USUARIO (HU)
a) Creación de Feature Individuales por HU:
En situaciones donde la entrega englobe múltiples HU, se debe crear un
feature separado para cada una. Esto mejora la organización del trabajo y
permite un enfoque más detallado en cada tarea.
Por ejemplo:
• feature/HU10917_ModificarInformacion
• feature/HU10920_NuevoRegistro
• feature/HU10922_Notificacionesporcorreo
• feature/HU10923_NuevoRegistro
• feature/HU10964_BugVisualizarYGenerarArchivoExcel
• feature/HU10972_NuevoRegistro
• feature/HU11148_ExportarTodoEnExcel
• feature/HU11825_NuevoRegistroDetallesdecaptura
• feature/HU11827_NuevoRegistro
b) Consolidación de Feature para Entrega:
Para la entrega, se consolidan estos feature en solo uno, ejemplo:
• feature/modifica_home-anillos_agregacorreoaveencontrada
Este enfoque permite una revisión más eficiente y una integración
simplificada al realizar un único PR hacia develop.
c) Generación de Release para Múltiples HU:
Una vez aprobado en develop, se debe proceder a la creación del release
correspondiente, como:
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 11 de 41

## Pagina 12

DOCUMENTO GENERAL
release/modifica_home-anillos_agregacorreoaveencontrada.
Este paso es crucial para la validación final por parte de QA y el usuario,
garantizando así la calidad del software entregado.
6.1.3. MANTENIMIENTO Y LIMPIEZA DE RAMAS
Es esencial eliminar los feature de forma progresiva a medida que se
completan, para mantener un repositorio limpio y ordenado. Evitar la
existencia de múltiples ramas con funcionalidades similares es fundamental
para evitar la confusión y posibles conflictos de código.
7. TECNOLOGÍA
Con el propósito de homologar las tecnologías, para facilitar el trabajo y
la adopción de nuevos sistemas, se definirán a continuación cuáles son las
que se utilizarán para los desarrollos del SAG.
7.1. LIBRERÍAS
Una librería es un conjunto de funciones, clases o módulos de código que
se pueden utilizar para realizar tareas específicas en un programa de
software. Las librerías suelen estar escritas en lenguajes de programación
y se pueden incluir en un proyecto de software para utilizar sus
funcionalidades sin tener que escribir todo el código desde cero.
Las librerías pueden ser específicas de un lenguaje de programación o pueden
ser compatibles con varios lenguajes. También pueden ser propietarias o de
código abierto, lo que significa que pueden ser utilizadas de manera
gratuita y modificadas por cualquier persona.
Las librerías son útiles para ahorrar tiempo y esfuerzo al desarrollar
software, ya que permiten reutilizar código y utilizar funcionalidades que
ya han sido probadas y validadas. También pueden ayudar a mejorar la calidad
del código al utilizar funciones que han sido probadas y optimizadas por
otros desarrolladores.
Para construir librerías .DLL se debe utilizar el Framework .NET en su
versión más alta y estable a la fecha del comienzo del desarrollo, y se
debe codificar con el lenguaje C#. Para aplicaciones construidas con .NET
CORE o .NET 6 o superior, se debe mantener el lenguaje C#.
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 12 de 41

## Pagina 13

DOCUMENTO GENERAL
Para las aplicaciones NODE se debe utilizar esta misma tecnología de
desarrollo con lenguaje TS o JS.
Cuando se construye una librería, esta debe estar conectada a un repositorio
Git diferente al de la aplicación que la utilizará, y debe seguir las reglas
del versionamiento de la misma forma que el software que se está
desarrollando.
El código fuente de la librería debe contar con un README que especifique
información relevante, y cada uno de sus métodos públicos deben contar con
comentarios al detalle que permitan a los IDE de cada uno de los lenguajes
mostrar la información al momento de desarrollar siguiendo las buenas
prácticas indicadas en esta guía.
*Excepciones: Si la librería está orientada a un sistema antiguo, el cual
por temas de compatibilidad no permite utilizar un Framework más actualizado
y no existe otra alternativa que pueda ser resuelta con alguna otra
tecnología, se podrá construir la librería con otro Framework. La
justificación deberá ser aprobada por el encargado de la Sección de
Desarrollo o por el Arquitecto de Software.
7.2. BACK-END Y APIS
Back-End es el término utilizado para describir la parte de un sistema
informático que se encarga de las tareas que ocurren "detrás de escena",
éstas tareas pueden incluir la gestión de datos, la integración con otras
aplicaciones o sistemas, el procesamiento de transacciones, y cualquier
otra tarea que no esté directamente relacionada con la interfaz de usuario
o la experiencia del usuario final.
El Back-End suele incluir servidores, bases de datos y otras tecnologías
que se utilizan para almacenar, gestionar y procesar datos. También puede
incluir lógica de negocio y código de aplicación que se ejecuta en el
servidor para realizar tareas específicas.
Para el desarrollo del Back-End existen 4 alternativas:
• TS framework Adonis (para sistemas nuevos)
• TS otros frameworks
• Node JS
• C# (Net Core o Net 7 hasta la última versión estable)
• Python
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 13 de 41

## Pagina 14

DOCUMENTO GENERAL
Para construir un Back-End eficiente, es importante tener en cuenta varios
factores. En primer lugar, es necesario considerar la implementación de una
API RESTful bien documentada y que incluya herramientas como Swagger para
facilitar la prueba de métodos directamente. Además, es fundamental tener
en cuenta la seguridad de acceso a la API mediante token. Si el Back-End
comparte funciones con otros aplicativos, es recomendable construir estas
acciones como microservicios, lo que permite una mayor flexibilidad y
escalabilidad del sistema. En resumen, la estrategia de construcción del
Back-End debe ser cuidadosamente planificada y considerar tanto la
documentación y la facilidad de prueba, como la seguridad y la
escalabilidad.
En todo momento se debe contemplar la seguridad, por lo tanto, los accesos
a la capa Back-End deben cumplir como mínimo con lo siguiente.
• Acceso vía HTTPS
• Autorización por Token JWT
• Gestion de roles
• Adopción de prácticas de seguridad sólidas en todas las etapas del
proceso de desarrollo
• Encriptación de datos sensibles
o La definición de datos sensibles se debe revisar de forma
particular en cada desarrollo.
Todo Back-End debe contemplar las siguientes url de control y estatus.
• Health Endpoint: Debe devolver rápidamente un estado de “OK” o
“Error” para indicar si el servicio está operativo. Se adjunta
estructura mínima que debe contener:
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 14 de 41

## Pagina 15

DOCUMENTO GENERAL
{
"status": "UP",
"details": {
"database": {
"status": "UP",
"responseTime": "50ms"
},
"queueSystem": {
"status": "UP",
"responseTime": "30ms"
},
"externalAPI": {
"status": "DOWN",
"error": "Timeout error after 5000ms"
}
}
}
• Info Endpoint: Ofrece información general sobre el API o
microservicio, como la versión, información del último commit del
repositorio, fecha de compilación y otros datos relevantes para
la gestión de versiones y auditoría. A continuación, se indica la
estructura mínima que debe contener:
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 15 de 41

## Pagina 16

DOCUMENTO GENERAL
{
"applicationName": "MyMicroserviceApp",
"version": "1.2.3",
"description": "Este Microservicio hace cosas.",
"build": {
"timestamp": "2023-12-18T12:34:56Z",
"branch": "main",
"commit": "a1b2c3d4e5f6",
"environment": "production"
},
"maintainer": {
"name": "Tech Team",
"email": "techteam@example.com"
},
"dependencies": {
"database": "PostgreSQL 12.3",
"cache": "Redis 6.0",
"externalApi": {
"name": "PaymentGatewayAPI",
"version": "v2"
}
}
}
7.3. FRONT-END
La capa Front-End es la parte de la aplicación con la que interactúa
directamente el usuario final, por lo que es crucial prestar especial
atención a su diseño y funcionalidad. Al ser el punto de contacto entre la
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 16 de 41

## Pagina 17

DOCUMENTO GENERAL
aplicación y el usuario, es importante que esté diseñada de manera clara,
intuitiva y fácil de usar. Esto se logra mediante la implementación de una
interfaz de usuario atractiva y bien pensada, así como a través de la
optimización de la navegación y la usabilidad de la aplicación. Al hacer
que la capa Front-End sea intuitiva y fácil de usar, podemos aumentar la
satisfacción del usuario final y mejorar la experiencia de uso de la
aplicación.
Para el Front-End, se deben considerar los siguientes elementos:
• Debe ser responsivo (Vista móvil).
• Debe considerar los mecanismos de navegación actuales, ya que los
usuarios finales están habituados en su día a día a operar de esa
forma, este concepto se llama usabilidad.
• Debe considerar la accesibilidad dentro de la aplicación, al menos
en los temas relacionados a colores y fuentes.
• Debe contemplar la carga asincrónica de elementos y datos, esto
para conseguir una experiencia de navegación rápida y fluida.
• En la versión productiva, los archivos JS deben estar minificados,
al igual que las hojas de estilo (css)
• Debe ser contemplado como desarrollo modular utilizando
componentes reutilizables.
• Deseable: Debe orientarse al desarrollo de una PWA, para manejar
de forma óptima los escenarios donde el usuario esté sin acceso a
internet.
Es importante tener en cuenta que, para mantener la integridad y la
seguridad de la aplicación, la capa Front-End no debe tener acceso
directo a la base de datos o a cualquier otro servicio relacionado con
la infraestructura. En su lugar, estos accesos deben ser realizados a
través de la capa Back-End, que actúa como intermediario entre la
interfaz de usuario y los servicios y datos subyacentes. De esta manera,
podemos proteger la aplicación de posibles ataques y garantizar la
integridad de los datos. Además, al separar la capa Front-End de los
servicios de Back-End, podemos mejorar la escalabilidad y la
flexibilidad de la aplicación.
Las tecnologías para construir la capa Front-End serán:
• React con NextJS (Para sistemas nuevos)
• Angular 8 o superior (Versión actual más estable)
• Ionic (Versión actual más estable)
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 17 de 41

## Pagina 18

DOCUMENTO GENERAL
Como alternativa, se puede utilizar .NET Core con un patrón MVC en su
última versión estable, pero esto debe ser discutido y argumentado.
7.4. WEB SERVICE
Un Web Service es una aplicación que se ejecuta en un servidor y que ofrece
servicios o funcionalidades a otras aplicaciones a través de Internet.
Estos servicios pueden ser accedidos por otras aplicaciones a través de una
interfaz de programación de aplicaciones (API). Los Web Services se utilizan
comúnmente para integrar diferentes sistemas, aplicaciones y para permitir
que estos intercambien datos y funcionalidades de manera sencilla y
automatizada.
Los Web Services suelen ser diseñados siguiendo estándares de la industria,
como SOAP (Simple Object Access Protocol) o RESTful (Representational State
Transfer), lo que les permite ser utilizados por diferentes aplicaciones y
plataformas sin necesidad de adaptarse específicamente a cada una de ellas.
Los Web Services son una parte fundamental de la arquitectura de
aplicaciones basada en servicios (Service Oriented Architecture, SOA), que
se basa en la idea de que las aplicaciones deben ser diseñadas como
conjuntos de servicios reutilizables que pueden ser accedidos y combinados
de manera flexible para crear soluciones más complejas.
Para el desarrollo de los Web Services, existen dos alternativas que
dependerá de lo que se transmite.
• El SAG cuenta con varios sistemas y procesos vinculados a
certificados, los cuales deben ser firmados y transmitidos. Esta
comunicación ocurre con los documentos XML, por lo tanto, y sólo para
estos casos los servicios web deben ser construidos utilizando el
protocolo SOAP con WCF y C# como lenguaje de programación (Aplican
reglas del punto 4.1).
• Para los servicios web que no tengan relación con certificados
electrónicos, se utilizará RESTful, y con una mirada de
microservicios, es decir, atómicos con bajo nivel de acoplamiento y
deben responder a un tema específico.
Para los servicios, se puede utilizar NODE JS, TS, .NET Core o .Net 5+,
Python. Cualquier otra tecnología debe ser argumentada y aprobada por el
encargado de la Sección de Desarrollo y el Arquitecto de Software.
7.5. BASE DE DATOS
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 18 de 41

## Pagina 19

DOCUMENTO GENERAL
Una base de datos es un sistema organizado para almacenar, gestionar y
recuperar información. Se compone de un conjunto de datos relacionados
entre sí, los cuales son estructurados de manera tal que se pueden acceder,
modificar y actualizar de manera eficiente. La base de datos es una
herramienta esencial en la mayoría de las organizaciones, ya que permite
la recopilación, almacenamiento y análisis de grandes cantidades de
información. Esto a su vez permite tomar decisiones informadas, automatizar
procesos y mejorar la eficiencia en general. Existen diferentes tipos de
bases de datos, como las relacionales, no relacionales, distribuidas y de
objetos, cada una con sus propias características y usos específicos.
• Para bases de datos relacionales se utilizará SQL Server en la última
versión estable disponible o como alternativa se puede utilizar MySql
o Postgresql.
• Para bases de datos no relacionales se utilizará Mongo DB, en la
última versión estable disponible.
7.6. APLICACIONES MÓVILES
Para desarrollar aplicaciones móviles eficientes, escalables y fáciles de
mantener, es crucial tener en cuenta algunos factores claves. Uno de ellos
es la capacidad de adaptarse a una amplia variedad de dispositivos y
plataformas, lo que permite llegar a una audiencia más amplia. Otra
característica esencial es la funcionalidad "offline", es decir, la
capacidad de la aplicación para funcionar sin conexión a Internet. Esto
garantiza que la aplicación siga siendo accesible y útil incluso en
situaciones donde no se cuenta con una conexión estable. Además, es
importante tener en cuenta la facilidad de uso, la seguridad y la
escalabilidad a medida que se diseña y desarrolla la aplicación.
Para satisfacer estos requisitos, una opción eficaz es utilizar el
desarrollo híbrido. Este enfoque combina el desarrollo nativo, que utiliza
lenguajes de programación específicos para cada plataforma (como Java para
Android o Swift para iOS), con tecnologías Web, como HTML, CSS y JS, que
se ejecutan en el navegador del dispositivo, esto permite crear aplicaciones
móviles que son fáciles de mantener y escalar, además de ser compatibles
con una amplia variedad de dispositivos y ofrecer la funcionalidad
"offline". Además, el desarrollo híbrido permite reutilizar código y
reducir el tiempo de desarrollo, lo que se traduce en un menor costo y una
mayor eficiencia. En resumen, el desarrollo híbrido es una excelente opción
para crear aplicaciones móviles robustas, escalables y fáciles de mantener
que se adapten a una variedad de dispositivos y plataformas.
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 19 de 41

## Pagina 20

DOCUMENTO GENERAL
Para el desarrollo de la aplicación, se utilizará la plataforma Ionic en
su última versión estable, acompañada de React con Next.Js o Angular.
Además, se empleará Capacitor para generar las versiones nativas de la
aplicación.
El desarrollo de la aplicación debe estar orientado a la creación de una
Progressive Web App (PWA), utilizando de manera eficiente el Service Worker
para mejorar la performance y gestionar la data mediante repositorios de
datos locales.
*Excepción: Si la aplicación móvil está orientada a un dispositivo
particular, que utilice elementos de hardware especiales que no cuenten con
alguna librería para ser utilizada con Ionic, se puede analizar la
posibilidad de desarrollar la aplicación de forma nativa, pero debe ser
justificada y aprobada por el Departamento Tecnologías de Información
(DTI).
8. SEGURIDAD
La seguridad en el desarrollo de software es un aspecto crítico y legalmente
obligatorio para las soluciones informáticas del SAG. Esta sección detalla
las prácticas de seguridad que deben implementarse durante el proceso de
desarrollo, en cumplimiento con las leyes y normativas chilenas vigentes.
Es fundamental que todos los desarrolladores, tanto internos como externos,
adhieran a estas directrices para garantizar la integridad,
confidencialidad y disponibilidad de los sistemas y datos del SAG.
8.1. MARCO LEGAL DE SEGURIDAD EN EL DESARROLLO
El desarrollo de software en el contexto del Servicio Agrícola y Ganadero
(SAG) está sujeto a un marco legal riguroso que establece los requisitos y
estándares de seguridad que deben cumplirse. Este marco legal no solo
garantiza la protección de los datos y sistemas del SAG, sino que también
asegura el cumplimiento de las normativas nacionales en materia de seguridad
informática y protección de datos personales.
El siguiente resumen presenta las principales leyes y decretos que conforman
el marco legal de seguridad en el desarrollo de software para el SAG. Cada
una de estas normativas aporta requerimientos específicos que deben ser
considerados e implementados durante todo el ciclo de vida del desarrollo
de software. Es responsabilidad de todos los desarrolladores, tanto
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 20 de 41

## Pagina 21

DOCUMENTO GENERAL
internos como externos, familiarizarse con estas regulaciones y asegurar
que sus prácticas de desarrollo cumplan con los estándares establecidos.
La adherencia a este marco legal no solo es un requisito obligatorio, sino
que también contribuye significativamente a la creación de sistemas más
seguros, confiables y resilientes. Al integrar estos requisitos legales en
nuestras prácticas de desarrollo, fortalecemos la posición del SAG en
términos de seguridad informática y protección de datos.
8.1.1. LEY 19.628 SOBRE PROTECCIÓN DE LA VIDA PRIVADA
Implica: Implementar medidas de seguridad para proteger datos personales
en todas las etapas del desarrollo, incluyendo encriptación, control de
acceso y gestión segura de datos.
8.1.2. DECRETO SUPREMO N° 83 DE 2004
Exige: Implementar medidas de seguridad y confidencialidad en el manejo
de documentos electrónicos durante el desarrollo de sistemas.
8.1.3. LEY 21.180 SOBRE TRANSFORMACIÓN DIGITAL DEL ESTADO
Requiere: Digitalización de los servicios del Estado, garantizando
accesibilidad, interoperabilidad entre sistemas y seguridad de la
información.
8.1.4. NORMA NCH-ISO 27001
Implica: Adoptar un enfoque sistemático para la seguridad de la
información en todo el ciclo de desarrollo del software.
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 21 de 41

## Pagina 22

DOCUMENTO GENERAL
8.1.5. LEY 19.799 SOBRE DOCUMENTOS ELECTRÓNICOS, FIRMA
ELECTRÓNICA Y SERVICIOS DE CERTIFICACIÓN
Requiere: Implementar mecanismos seguros para la firma electrónica y la
validación de certificados en aplicaciones que los utilicen.
8.1.6. DECRETO 181 DE 2002
Exige: Cumplir con las especificaciones técnicas para el manejo seguro
de documentos electrónicos en el desarrollo de software.
8.1.7. LEY 21.459 DE 2022
Implica: Desarrollar sistemas con medidas de seguridad actualizadas
para prevenir nuevas formas de delitos informáticos.
8.2. PRÁCTICAS DE SEGURIDAD EN EL DESARROLLO
La implementación de prácticas de seguridad robustas durante el proceso de
desarrollo de software es fundamental para garantizar la integridad,
confidencialidad y disponibilidad de los sistemas y datos del Servicio
Agrícola y Ganadero (SAG). Estas prácticas no solo son esenciales para
cumplir con el marco legal establecido, sino que también son cruciales para
proteger la información sensible y mantener la confianza de los usuarios y
partes interesadas.
En esta sección, se detallan las prácticas de seguridad que deben ser
integradas en todas las etapas del ciclo de desarrollo de software. Estas
prácticas abarcan desde la validación de entrada y la codificación segura
hasta la gestión de dependencias y la realización de pruebas de seguridad.
Cada práctica está diseñada para abordar amenazas específicas y
vulnerabilidades comunes en el desarrollo de software.
Es importante destacar que estas prácticas no son estáticas, deben
evolucionar constantemente para hacer frente a las nuevas amenazas y
vulnerabilidades que surgen en el panorama de la ciberseguridad. Por lo
tanto, se espera que los desarrolladores se mantengan actualizados sobre
las últimas tendencias y mejores prácticas en seguridad de software.
La implementación consistente de estas prácticas de seguridad no solo ayuda
a cumplir con las obligaciones legales, sino que también contribuye
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 22 de 41

## Pagina 23

DOCUMENTO GENERAL
significativamente a la construcción de sistemas más resilientes y
confiables. Cada desarrollador tiene la responsabilidad de incorporar estas
prácticas en su trabajo diario, asegurando que la seguridad sea una
consideración primordial en cada línea de código escrita.
A continuación, se detallan las prácticas específicas de seguridad que
deben ser adoptadas en el desarrollo de software para el SAG, junto con su
relación con el marco legal correspondiente.
8.2.1 VALIDACIÓN DE ENTRADA
• Implementar validación estricta de todas las entradas de usuario.
• Utilizar listas blancas para validar datos cuando sea posible.
• Sanear todas las entradas para prevenir ataques de inyección.
(Relacionado con: Ley 20.009 de Delitos Informáticos)
8.2.2 CODIFICACIÓN SEGURA
• Utilizar funciones seguras y actualizadas para operaciones críticas
(p.ej., criptografía, manejo de sesiones).
• Evitar el uso de funciones deprecadas o conocidas por ser inseguras.
• Implementar el principio de menor privilegio en el diseño de funciones
y módulos. (Relacionado con: Norma NCh-ISO 27001)
8.2.3 MANEJO DE DATOS SENSIBLES
• Utilizar algoritmos de hash seguros (como bcrypt) para almacenar
contraseñas.
• Implementar enmascaramiento de datos sensibles en logs y salidas de
depuración.
• Utilizar encriptación para datos sensibles, tanto en reposo como en
tránsito. (Relacionado con: Ley 19.628 sobre Protección de la Vida
Privada)
8.2.4 GESTIÓN DE SESIONES
• Implementar generación segura de tokens de sesión.
• Asegurar la invalidación adecuada de sesiones al cerrar sesión o por
inactividad o por cerrar navegador/pestañas.
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 23 de 41

## Pagina 24

DOCUMENTO GENERAL
• La duración de la sesión será de 15 minutos, salvo excepciones
validadas por SAG.
• Al pasar los 15 minutos, deberá aparecer una alerta indicando si
desea permanecer logeado en el sitio, si luego de 3 minutos no hay
respuesta la sesión se cerrará.
• Utilizar almacenamiento seguro para datos de sesión. (Relacionado
con: Decreto Supremo N° 83 de 2004)
8.2.5 PREVENCIÓN DE VULNERABILIDADES COMUNES
• Implementar protecciones contra ataques XSS (Cross-Site Scripting).
• Utilizar consultas parametrizadas para prevenir inyección SQL.
• Implementar tokens anti-CSRF en formularios y peticiones AJAX.
(Relacionado con: Ley 21.459 de 2022)
8.2.6 GESTIÓN DE DEPENDENCIAS
• Utilizar herramientas de análisis de dependencias en el proceso de
desarrollo.
• Mantener un registro de las versiones de las dependencias utilizadas.
• Actualizar regularmente las dependencias a versiones seguras.
(Relacionado con: Norma NCh-ISO 27001)
8.2.7 MANEJO DE ERRORES Y EXCEPCIONES
• Implementar manejo de errores que no revele información sensible.
• Asegurar que los mensajes de error para el usuario final no incluyan
detalles técnicos.
• Registrar errores de manera segura, sin incluir datos sensibles en
los logs. (Relacionado con: Ley 19.628 sobre Protección de la Vida
Privada).
8.2.8 CODIFICACIÓN DEFENSIVA
• Implementar comprobaciones de límites en arrays y buffers.
• Utilizar tipos de datos seguros y realizar conversiones de tipo de
manera explícita.
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 24 de 41

## Pagina 25

DOCUMENTO GENERAL
• Implementar verificaciones de nulidad para prevenir excepciones no
controladas. (Relacionado con: Ley 20.009 de Delitos Informáticos)
8.2.9 SEGURIDAD EN APIS
• Implementar autenticación y autorización robusta en todas las APIs.
• Utilizar rate limiting para prevenir abusos.
• Validar y sanear todos los parámetros de entrada en endpoints de API.
(Relacionado con: Ley 19.799 sobre Documentos Electrónicos, Firma
Electrónica y Servicios de Certificación)
8.2.10 PRUEBAS DE SEGURIDAD EN EL DESARROLLO
• Integrar pruebas de seguridad unitarias en el proceso de desarrollo.
• Implementar análisis estático de código como parte del pipeline de
CI/CD.
• Realizar revisiones de código enfocadas en seguridad. (Relacionado
con: Norma NCh-ISO 27001)
8.2.11 DOCUMENTACIÓN DE SEGURIDAD
• Mantener documentación actualizada sobre las decisiones de seguridad
en el diseño.
• Documentar claramente los procesos de manejo de datos sensibles en
el código.
• Incluir consideraciones de seguridad en los comentarios del código
cuando sea relevante. (Relacionado con: Decreto 181 de 2002)
Recordar que estas prácticas deben ser aplicadas de manera consistente en
todo el proceso de desarrollo. La seguridad en el desarrollo es un esfuerzo
continuo que requiere atención constante y actualización de conocimientos
a medida que evolucionan las amenazas y las mejores prácticas.
8.3. CONSIDERACIONES DE SEGURIDAD ESPECÍFICAS PARA SISTEMAS CON
INTELIGENCIA ARTIFICIAL
Además de las prácticas de seguridad generales descritas en esta sección,
los sistemas que incorporen Inteligencia Artificial (IA) requieren
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 25 de 41

## Pagina 26

DOCUMENTO GENERAL
consideraciones de seguridad adicionales debido a las características
propias de esta tecnología.
8.3.1. SEGURIDAD DE LOS MODELOS DE IA
• Protección contra ataques adversarios: Se deberán implementar
medidas para proteger los modelos de IA contra ataques adversarios,
que buscan engañar al modelo con entradas maliciosas. Esto puede
incluir técnicas de "robustez adversarial" y validación rigurosa de
entradas.
• Integridad del modelo desplegado: Se deben establecer mecanismos
para asegurar la integridad del modelo de IA una vez desplegado en
producción, previniendo modificaciones no autorizadas o la
sustitución por modelos comprometidos.
• Seguridad en el Almacenamiento de Modelos: Los modelos de IA deben
almacenarse de forma segura, utilizando cifrado y controles de
acceso adecuados, para evitar su robo o manipulación.
8.3.2. SEGURIDAD DE LOS DATOS DE ENTRENAMIENTO
• Privacidad de los Datos de Entrenamiento: Los datos utilizados para
entrenar modelos de IA, especialmente si contienen información
personal, deben ser tratados con la máxima privacidad y seguridad,
cumpliendo con la normativa vigente.
• Integridad de los Datos de Entrenamiento: Se deben tomar medidas
para asegurar la integridad de los datos de entrenamiento,
previniendo la introducción de datos maliciosos o corruptos que
puedan sesgar o comprometer el modelo.
• Acceso Controlado a Datos de Entrenamiento: El acceso a los datos
de entrenamiento debe ser estrictamente controlado y limitado a
personal autorizado.
8.3.3. VULNERABILIDADES DE DEPENDENCIAS DE IA
• Gestión de Vulnerabilidades en Librerías de IA: Se deberá realizar
una gestión activa de vulnerabilidades en las librerías y
frameworks de IA de código abierto que se utilicen (TensorFlow,
PyTorch, etc.), aplicando parches de seguridad y actualizaciones de
forma oportuna.
• Análisis de Seguridad de Dependencias: Se recomienda realizar
análisis de seguridad de las dependencias de software utilizadas en
los proyectos de IA, identificando y mitigando posibles riesgos.
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 26 de 41

## Pagina 27

DOCUMENTO GENERAL
8.3.4. MONITORIZACIÓN DE SEGURIDAD ESPECÍFICA PARA IA
• Detección de Ataques Adversarios en Tiempo Real: En aplicaciones
críticas, se deberá implementar monitorización en tiempo real para
detectar posibles ataques adversarios contra los modelos de IA.
• Alerta Temprana de Anomalías: Se deberán establecer sistemas de
alerta temprana para detectar comportamientos anómalos de los
modelos de IA en producción, que puedan indicar problemas de
seguridad o rendimiento.
9. AMBIENTES
Un ambiente de sistemas informáticos es un conjunto de componentes de
hardware y software que se utilizan para ejecutar aplicaciones y servicios
informáticos. Estos componentes incluyen servidores, computadoras,
dispositivos de almacenamiento, dispositivos de red y sistemas operativos.
Un ambiente de sistemas informáticos también incluye las herramientas y
aplicaciones utilizadas para gestionar y monitorear el rendimiento del
sistema, así como para asegurar la seguridad y la disponibilidad de los
servicios.
Para nuevos desarrollos, se debe contemplar el despliegue automático en
cada uno de los ambientes configurando la implementación continua en Azure
DevOps.
Para cualquier desarrollo, ya sea nuevo o antiguo, deben existir, durante
el periodo en que existan actividades, los siguientes ambientes:
• Ambiente de Desarrollo
• Ambiente de QA
• Ambiente de TEST
• Ambiente de Producción
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 27 de 41

## Pagina 28

DOCUMENTO GENERAL
10. ETAPAS DEL DESARROLLO
Para asegurar el éxito del desarrollo de una solución informática, es
importante seguir un proceso estructurado que cumpla con el Instructivo
I-TIC-DMS-TI-001-versión 04, Gestión de Proyectos de Desarrollo de
Sistemas, aprobado por Resolución Exenta N°7864/2023.
10.1. DEFINICIÓN DE LAS HISTORIAS DE USUARIO
En esta etapa, generaremos las historias de usuario (HU) en Azure DevOps.
Las historias de usuario son una herramienta clave en el desarrollo de
software, ya que nos permiten entender las necesidades y expectativas de
los usuarios finales. Cada historia de usuario estará vinculada a una
característica y éstas a su vez estarán relacionadas con una épica. Por
ejemplo, una historia de usuario puede ser 'Permitir a los usuarios cambiar
su contraseña' y estar vinculada a la característica 'Gestión de cuentas
de usuario', la cual a su vez forma parte de la épica 'Mejora de la seguridad
del sistema'.
Las HU deben ser redactadas por los usuarios de negocio representados por
una persona que tenga el conocimiento de la necesidad real de las personas
que harán uso de lo que se construirá. Este perfil es conocido como el
dueño del producto.
Las historias de usuario deben contar con la aprobación del usuario líder
de negocio a través de la misma plataforma donde se generan, y posterior a
ello deben ser revisadas y validadas por el profesional de SQA de DTI. Una
vez ocurra todo lo anterior, la historia se bloqueará para impedir que sea
modificada una vez comienza el desarrollo. Todo lo anterior tiene como
objetivo, gestionar de forma adecuada los controles de cambios que suelen
aparecer en la etapa de revisión de la solución informática.
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 28 de 41

## Pagina 29

DOCUMENTO GENERAL
10.2. COMIENZO DEL DESARROLLO
Con las HU previamente validadas por la unidad usuaria y SQA, se deben
indicar las tareas necesarias para completarla con sus respectivas horas
de esfuerzo. Lo anterior permitirá conocer cuánto es el esfuerzo necesario
para finalizarla.
En conjunto con la unidad usuaria y los coordinadores se debe definir la
duración del sprint, la cual no puede superar las 4 semanas y debe contar,
dentro de lo posible, con un entregable que pueda ser implementado en
producción. Existen casos, especialmente en los nuevos proyectos que esto
no es posible, por lo tanto, se debe identificar con cuáles historias se
completará el primer entregable funcional y comenzar a desarrollar esas,
para obtener lo más pronto posible un producto funcional.
10.3. CERTIFICACIÓN DE CALIDAD (SQA)
Cuando la HU ya fue desarrollada completamente, se debe implementar en el
ambiente de QA para que pueda ser validado por SQA.
El mecanismo para enviar a revisión una funcionalidad, es a través de un
correo electrónico que se envía al profesional a cargo de la certificación
de SQA, con todos los antecedentes necesarios para la revisión. Esta acción
corresponde a una gestión que se realiza internamente, y tiene como objetivo
iniciar la revisión y certificación de una o varias HU.
En esta etapa se debe identificar el commit del repositorio que será
probado, y el procedimiento tanto para desarrollos internos y externos será
el siguiente:
I. Clonar el repositorio y dejar los archivos en el commit
especificado.
II. Publicar la solución desde ese commit.
III. Actualizar al ambiente con la publicación.
Además de lo anterior, se debe indicar en una WIKI los pasos necesarios
para implementarlo, considerando configuraciones, dependencias, etc.
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 29 de 41

## Pagina 30

DOCUMENTO GENERAL
Está prohibida la actualización del ambiente QA desde el aplicativo
publicado en otros ambientes, ya que eso no garantiza que lo que se está
probando es el código versionado.
10.4. APROBACIÓN DE SEGURIDAD
La solución informática debe pasar por una revisión de seguridad, en la
cual se hará una revisión utilizando herramientas especializadas.
Esta aprobación se debe hacer contra un commit específico que debe ser
indicado por la empresa externa, o el desarrollador en caso de ser interno.
10.5. APROBACIÓN DE USUARIOS
Al momento de ser aprobada la solución por SQA, debe ser enviada a revisión
y aprobación de la unidad usuaria. Por lo general, esto se realiza por
correo.
La unidad usuaria debe aprobar la HU a través de la plataforma Azure DevOps.
10.6. TRASPASO A LA SECCIÓN DE SOPORTE Y DESPLIEGUE DE SOLUCIONES
Una vez se cuente con todas las aprobaciones, debe ejecutarse una reunión
con la Sección de Soporte y Despliegue de Soluciones, en la cual se
explicará el desarrollo ejecutado y se indicará la ubicación donde se
encuentra el código fuente, el contacto de las contrapartes usuarias y todo
lo necesario para que puedan corregir los errores que aparezcan al momento
de utilizar la aplicación o solución informática.
Este traspaso se puede dar con una sola HU o varias de éstas, dependerá de
la naturaleza del proyecto.
La información del traspaso debe ser indicada en la WIKI del producto.
10.7. PASO A PRODUCCIÓN
Una vez realizado todo lo anterior, se debe realizar el paso al ambiente
productivo para la explotación de la solución informática. En caso de ser
un desarrollo realizado por un proveedor externo, se debe enviar un
documento detallado del paso a paso para actualizar los ambientes.
La información del paso debe ser indicada en la WIKI del producto.
Todo paso a producción debe ser obligatoriamente desde la rama “master” del
repositorio.
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 30 de 41

## Pagina 31

DOCUMENTO GENERAL
En caso de que la Sección de Soporte y Despliegue de Soluciones requiera
apoyo en el paso a producción, previa coordinación el profesional que
realizó el desarrollo deberá estar en el paso para resolver dudas o
imprevisto que ocurriesen.
11. NORMATIVA DE DESARROLLO
Cualquier desarrollo realizado, debe obligatoriamente contar con los
siguientes puntos:
11.1. REUNIÓN DE DEFINICIÓN TECNOLÓGICA Y DE ARQUITECTURA
Es necesario programar una reunión técnica para definir la tecnología y la
arquitectura de una solución de desarrollo de software. El objetivo de esta
reunión es discutir y determinar los componentes técnicos necesarios para
llevar a cabo el proyecto de manera eficiente y efectiva.
En esta reunión se discutirá y se elegirá la tecnología adecuada para el
proyecto, incluyendo lenguajes de programación, herramientas de desarrollo,
plataformas y Frameworks. También se discutirá y se definirá la arquitectura
de la solución, incluyendo el diseño de la base de datos, la estructura de
la aplicación y la integración con sistemas externos. Para esto se debe
tener claro que funcionalidades debe tener la aplicación y generar un
diagrama donde se identifiquen.
Es importante tener en cuenta que esta reunión es crucial para el éxito del
proyecto, ya que las decisiones tomadas en ella tendrán un impacto
significativo en el desarrollo y el mantenimiento de la solución. Por lo
tanto, es esencial que todos los miembros del equipo estén presentes en la
reunión.
Si ocurriese un cambio de requerimientos que afecte a funcionalidades
conversadas en esta instancia, deben ser abordadas y validadas nuevamente
en una reunión.
De esta reunión debe generarse un acta y ser validada por todos los actores,
ya que al momento de revisar y validar la solución se revisará que cumpla
con lo acordado.
11.2. DEFINICIÓN DE PATRÓN DE DISEÑO
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 31 de 41

## Pagina 32

DOCUMENTO GENERAL
Para el desarrollo de Back-End y APIs, se debe definir un patrón de diseño
que este bien documentado.
Los patrones disponibles son:
• Patrón de diseño de fábrica: Este patrón se utiliza para crear
objetos sin exponer los detalles de su implementación.
• Patrón de diseño de observador: Este patrón permite que un objeto
reciba notificaciones cuando ocurren cambios en otro objeto.
• Patrón de diseño de singleton: Este patrón garantiza que solo
exista una instancia de una clase en todo momento.
• Patrón de diseño de adaptador: Este patrón permite que dos clases
incompatible trabajen juntas a través de una interfaz común.
• Patrón de diseño de decorador: Este patrón permite añadir
comportamientos adicionales a un objeto dinámicamente.
Es importante tener en cuenta que, en el desarrollo de software, es
necesario considerar y discutir el uso de cualquier patrón de diseño, ya
sea uno mencionado previamente o uno que no esté incluido en la lista. Para
ello, es necesario consultar con el responsable de la Sección de Desarrollo
y con el Arquitecto de Software. Esto garantiza que se tomen en cuenta
todos los factores relevantes y se elijan los patrones más adecuados para
cada proyecto específico.
11.3. GESTIÓN DE LOGGING
El logging es un aspecto fundamental en el desarrollo de software que
permite registrar información sobre la ejecución de un programa. Este
registro puede ser extremadamente útil para la resolución de problemas, el
monitoreo del rendimiento y el mantenimiento de un registro detallado sobre
el comportamiento del software.
El log debe registrar eventos tantos de errores, advertencias y de
información del uso del software y de las acciones de los usuarios.
Se deben utilizar librerías de logging y no implementaciones a medida, y
dichas librerías deben estar documentadas y no tener licencias. Algunas
librerías para utilizar serían las siguientes:
• .NET: NLog, log4net
• .NET Core: NLog, Microsoft.Extensions.Logging
• Node.js: Winston, Bunyan, Morgan
• Python: Logging, Logbook, Structlog
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 32 de 41

## Pagina 33

DOCUMENTO GENERAL
En conclusión, el logging es una herramienta esencial en el desarrollo de
software que debe ser utilizada de manera activa. Al registrar información
relevante, se obtiene un conocimiento valioso sobre el comportamiento del
software que puede ayudar a resolver problemas de manera más eficiente y a
mejorar el rendimiento general.
11.4. MANEJO DE EXCEPCIONES
El manejo de excepciones es una parte crucial del desarrollo de software.
Las excepciones son eventos inesperados que ocurren en tiempo de ejecución
y pueden interrumpir el flujo normal de una aplicación. Por lo tanto, es
importante tener un plan de manejo de excepciones en su lugar para
garantizar que su aplicación sea robusta y confiable.
Para excepciones propias del software en construcción, se deben crear nuevos
tipos y no utilizar la generalidad.
11.5. AUDITORÍA
Es necesario que el sistema cuente con registros para auditorias en etapas
críticas. Es decir, en funcionalidades donde se crearán y actualizarán
datos sensibles para el negocio, se debe contar con un mecanismo que
registre claramente quién lo ejecutó, cuándo lo ejecutó y que éste registro
no pueda ser eliminado o actualizado por la aplicación. Este tipo de
registros deben ser en forma de bitácora.
11.6. MECANISMO DE AUTENTICACIÓN
El mecanismo de autenticación es un componente crítico para garantizar la
seguridad e identidad de los usuarios que acceden a las soluciones
informáticas del SAG. Estos mecanismos deben cumplir con la Norma Técnica
de Autenticación vigente establecida por la División de Gobierno Digital.
11.6.1. MECANISMOS DE AUTENTICACIÓN AUTORIZADOS
Los mecanismos de autenticación actualmente autorizados según la Norma
Técnica de Autenticación son:
• Clave Única: Mecanismo oficial de autenticación administrado por el
Ministerio Secretaría General de la Presidencia a través de su
División de Gobierno Digital, de uso exclusivo para personas
naturales. Está basado en el estándar OpenID Connect, con un factor
de autenticación consistente en una contraseña creada y
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 33 de 41

## Pagina 34

DOCUMENTO GENERAL
administrada por la persona, vinculada a su rol único nacional
(RUN).
• Clave Tributaria: Mecanismo oficial de autenticación, de uso
exclusivo para personas jurídicas o entidades o agrupaciones sin
personalidad jurídica que actúen en su calidad de agrupación. Su
factor de autenticación consiste en una contraseña entregada por el
Servicio de Impuestos Internos a los(as) contribuyentes.
Estos mecanismos deben implementarse en cada desarrollo de software a
través de la integración con el SSO (Single Sign On), que a su vez se
integra con las plataformas electrónicas que proveen estos mecanismos. La
implementación debe cumplir con los protocolos de comunicación indicados
en la Norma Técnica de Autenticación.
Para casos específicos donde sea necesario implementar un mecanismo de
autenticación para personas sin RUN (por ejemplo, menores de 14 años y
extranjeros u otro), se pueden utilizar mecanismos alternativos, siempre
que cumplan con los requisitos técnicos establecidos en la Norma Técnica
de Autenticación y que sean previamente validados por DTI.
11.6.2. REGISTRO DE TRAZABILIDAD DE ACCESOS
Se debe implementar y mantener un registro de accesos para la
trazabilidad de las autenticaciones efectuadas por usuarios en las
plataformas electrónicas. Este registro debe contar con medidas técnicas
y procedimentales, tanto lógicas como físicas, que resguarden su
disponibilidad e integridad.
Para cada acceso autenticado en el sistema, deben almacenarse al menos
los siguientes datos:
• Identificador del usuario que accede a través del Mecanismo de
Autenticación Autorizado (RUT, RUN, Nº Pasaporte, entre otros)
• Fecha y hora en formato universal del acceso (UTC)
11.6.3. ALMACENAMIENTO SEGURO DE DATOS DE IDENTIFICACIÓN
• Los datos de identificación del usuario asociados a los Factores de
Autenticación deben almacenarse de manera cifrada, mediante
algoritmos robustos como Bcrypt, PBKDF2, SHA-3, Argon2 o
equivalentes de seguridad superior.
• La transmisión de datos durante el proceso de autenticación debe
realizarse utilizando protocolos de comunicación cifrados, como
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 34 de 41

## Pagina 35

DOCUMENTO GENERAL
TLSv1.2 o superiores, para minimizar el riesgo de interceptación de
los factores intercambiados durante el proceso.
• Para prevenir accesos no autorizados, se deben implementar
mecanismos de protección como:
• Sistemas tipo CAPTCHA o equivalentes
• Limitación del número máximo de intentos fallidos de
autenticación (3 intentos)
• Establecimiento de bloqueo temporal tras alcanzar dicho límite
• Procedimiento definido de desbloqueo que debe ser documentado en
la Wiki del proyecto
11.7. DOCUMENTACIÓN
El desarrollo debe contar con documentación técnica, esto para poder dar
continuidad por otros equipos. La documentación, al menos, debe contar con
lo siguiente:
• Diagrama donde se identifiquen los componentes del aplicativo y
una explicación de cada uno.
• Diagrama de comunicación y explicación.
• Diagrama de integración con otros sistemas y explicación. (en caso
de que existan integraciones).
Esta documentación debe quedar en la wiki del proyecto asignado en Azure
Devops.
11.8. BUENAS PRÁCTICAS DE CODIFICACIÓN
Para garantizar que el código sea de buena calidad, se deben respetar los
siguientes puntos al momento de desarrollar.
• Nomenclatura: Todas las variables, métodos y clases deben tener
nombres descriptivos y significativos. La nomenclatura debe ser
coherente y fácil de entender para todos los desarrolladores del
equipo.
• Comentarios: El código debe estar debidamente comentado para
proporcionar información adicional sobre la intención y el
funcionamiento del código. Los comentarios deben ser claros, concisos
y actualizados regularmente.
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 35 de 41

## Pagina 36

DOCUMENTO GENERAL
• Simplicidad: El código debe ser lo más simple y eficiente posible.
Debe evitarse el uso de soluciones elaboradas o complejas que puedan
aumentar la complejidad y dificultad de mantenimiento del código.
• Mantenibilidad: El código debe ser fácil de mantener y mejorar. Debe
evitarse el uso de soluciones "trucos" o "golpes de ingenio" que
puedan dificultar el mantenimiento y mejora del código en el futuro.
• Pruebas: El código debe estar debidamente probado antes de su
liberación. Las pruebas deben incluir pruebas unitarias, pruebas
integradas y pruebas de aceptación.
• Estándares: El código debe cumplir con los estándares y convenciones
aceptadas del lenguaje de programación y de la industria.
• Colaboración: El código debe ser fácilmente compartido y
colaborativo. Debe evitarse el uso de soluciones exclusivas que
dificulten la colaboración con otros desarrolladores.
Estas buenas prácticas de desarrollo de software deben ser seguidas por
todos los desarrolladores tanto internos como externos para garantizar
la calidad y la consistencia del código. Además, estas buenas prácticas
de codificación deben ser revisadas regularmente para garantizar que
siguen siendo relevantes y efectivas para el desarrollo de software.
11.9. Normativa para el Uso de Inteligencia Artificial en el Desarrollo
de Soluciones
Dada la creciente relevancia y potencial de la Inteligencia Artificial
(IA), esta sección establece normas específicas para su uso en el desarrollo
de soluciones informáticas del SAG. El objetivo es asegurar que la IA se
implemente de manera ética, segura, transparente y responsable, maximizando
sus beneficios y minimizando los riesgos.
La implementación de la IA, debe estar bien definida dentro de la
tecnologías a utilizara y de la arquitectura que debe ser validada por DTI.
11.9.1. PRINCIPIOS GENERALES
• Enfoque Centrado en el Humano: El uso de la IA debe estar siempre al
servicio de las personas, mejorando su trabajo y experiencia, y no
reemplazándolas innecesariamente.
• Transparencia y Explicabilidad: Se priorizarán modelos de IA que
permitan entender y justificar sus decisiones. Cuando se utilicen
modelos complejos ("caja negra"), se deberán implementar mecanismos
para ofrecer explicaciones comprensibles de su comportamiento.
• Privacidad y Seguridad de los Datos: El manejo de datos para modelos
de IA deberá cumplir estrictamente con la normativa vigente de
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 36 de 41

## Pagina 37

DOCUMENTO GENERAL
protección de datos personales (Ley 19.628 y otras aplicables) y las
políticas de seguridad del SAG.
• Equidad y No Discriminación: Se deberán tomar medidas para detectar
y mitigar sesgos en los modelos de IA, asegurando que sus resultados
sean justos y equitativos para todos los usuarios.
• Responsabilidad y Gobernanza: Se definirá claramente la
responsabilidad sobre el desarrollo, despliegue y mantenimiento de
los sistemas de IA, estableciendo procesos de aprobación y monitoreo
continuo.
11.9.2. USO DE CHATBOTS
• Claridad del propósito: El propósito y las capacidades del chatbot
deben ser claramente comunicados al usuario desde el inicio de la
interacción. Debe ser evidente que el usuario está interactuando
con un sistema automatizado y no con un humano.
• Limitaciones definidas: Las limitaciones del chatbot deben ser
explicitadas. Debe ser capaz de derivar la conversación a un
agente humano cuando supere sus capacidades o cuando el usuario lo
solicite.
• Manejo de información sensible: Se deben implementar medidas
robustas para proteger la información sensible que pueda ser
compartida con el chatbot, incluyendo el cifrado de las
conversaciones y el cumplimiento de las políticas de privacidad.
• Registro de auditoría de conversaciones: Las conversaciones con el
chatbot deberán ser registradas (respetando la privacidad del
usuario) para fines de auditoría, mejora del servicio y detección
de posibles malos usos
11.9.3. INTEGRACIÓN DE MODELOS DE IA DENTRO DE APLICACIONES (IA
INTERNA)
• Casos de uso justificados: La integración de modelos de IA dentro
de las aplicaciones debe estar justificada por un caso de uso claro
y un beneficio tangible para el SAG o sus usuarios.
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 37 de 41

## Pagina 38

DOCUMENTO GENERAL
• Validación y pruebas rigurosas: Los modelos de IA internos deben
ser sometidos a un proceso de validación y pruebas rigurosas,
incluyendo pruebas de rendimiento, precisión, robustez, equidad y
seguridad.
• Monitoreo del rendimiento en producción: Se deberá implementar un
sistema de monitoreo continuo del rendimiento de los modelos de IA
en producción, detectando posibles degradaciones o comportamientos
anómalos.
• Plan de contingencia: Se deberá definir un plan de contingencia
para los casos en que el modelo de IA falle o produzca resultados
incorrectos, asegurando que la aplicación pueda seguir funcionando
de manera segura y efectiva.
• Explicabilidad (cuando sea aplicable): Según el caso de uso y el
tipo de modelo, se deberá buscar la explicabilidad de las
decisiones tomadas por el modelo de IA integrado, facilitando la
comprensión y la confianza por parte del usuario.
11.9.4. USO DE IA PARA DESARROLLAR EFICIENTEMENTE
• Priorizar confidencialidad: Se prohíbe estrictamente el envío de
código fuente propietario, datos sensibles o secretos del SAG a
herramientas de IA públicas o no aprobadas. Utilizar solo
herramientas verificadas por DTI/Seguridad.
• Validación humana obligatoria: El desarrollador es el único
responsable del código. Toda sugerencia de IA debe ser revisada
críticamente, comprendida y validada antes de su incorporación al
proyecto.
• Revisión de seguridad: El código generado o asistido por IA debe ser
analizado rigurosamente para detectar posibles vulnerabilidades y
cumplir con todas las prácticas de codificación segura definidas en
esta Guía.
• Uso como asistencia: Emplear la IA como herramienta de apoyo para
tareas como generación de código repetitivo, depuración o
documentación inicial, no como sustituto del análisis y diseño
experto del desarrollador.
• Responsabilidad sobre el resultado: La eficiencia obtenida mediante
IA no debe comprometer la seguridad, calidad, ni mantenibilidad del
software. El desarrollador debe asegurar que el resultado final
cumpla todos los estándares SAG.
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 38 de 41

## Pagina 39

DOCUMENTO GENERAL
11.9.5. CONSIDERACIONES SOBRE IA
• Revisión periódica: Esta normativa será revisada y actualizada
periódicamente para reflejar los avances tecnológicos y las mejores
prácticas en el campo de la Inteligencia Artificial, así como los
cambios en la legislación y las necesidades del SAG.
• Herramientas y frameworks seguros: Se priorizará el uso de
herramientas y frameworks de desarrollo de IA que cuenten con buenas
prácticas de seguridad y privacidad incorporadas.
• Documentación específica de IA: La documentación de las soluciones
que incorporen IA deberá incluir información específica sobre los
modelos utilizados, su funcionamiento, sus limitaciones, los datos
utilizados para su entrenamiento y las medidas de seguridad
implementadas.
12. GARANTÍA
La garantía para proyectos externos es definida por Mercado Público.
La garantía de los desarrollos internos es de 3 meses, si se requiere un
tiempo mayor, debe ser conversado.
12.1. ACTIVACIÓN DE GARANTÍA
Una vez que el desarrollo se encuentre en producción, la garantía se puede
activar siempre relacionado solamente a la mejora o módulos actualizados.
Cuando un ticket ingresa a la mesa, se debe realizar un análisis del
problema, una vez discriminado y evidenciado que el error reportado
corresponde a lo implementado en producción, se debe enviar a la Sección
de Coordinación y desde allí se gestiona la ejecución de la corrección.
Es importante recalcar que desde desarrollo no se debe hacer análisis en
los ambientes productivos y esta actividad la debe realizar la Sección de
Soporte y Despliegue de Sistemas.
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 39 de 41

## Pagina 40

DOCUMENTO GENERAL
13. CONSIDERACIONES
Independiente de lo descrito en esta guía, todo nuevo desarrollo, debe
contar con un análisis de factibilidad y de estructura, considerando todos
los factores, tales como el área de negocio, la cantidad de procesamiento,
personas involucradas, impacto al SAG, etc.
Esta guía puede contar con nuevas versiones, por lo tanto, se pide validar
que tengan la versión final de la misma.
Cada desarrollo será evaluado y validado utilizando un CheckList que refleje
los puntos más relevantes de esta guía.
Ejemplo:
14. LINKS ÚTILES
Explicación Git Flow. Existe más información en otros sitios.
Herramienta Azure DevOps
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 40 de 41

## Pagina 41

DOCUMENTO GENERAL
D-XXX-XXX-XX-00?-versión 0 Entrada en vigencia: xx-xx-202? Pág. 41 de 41
