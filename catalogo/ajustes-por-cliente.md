# Ajustes por cliente / partner

Patrones observados por partner. Se completa a medida que se acumulan estimaciones.

## Reglas generales

- Los partners son intermediarios; el margen que suman sobre el precio KLG es del 15–25 %.
- Modelo "llave en mano" es el default: KLG dirige el proyecto. Excepciones se documentan en `decisiones.md` de la estimacion correspondiente.

## Partner A

_Por definir a medida que se acumulen estimaciones._

## Partner B

_Por definir a medida que se acumulen estimaciones._

## Convenio Marco 2239-19-LR23 (Chilecompra)

- Convenio Marco de Desarrollo, Mantencion de Software e IaaS gestionado por la Direccion Chilecompra.
- **Requiere descuento por tramo UTM:** consultar tabla vigente de descuentos aplicables. Cada oferta parte de un precio base y se le aplica un porcentaje de descuento predefinido por tramo.
- **Tramos tipicos (referencia):**
  - Tramo 1: hasta 500 UTM
  - Tramo 2: 500-1000 UTM
  - Tramo 3: 1000-2000 UTM
  - Tramo 4: mas de 2000 UTM
- **Actores conocidos que operan bajo este marco:** Subsecretaria de Energia, Servicio Nacional de Aduanas.
- **Impacto en estimacion KLG:** el precio final al cliente ya viene con descuento — hay que restarlo del monto propuesto antes de calcular reservas.

## Municipalidades chilenas (LE = Licitacion Publica sin Convenio Marco)

- Presupuestos frecuentemente muy bajos, muchas veces sub-costo. Sanity check crucial.
- Aplican Ley 19.886 y su reglamento.
- IVA 19% incluido en el presupuesto anunciado.
- Municipalidades pequeñas (rurales, aisladas) suelen tener requerimientos ambiciosos con presupuestos modestos — flag automatico de rate implicito debajo de costo.

## SLEPs (Servicios Locales de Educacion Publica, Chile)

- Creados por Ley 21.040 (2017). Reemplazan progresivamente a los municipios en la gestion educativa.
- Alcances tipicos: sistemas de gestion educativa, cargas horarias, dotacion docente, programa PIE, control de gestion.
- Integraciones frecuentes: SIGE (MINEDUC), FUDEI, Microsoft 365, Clave Unica, FirmaGob.
- Requerimientos habituales: transferencia de codigo fuente + IP al SLEP al finalizar.

---

# Restricciones estructurales KLG (aplican a TODO cliente)

## Presencialidad — descarte automatico

KLG opera **100% remoto desde Argentina**. Cualquier licitacion cuyo pliego:

- **Exija** reuniones presenciales en las dependencias del cliente, o
- **Autorice al cliente** a solicitar reuniones presenciales como derecho unilateral (aunque no sea todo el tiempo), o
- Exija instalacion / traslado de equipos fisicos en las oficinas del cliente,

se marca automaticamente como **`viabilidad.veredicto: no-viable`** y se agrega en `riesgos_internos` la razon: "requerimiento de presencialidad no compatible con KLG (equipo remoto en Argentina)".

**Frases tipicas a buscar en el pliego:**
- "reuniones presenciales"
- "asistencia en las dependencias del cliente / de la Corporacion / del Ministerio"
- "podran solicitar jornadas de trabajo en las oficinas" ← incluso si es opcional del cliente
- "instalacion en las oficinas"
- "traslado de equipos a las dependencias"
- "reuniones semanales presenciales"

**Excepcion aceptable:** reuniones virtuales via Microsoft Teams, Google Meet, Zoom, Webex o equivalentes son compatibles y NO gatillan el descarte.

**Consecuencia sobre el output del subagent:**
- Setear `viabilidad.veredicto: "no-viable"`.
- Agregar entrada a `riesgos_internos` con el texto exacto: "requerimiento de presencialidad no compatible con KLG (equipo remoto en Argentina) — referencia: [seccion del pliego]".
- En `viabilidad.razones` mencionar explicitamente el bloqueo de presencialidad como razon principal.
- NO ocultar esto al partner en `supuestos` visibles — el partner puede o no compartir esta restriccion, asi que se maneja como riesgo interno.
