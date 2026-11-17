---
rol: sustancial
tipo: pdf-texto
origen: DOCUMENTO_DE_ALCANCE_Y_ESPECIFICACION_DE_REQUERIMIENTOS_DEL_SISTEMA_DE_AGENDAMIENTO_Y_GESTIÓN_DE_RETIRO_DE_MEDICAMENTOS__1_.pdf
---
## Pagina 1

Versión: 1.0
Fecha Elaboración: Septiembre 2026
Unidad de Informática DOCUEMNTO DE ALCANCE Y ESPECIFICACION DE Vigencia: Septiembre 2026
REQUERIMIENTOS DEL SISTEMA DE AGENDAMIENTO Y GESTIÓN
DE RETIRO DE MEDICAMENTOS Página : 1 de 12
DOCUMENTO DE ALCANCE Y ESPECIFICACION DE
REQUERIMIENTOS DEL SISTEMA DE AGENDAMIENTO Y
GESTIÓN DE RETIRO DE MEDICAMENTOS
Elaborado por: Revisado por Aprobado por:
Marcos Cifuentes Salazar Luis Arias Rojas Luis Arias Rojas
Programador de Unidad de Jefe Unidad de Informática Jefe Unidad de Informática
Informática
Elaboración: Septiembre 2026 Revisión :Septiembre 2026 Aprobación: Septiembre 2026

## Pagina 2

Versión: 1.0
Fecha Elaboración: Septiembre 2026
Unidad de Informática DOCUEMNTO DE ALCANCE Y ESPECIFICACION DE Vigencia: Septiembre 2026
REQUERIMIENTOS DEL SISTEMA DE AGENDAMIENTO Y GESTIÓN
DE RETIRO DE MEDICAMENTOS Página : 2 de 12
Contenido
1. Introducción ........................................................................................................................................ 3
2. Objetivos. ............................................................................................................................................ 3
3. Alcance. ............................................................................................................................................... 4
4. Usuarios del Sistema ........................................................................................................................... 4
5. Historias de Usuario ............................................................................................................................ 4
6. Requerimientos Funcionales: .............................................................................................................. 9
7. Maquetas del Prototipo .................................................................................................................... 11

## Pagina 3

Versión: 1.0
Fecha Elaboración: Septiembre 2026
Unidad de Informática DOCUEMNTO DE ALCANCE Y ESPECIFICACION DE Vigencia: Septiembre 2026
REQUERIMIENTOS DEL SISTEMA DE AGENDAMIENTO Y GESTIÓN
DE RETIRO DE MEDICAMENTOS Página : 3 de 12
1. Introducción
El Instituto Nacional de Geriatría Presidente Eduardo Frei Montalva (INGER), en el marco de la
modernización de los procesos asistenciales y de la consolidación de las atenciones remotas institucionales,
se requiere implementar una herramienta tecnológica para la programación y entrega de fármacos
prescritos telemáticamente.
Actualmente, las recetas médicas generadas en el sistema hospitalario central son derivadas a la Unidad de
Farmacia para su preparación. Al no existir una citación horaria estructurada para los pacientes, se produce
una afluencia imprevista y picos de aglomeración en las áreas ambulatorias. La preparación y validación en
el momento de la llegada del paciente al mesón incrementa los tiempos de permanencia, afectando la
oportunidad de la atención y la comodidad de personas con problemas de salud de alta sensibilidad.
La plataforma busca ordenar la demanda en ventanilla mediante el agendamiento autónomo y diferido por
parte del paciente, permitiendo a la Unidad de Farmacia organizar la preparación física previa de los
tratamientos y garantizar un despacho ágil, seguro y trazable, bajo un estricto principio de desacoplamiento
de la ficha clínica que salvaguarde la confidencialidad médica.
2. Objetivos.
2.1. Objetivo General:
Implementar una plataforma segura de agendamiento autónomo que optimice la entrega de
medicamentos en farmacia mediante la preparación anticipada de recetas, el control de aforos y el
resguardo de la confidencialidad de los usuarios.
2.2. Objetivos Específicos:
 Permitir el agendamiento directo y seguro para pacientes o tutores mediante canales accesibles.
 Configurar la oferta de atención, bloquear horarios y aforos máximos en ventanilla.
 Generar nóminas consolidadas para el empaque y rotulado previo de medicamentos.
 Agilizar y verificar la entrega física en el mesón.
 Asegurar la continuidad del servicio mediante un modelo formal de subrogancias.
 Resguardar la privacidad aplicando minimización de datos clínicos en accesos públicos.
 Proveer registros de auditoria y estadísticas de aforo y adherencia.

## Pagina 4

