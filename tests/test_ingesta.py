from pathlib import Path

from scripts.lib.ingesta import (
    clasificar_rol,
    detectar_redundantes,
)


def test_clasificar_rol_anexo_es_plantilla():
    assert clasificar_rol("ANEXO_Nº_1_Identificacion_del_oferente.docx") == "plantilla"
    assert clasificar_rol("ANEXOS_4_pacto_integridad.doc") == "plantilla"
    assert clasificar_rol("Anexo_2_declaracion_conflicto.doc") == "plantilla"


def test_clasificar_rol_decreto_es_administrativo():
    assert clasificar_rol("Decretos_A-511_APRUEBA_BAG_Y_EETT_4589-12-LE26.pdf") == "administrativo"
    assert clasificar_rol("Resolucion_233.pdf") == "administrativo"


def test_clasificar_rol_cdp_ficha_solicitud_son_administrativos():
    assert clasificar_rol("CDP 143.pdf") == "administrativo"
    assert clasificar_rol("FICHA.pdf") == "administrativo"
    assert clasificar_rol("SOLICITUD 49.pdf") == "administrativo"


def test_clasificar_rol_bases_y_eett_son_sustanciales():
    assert clasificar_rol("BASES_ADMINISTRATIVAS_GENERALES_ID_4589-12-LE26.pdf") == "sustancial"
    assert clasificar_rol("EETT-4589-12-LE26.pdf") == "sustancial"
    assert clasificar_rol("TDR Desarrollo de Software.docx") == "sustancial"
    assert clasificar_rol("respuestas-DecretosA-514.pdf") == "sustancial"


def test_clasificar_rol_case_insensitive():
    assert clasificar_rol("anexo_1.docx") == "plantilla"
    assert clasificar_rol("DECRETO_A-511.pdf") == "administrativo"


def test_detectar_redundantes_par_legible_escaneado_con_id_similar(tmp_path):
    """Torres del Paine: EETT-4589-12-LE26.pdf (legible) + ESPECIFICACIONES_TECNICAS_4589-12-LE26_0001.pdf (escaneado).
    Stems distintos pero con id comun 4589-12-LE26. Con threshold 0.4 deberian matchear."""
    a = tmp_path / "EETT-4589-12-LE26.pdf"
    b = tmp_path / "ESPECIFICACIONES_TECNICAS_4589-12-LE26_0001.pdf"
    a.write_text("x"); b.write_text("y")
    result = detectar_redundantes([(a, False), (b, True)], threshold=0.4)
    assert b in result
    assert a not in result


def test_detectar_redundantes_no_dispara_entre_dos_legibles(tmp_path):
    a = tmp_path / "EETT.pdf"
    b = tmp_path / "ESPECIFICACIONES.pdf"
    a.write_text("x"); b.write_text("y")
    result = detectar_redundantes([(a, False), (b, False)], threshold=0.4)
    assert result == []


def test_detectar_redundantes_no_dispara_entre_dos_escaneados(tmp_path):
    a = tmp_path / "EETT.pdf"
    b = tmp_path / "ESPECIFICACIONES.pdf"
    a.write_text("x"); b.write_text("y")
    result = detectar_redundantes([(a, True), (b, True)], threshold=0.4)
    assert result == []


def test_detectar_redundantes_stems_distintos_no_matchean(tmp_path):
    a = tmp_path / "EETT.pdf"
    b = tmp_path / "OTRO-DOC-COMPLETAMENTE-DISTINTO.pdf"
    a.write_text("x"); b.write_text("y")
    result = detectar_redundantes([(a, False), (b, True)], threshold=0.7)
    assert result == []
