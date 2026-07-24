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