Versión: 1.0
Fecha Elaboración: Septiembre 2026
Unidad de Informática DOCUEMNTO DE ALCANCE Y ESPECIFICACION DE Vigencia: Septiembre 2026
REQUERIMIENTOS DEL SISTEMA DE AGENDAMIENTO Y GESTIÓN
DE RETIRO DE MEDICAMENTOS Página : 4 de 12
3. Alcance.
El presente documento y la solución a desarrollar aplican a:
 Pacientes citados y atendidos bajo modalidad de telemedicina.
 Personal clínico y técnico de la Unidad de Control del Dolor y Cuidados Paliativos.
 Químicos farmacéuticos, TENS y administrativos de Farmacia Ambulatoria.
 Jefaturas de servicio y administradores del sistema.
 Funcionarios designados como suplentes o subrogantes en los roles descritos.
El sistema clínico hospitalario continuará como el repositorio exclusivo de fichas clínicas y prescripciones. Su
interacción con la solución se limitará a la transferencia de identificadores de órdenes o nóminas, sin
requerir modificaciones en su programación central.
4. Usuarios del Sistema
 Paciente/Tutor: Persona citada que accede mediante un enlace seguro para seleccionar día y
horario de atención.
 Operador de Farmacia/TENS: Personal encargado de cargar órdenes, consultar listas de preparación
anticipada y validar despachos en mesón.
 Funcionario Subrogante: Personal habilitado temporalmente para asumir funciones operativas ante
ausencias programadas o imprevistas de los titulares.
 Jefatura/Administrador: Encargado de configurar calendarios, asignar subrogancias, administrar
usuarios y auditar la plataforma.
5. Historias de Usuario
5.1. HU01: Carga y habilitación de órdenes de retiro
Declaración  Como operador de farmacia
 Quiero ingresar órdenes de retro de recetas emitidas de
forma individual o masiva
 Para habilitar el proceso de agendamiento y convocar
pacientes.
Criterios de  CA1: El sistema debe permitir la carga unitaria o
Aceptación:

## Pagina 5

Versión: 1.0
Fecha Elaboración: Septiembre 2026
Unidad de Informática DOCUEMNTO DE ALCANCE Y ESPECIFICACION DE Vigencia: Septiembre 2026
REQUERIMIENTOS DEL SISTEMA DE AGENDAMIENTO Y GESTIÓN
DE RETIRO DE MEDICAMENTOS Página : 5 de 12
mediante archivo estructurado de órdenes que
contengan identificador correlativo, identificador del
paciente, canal de contacto y fecha límite de retiro.
 CA2: El sistema no debe solicitar ni almacenar
diagnósticos médicos, nombres de fármacos, dosis ni
patologías.
 CA3: Por cada orden válida, el sistema debe generar una
clave de agendamiento única, no correlativa y de alta
longitud.
 CA4: El sistema debe registrar la identidad del
funcionario responsable y la fecha de carga.
5.2. HU02: Envío automatizado de convocatoria
Declaración  Como sistema
 Quiero despachar notificaciones con el enlace seguro al
canal de contacto del usuario
 Para invitarlo a coordinar su retiro.
Criterios de  CA1: El sistema debe generar y enviar automáticamente
Aceptación:
la comunicación al momento de procesar la orden.
 CA2: La notificación debe contener un enlace directo
con la clave única asignada, sin exponer datos clínicos ni
identificadores secuenciales.
 CA3: El envío debe quedar consignado en la bitácora del
sistema con fecha, hora y destinatario.
5.3. HU03: Agendamiento autónomo por el paciente
Declaración  Como paciente o tutor
 Quiero acceder mediante enlace recibido para escoger
día y hora disponible
 Para asegurar mi atención sin esperas prolongadas.

## Pagina 6

Versión: 1.0
Fecha Elaboración: Septiembre 2026
Unidad de Informática DOCUEMNTO DE ALCANCE Y ESPECIFICACION DE Vigencia: Septiembre 2026
REQUERIMIENTOS DEL SISTEMA DE AGENDAMIENTO Y GESTIÓN
DE RETIRO DE MEDICAMENTOS Página : 6 de 12
Criterios de  CA1: El acceso debe realizarse sin requerir creación de
Aceptación:
contraseñas complejas, validando exclusivamente la
clave única recibida.
 CA2: Si la clave es invalida, ya fue utilizada o la receta
expiró, el sistema debe presentar un mensaje
informativo neutro.
 CA3: La interfaz debe mostrar únicamente los días y
bloques horarios que cuenten con cupos disponibles
dentro de la vigencia de la orden.
 CA4: La reserva debe confirmarse bajo un mecanismo de
