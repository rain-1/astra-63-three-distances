"""Render the note using the typst Python package."""

from pathlib import Path

import typst

base = Path(__file__).resolve().parent
typst.compile(
    str(base / "hierarchy.typ"), output=str(base / "hierarchy.pdf"), pdf_tags=False
)
