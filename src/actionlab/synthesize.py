from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any


def _templated_text(sources: list[dict[str, Any]]) -> str:
    citations = ", ".join(
        f"[{idx + 1}] {src.get('title', 'Untitled')}" for idx, src in enumerate(sources[:5])
    )
    return (
        "# Abstract\n"
        "This study evaluates controlled ablations over model and hyperparameter choices.\n\n"
        "# Methodology\n"
        "We generate deterministic variants, run seeded evaluations, and aggregate "
        "tabular metrics.\n\n"
        "# Ablation Summary\n"
        f"Top supporting sources: {citations}.\n"
    )


def draft_paper_sections(output_dir: str | Path = "artifacts") -> str:
    out_dir = Path(output_dir)
    sources = json.loads((out_dir / "sources.json").read_text(encoding="utf-8"))
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        text = _templated_text(sources)
        (out_dir / "draft.md").write_text(text, encoding="utf-8")
        return text

    import google.generativeai as genai

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-1.5-flash")
    prompt = (
        "Write abstract, methodology, and ablation summary with explicit inline citations "
        "to the provided sources JSON.\n"
        f"Sources: {json.dumps(sources)}"
    )
    result = model.generate_content(prompt)
    text = result.text
    (out_dir / "draft.md").write_text(text, encoding="utf-8")
    return text
