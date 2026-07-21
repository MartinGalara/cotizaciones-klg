# Capability: parsear-documentos

## Purpose

Extraer texto normalizado (markdown) desde documentos de licitacion en formatos PDF (con texto), DOCX, MD, TXT y XLSX, para que el subagent pueda procesarlos uniformemente.

## Requirements

- Soportar extensiones: `.pdf`, `.docx`, `.md`, `.txt`, `.xlsx`.
- PDFs sin texto (escaneados) abortan con mensaje explicito indicando que OCR esta fuera de scope.
- DOCX preserva headings (H1-H3) y bullets como estructura markdown.
- XLSX genera una tabla markdown por hoja.
- Documentos corruptos abortan con mensaje que incluye el archivo y la causa.
- Documentos vacios abortan.

## Implementation

- `scripts/lib/parsers.py` con funcion `parse_document(path) -> str` y excepciones `UnsupportedFormatError`, `EmptyDocumentError`, `CorruptDocumentError`.
- Backends: `pdfplumber`, `python-docx`, `openpyxl`.
- Entry point: `scripts/parse_docs.py`.
