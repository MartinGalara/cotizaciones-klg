"""Ingesta: clasificacion de rol de documentos + deteccion de redundancia."""
from __future__ import annotations

import re
from difflib import SequenceMatcher
from pathlib import Path


PATRON_PLANTILLA = re.compile(
    r"(?i)"
    r"(?:^|[_\s\-])anexo[_\s\-]"                          # anexo con separadores
    r"|(?:anexo|formulario).*(?:declaracion|conflicto|integridad)"  # esos tokens solo si van con "anexo" o "formulario"
    r"|identificacion.*oferente"
    r"|oferta.*economica"
    r"|pacto.*integridad"                                 # pacto solo con integridad
)
PATRON_ADMINISTRATIVO = re.compile(
    r"(?i)^decreto|^resolucion|^cdp[_\s]|^solicitud[_\s]?\d|^ficha[\s.]|^acta"
)


def clasificar_rol(nombre: str) -> str:
    """Clasifica un nombre de archivo por su rol en la licitacion.

    Returns:
        "plantilla" — formulario a llenar por el oferente (anexos)
        "administrativo" — decreto, resolucion, cdp, ficha, solicitud
        "sustancial" — resto (bases, EETT, TDR, respuestas)
    """
    if PATRON_PLANTILLA.search(nombre):
        return "plantilla"
    if PATRON_ADMINISTRATIVO.search(nombre):
        return "administrativo"
    return "sustancial"


def _stem_normalizado(p: Path) -> str:
    """Stem en lowercase con separadores homogeneizados."""
    return p.stem.lower().replace("_", "-").replace(" ", "-")


def detectar_redundantes(
    paths_con_scanned_flag: list[tuple[Path, bool]],
    threshold: float = 0.55,
) -> list[Path]:
    """Detecta PDFs escaneados que son redundantes con un archivo legible del mismo scope.

    Args:
        paths_con_scanned_flag: lista de (path, is_scanned).
        threshold: similitud minima entre stems para considerar redundancia.

    Returns:
        Lista de paths escaneados marcados como redundantes.
    """
    legibles = [p for p, is_scanned in paths_con_scanned_flag if not is_scanned]
    escaneados = [p for p, is_scanned in paths_con_scanned_flag if is_scanned]
    redundantes: list[Path] = []
    for esc in escaneados:
        s_esc = _stem_normalizado(esc)
        for leg in legibles:
            s_leg = _stem_normalizado(leg)
            ratio = SequenceMatcher(None, s_esc, s_leg).ratio()
            if ratio >= threshold:
                redundantes.append(esc)
                break
    return redundantes