bloqueo que impida la asignación simultánea de un
mismo cupo a dos usuarios.
 CA5: Confirmada la reserva, la clave debe quedarse
inhabilitada para nuevos agendamientos y el usuario
debe recibir un comprobante digital en pantalla.
5.4. HU04: Generación de nómina de preparación previa
Declaración  Como operador de farmacia
 Quiero emitir el consolidado cronológico de citas del día
siguiente hábil
 Para empaquetar y rotular con anticipación los
tratamientos.
Criterios de  CA1: El sistema debe agrupar las citas del día siguiente
Aceptación:
hábil.
 CA2: La nómina debe contener el bloque horario, el
identificador de orden y la identificación del paciente.
 CA3: El reporte debe permitir su visualización en
pantalla y su exportación o impresión directa.

## Pagina 7

Versión: 1.0
Fecha Elaboración: Septiembre 2026
Unidad de Informática DOCUEMNTO DE ALCANCE Y ESPECIFICACION DE Vigencia: Septiembre 2026
REQUERIMIENTOS DEL SISTEMA DE AGENDAMIENTO Y GESTIÓN
DE RETIRO DE MEDICAMENTOS Página : 7 de 12
5.5. HU05: Validación de entrega en ventanilla
Declaración  Como operador de ventanilla
 Quiero comprobar y registrar la entrega del paquete al
paciente
 Para cerrar el ciclo de atención del paciente.
Criterios de  CA1: La interfaz debe permitir la búsqueda inmediata
Aceptación:
por código de citación o identificación del paciente.
 CA2: El sistema debe desplegar el estado de la cita y la
ubicación física asignada al paquete preparado.
 CA3: Al pulsar la confirmación, el sistema debe cambiar
el estado a entregado, registrando fecha, hora exacta y
usuario ejecutor.
 CA4: El registro entregado debe quedar bloqueado para
evitar duplicidades.
5.6. HU06: Delegación de subrogancia programada
Declaración  Como funcionario titular
 Quiero designar un suplente dentro de un rango de
fechas
 Para asegurar la continuidad operacional durante mis
ausencias programadas.
Criterios de  CA1: El titular debe poder seleccionar a un funcionario
Aceptación:
registrado y fijar fecha y hora de inicio y término.
 CA2: El funcionario suplente debe operar utilizando sus
propias credenciales de acceso.
 CA3: Cada acción realizada por el suplente debe
registrar tanto su identidad individual como la del titular
que subroga.
 CA4: Al cumplirse el plazo fijado, los permisos delegados
deben revocarse de forma automática.

## Pagina 8

Versión: 1.0
Fecha Elaboración: Septiembre 2026
Unidad de Informática DOCUEMNTO DE ALCANCE Y ESPECIFICACION DE Vigencia: Septiembre 2026
REQUERIMIENTOS DEL SISTEMA DE AGENDAMIENTO Y GESTIÓN
DE RETIRO DE MEDICAMENTOS Página : 8 de 12
5.7. HU07: Asignación de subrogancia por contingencia
Declaración  Como jefatura o administrador
 Quiero activar un reemplazo inmediato sobre un puesto
de trabajo
 Para mantener la operación ante ausencias imprevistas
del personal.
Criterios de  CA1: La jefatura debe poder asociar un reemplazante a
Aceptación:
una unidad o puesto sin requerir la presencia ni las
credenciales del titular ausente.
 CA2: El sistema debe exigir el registro del motivo de la
contingencia.
 CA3: La activación debe quedar registrada en la bitácora
de auditoría con la identificación de la jefatura que
autoriza la medida.
5.8. HU08: Configuración de calendarios y capacidad
Declaración  Como administrador del sistema
 Quiero definir los días hábiles, tramos de atención y
número de cupos por fracción de tiempo
 Para regular el aforo máximo de la sala de espera.
Criterios de  CA1: El sistema debe permitir configurar días hábiles,
Aceptación:
rangos horarios y la duración de cada bloque.
 CA2: El sistema debe permitir fijar el límite máximo de
atenciones por bloque horario.
 CA3: El sistema debe permitir bloquear días festivos o
ventanas de suspensión técnica.

## Pagina 9

Versión: 1.0
Fecha Elaboración: Septiembre 2026
Unidad de Informática DOCUEMNTO DE ALCANCE Y ESPECIFICACION DE Vigencia: Septiembre 2026
REQUERIMIENTOS DEL SISTEMA DE AGENDAMIENTO Y GESTIÓN
DE RETIRO DE MEDICAMENTOS Página : 9 de 12
5.9. HU09: Consulta de reportes y estadísticas
Declaración  Como jefatura del establecimiento
 Quiero consultar indicadores consolidados de gestión
 Para evaluar el funcionamiento de las entregas
