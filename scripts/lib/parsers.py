"""Parseo de documentos PDF, DOCX, MD, TXT, XLSX -> markdown normalizado."""
from __future__ import annotations

from pathlib import Path

import pdfplumber
from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph
from openpyxl import load_workbook


SUPPORTED_EXTS = {".pdf", ".docx", ".md", ".txt", ".xlsx"}


class ParseError(Exception):
    pass


class UnsupportedFormatError(ParseError):
    pass


class EmptyDocumentError(ParseError):
    pass


class CorruptDocumentError(ParseError):
    pass


def parse_document(path: Path) -> str:
    ext = path.suffix.lower()
    if ext not in SUPPORTED_EXTS:
        raise UnsupportedFormatError(
            f"Formato no soportado: {ext}. Soportados: {sorted(SUPPORTED_EXTS)}"
        )
    if ext == ".md":
        return _parse_md(path)
    if ext == ".txt":
        return _parse_txt(path)
    if ext == ".pdf":
        return _parse_pdf(path)
    if ext == ".docx":
        return _parse_docx(path)
    if ext == ".xlsx":
        return _parse_xlsx(path)
    raise UnsupportedFormatError(ext)


def _parse_md(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _parse_txt(path: Path) -> str:
    txt = path.read_text(encoding="utf-8")
    return f"```\n{txt}\n```\n"


def _parse_pdf(path: Path) -> str:
    try:
        with pdfplumber.open(str(path)) as pdf:
            texts = []
            for i, page in enumerate(pdf.pages, start=1):
                t = page.extract_text() or ""
                if t.strip():
                    texts.append(f"## Pagina {i}\n\n{t.strip()}\n")
    except Exception as e:
        raise CorruptDocumentError(f"PDF corrupto: {path.name}: {e}") from e
    if not texts:
        raise EmptyDocumentError(
            f"PDF sin texto: {path.name}. Convertir a texto antes de reintentar (OCR fuera de scope)."
        )
    return "\n".join(texts)


def _iter_block_items(doc: Document):
    body = doc.element.body
    for child in body.iterchildren():
        if child.tag.endswith("}p"):
            yield Paragraph(child, doc)
        elif child.tag.endswith("}tbl"):
            yield Table(child, doc)


def _parse_docx(path: Path) -> str:
    try:
        doc = Document(str(path))
    except Exception as e:
        raise CorruptDocumentError(f"DOCX corrupto: {path.name}: {e}") from e
    chunks: list[str] = []
    for block in _iter_block_items(doc):
        if isinstance(block, Paragraph):
            text = block.text.strip()
            if not text:
                continue
            style = (block.style.name or "").lower()
            if style.startswith("heading 1"):
                chunks.append(f"# {text}")
            elif style.startswith("heading 2"):
                chunks.append(f"## {text}")
            elif style.startswith("heading 3"):
                chunks.append(f"### {text}")
            elif "list" in style:
                chunks.append(f"- {text}")
            else:
                chunks.append(text)
        else:  # Table
            rows = [
                [cell.text.strip().replace("\n", " ") for cell in row.cells]
                for row in block.rows
            ]
            if not rows:
                continue
            header = rows[0]
            chunks.append("| " + " | ".join(header) + " |")
            chunks.append("| " + " | ".join(["---"] * len(header)) + " |")
            for row in rows[1:]:
                chunks.append("| " + " | ".join(row) + " |")
    if not chunks:
        raise EmptyDocumentError(f"DOCX sin texto: {path.name}")
    return "\n\n".join(chunks) + "\n"


def _parse_xlsx(path: Path) -> str:
    try:
        wb = load_workbook(str(path), data_only=True, read_only=True)
    except Exception as e:
        raise CorruptDocumentError(f"XLSX corrupto: {path.name}: {e}") from e
    chunks: list[str] = []
    for ws in wb.worksheets:
        rows = list(ws.iter_rows(values_only=True))
        if not rows:
            continue
        chunks.append(f"## Hoja: {ws.title}\n")
        header = ["" if v is None else str(v) for v in rows[0]]
        chunks.append("| " + " | ".join(header) + " |")
        chunks.append("| " + " | ".join(["---"] * len(header)) + " |")
        for row in rows[1:]:
            cells = ["" if v is None else str(v) for v in row]
            chunks.append("| " + " | ".join(cells) + " |")
        chunks.append("")
    if not chunks:
        raise EmptyDocumentError(f"XLSX sin contenido: {path.name}")
    return "\n".join(chunks) + "\n"
