"""Genera fixtures deterministicos para tests de parsers."""
from pathlib import Path

from docx import Document
from openpyxl import Workbook
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4


HERE = Path(__file__).parent


def build_pdf():
    path = HERE / "sample.pdf"
    c = canvas.Canvas(str(path), pagesize=A4)
    c.drawString(100, 800, "Licitacion de prueba")
    c.drawString(100, 780, "Requerimientos generales")
    c.drawString(100, 760, "- Login SSO")
    c.drawString(100, 740, "- Dashboard con graficos")
    c.save()


def build_docx():
    path = HERE / "sample.docx"
    doc = Document()
    doc.add_heading("Licitacion Word", level=1)
    doc.add_paragraph("Descripcion del sistema.")
    doc.add_heading("Modulos", level=2)
    doc.add_paragraph("Auth", style="List Bullet")
    doc.add_paragraph("Reportes", style="List Bullet")
    doc.add_heading("Requerimientos", level=2)
    table = doc.add_table(rows=3, cols=2)
    table.rows[0].cells[0].text = "ID"
    table.rows[0].cells[1].text = "Descripcion"
    table.rows[1].cells[0].text = "R1"
    table.rows[1].cells[1].text = "Login MFA"
    table.rows[2].cells[0].text = "R2"
    table.rows[2].cells[1].text = "Export CSV"
    doc.save(str(path))


def build_xlsx():
    path = HERE / "sample.xlsx"
    wb = Workbook()
    ws = wb.active
    ws.title = "Requerimientos"
    ws.append(["ID", "Requerimiento", "Prioridad"])
    ws.append(["R1", "Login con MFA", "Alta"])
    ws.append(["R2", "Export a CSV", "Media"])
    wb.save(str(path))


def build_md():
    (HERE / "sample.md").write_text(
        "# Licitacion MD\n\n- Punto 1\n- Punto 2\n",
        encoding="utf-8",
    )


def build_txt():
    (HERE / "sample.txt").write_text(
        "Licitacion en texto plano.\nLinea 2.\n",
        encoding="utf-8",
    )


def build_empty_pdf():
    path = HERE / "empty.pdf"
    c = canvas.Canvas(str(path), pagesize=A4)
    c.save()


def build_scanned_pdf():
    """PDF escaneado sintético: solo formas geometricas, sin texto extraible."""
    from reportlab.lib.colors import gray

    path = HERE / "sample_scanned.pdf"
    c = canvas.Canvas(str(path), pagesize=A4)
    for i in range(3):
        c.setFillColor(gray)
        c.rect(50 + i * 20, 400, 300, 100, fill=1)
        c.circle(300, 600, 50, fill=1)
        c.showPage()
    c.save()


if __name__ == "__main__":
    build_pdf()
    build_docx()
    build_xlsx()
    build_md()
    build_txt()
    build_empty_pdf()
    build_scanned_pdf()
    print("Fixtures generados en", HERE)