programadas.
Criterios de  CA1: El sistema debe entregar métricas sobre porcentaje
Aceptación:
de citas agendadas, inasistencias y tiempos promedio de
entrega.
 CA2: Debe ser posible filtrar la información por periodos
de tiempo y unidades de despacho.
 CA3: Los reportes deben ser exportables en formatos
estándares.
5.10. HU10: Auditar acciones del sistema
Declaración  Como administrador o encargado de seguridad
 Quiero consultar una bitácora inmutable de eventos
 Para supervisar la trazabilidad de accesos y
modificaciones.
Criterios de  CA1: Toda operación de carga, agendamiento,
Aceptación:
despacho, delegación o ajuste de capacidad debe
registrarse obligatoriamente.
 CA2: Cada evento debe consignar usuario ejecutor,
usuario subrogante (si aplica), fecha, hora y resultado de
la acción.
 CA3: El registro de auditoría no debe permitir su edición
ni eliminación por parte de ningún perfil de usuario.
6. Requerimientos Funcionales:
6.1. RF01:
El sistema debe operar de manera desacoplada de la base de datos clínica centra, gestionando

## Pagina 10

Versión: 1.0
Fecha Elaboración: Septiembre 2026
Unidad de Informática DOCUEMNTO DE ALCANCE Y ESPECIFICACION DE Vigencia: Septiembre 2026
REQUERIMIENTOS DEL SISTEMA DE AGENDAMIENTO Y GESTIÓN
DE RETIRO DE MEDICAMENTOS Página : 10 de 12
únicamente identificadores de orden, códigos de pacientes y datos de citación.
6.2. RF02:
El sistema debe permitir la carga unitaria o masiva de órdenes preparadas mediante planillas
estructuradas.
6.3. RF03:
El sistema debe emitir de manera automática convocatorias con enlaces basados en claves únicas
aleatorias y no secuenciales.
6.4. RF04:
La interfaz de reserva debe operar sin contraseñas para los pacientes, invalidando la clave una vez
confirmada la cita o expirada la orden.
6.5. RF05:
El sistema debe impedir la sobreventa o duplicidad de cupos mediante mecanismos transaccionales
que aseguren la integridad de las reservas simultaneas.
6.6. RF06:
El sistema debe generar la nómina cronológica consolidada para la preparación física anticipada en
farmacia.
6.7. RF07:
El sistema debe permitir la búsqueda y validación ágil de la entrega en ventanilla mediante la
digitación del número de cita, código de verificación o identificación del paciente.
6.8. RF08:
El sistema debe proveer un módulo formal de subrogancia programada e inmediata que impida el
uso de credenciales compartidas y garantice la doble trazabilidad del ejecutor y el titular.
6.9. RF09:
El sistema debe suspender automáticamente las sesiones inactivas en terminales de trabajo tras 2
horas continuas sin interacción.
6.10. RF10:
Los puntos de acceso público deben contar con controles de frecuencia de peticiones para mitigar
intentos reiterados de saturación o exploración no autorizada.
6.11. RF11:
El sistema debe privilegiar el despliegue responsivo en dispositivos móviles para la interfaz
orientada a los pacientes, garantizando bajo consumo de datos y rapidez de carga.

## Pagina 11

Versión: 1.0
Fecha Elaboración: Septiembre 2026
Unidad de Informática DOCUEMNTO DE ALCANCE Y ESPECIFICACION DE Vigencia: Septiembre 2026
REQUERIMIENTOS DEL SISTEMA DE AGENDAMIENTO Y GESTIÓN
DE RETIRO DE MEDICAMENTOS Página : 11 de 12
6.12. RF12:
El sistema debe registrar en una bitácora protegida todos los eventos operativos, modificaciones de
aforo, entregas y asignaciones de subrogancias.
7. Maquetas del Prototipo
7.1. Figura 1: Registro operativo interno y seguimiento del ciclo de entrega.
7.2. Figura 2: Comunicación institucional remitida al medio de contacto del paciente.

## Pagina 12

Versión: 1.0
Fecha Elaboración: Septiembre 2026
Unidad de Informática DOCUEMNTO DE ALCANCE Y ESPECIFICACION DE Vigencia: Septiembre 2026
REQUERIMIENTOS DEL SISTEMA DE AGENDAMIENTO Y GESTIÓN
DE RETIRO DE MEDICAMENTOS Página : 12 de 12
7.3. Figura 3: Interfaz de autentificación y validación mediante código único.
7.4. Figura 4: Interfaz de selección de bloques horarios y control de aforo.
