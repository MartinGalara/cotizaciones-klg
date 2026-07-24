"""Render de PDFs escaneados a imagenes PNG por pagina, para consumo del subagent con vision."""
from __future__ import annotations

from pathlib import Path

import pdfplumber


def render_scanned_pdf(pdf_path: Path, out_dir: Path, resolution: int = 180) -> list[Path]:
    """Renderiza cada pagina de un PDF como PNG.

    Args:
        pdf_path: PDF a renderizar.
        out_dir: directorio de salida (se crea si no existe).
        resolution: DPI del render (180 default es balance calidad/peso).

    Returns:
        Lista de paths de las PNGs generadas, ordenadas por numero de pagina.
    """
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF no existe: {pdf_path}")
    out_dir.mkdir(parents=True, exist_ok=True)
    paths: list[Path] = []
    with pdfplumber.open(str(pdf_path)) as pdf:
        for i, page in enumerate(pdf.pages, start=1):
            img = page.to_image(resolution=resolution)
            out = out_dir / f"pag_{i:02d}.png"
            img.save(str(out))
            paths.append(out)
    return paths
