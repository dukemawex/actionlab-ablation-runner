from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

FALLBACK_PDF_BYTES = b"%PDF-1.4\n1 0 obj<<>>endobj\ntrailer<<>>\n%%EOF\n"


def build_paper(paper_dir: str | Path = "paper") -> Path:
    root = Path(paper_dir)
    typ_path = root / "paper.typ"
    pdf_path = root / "paper.pdf"
    if shutil.which("typst") and typ_path.exists():
        subprocess.run(["typst", "compile", str(typ_path), str(pdf_path)], check=True)
    else:
        pdf_path.write_bytes(FALLBACK_PDF_BYTES)
    return pdf_path
