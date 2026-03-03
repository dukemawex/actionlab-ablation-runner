from __future__ import annotations

import json
from pathlib import Path

from actionlab.config import load_experiment_config
from actionlab.paper import build_paper
from actionlab.reporting import summarize_metrics
from actionlab.research_web import fetch_sources
from actionlab.runner import run_variants
from actionlab.synthesize import draft_paper_sections


def run_pipeline(config_path: str | Path = "configs/experiment.yaml") -> dict[str, str]:
    cfg = load_experiment_config(config_path)
    metrics = run_variants(cfg)
    summarize_metrics(metrics, cfg.output_dir)
    fetch_sources(cfg.name, cfg.output_dir)
    draft_paper_sections(cfg.output_dir)
    pdf = build_paper("paper")
    return {
        "metrics": str(cfg.output_dir / "metrics.json"),
        "ablations": str(cfg.output_dir / "ablations.csv"),
        "sources": str(cfg.output_dir / "sources.json"),
        "paper": str(pdf),
    }


def write_latest_manifest(
    paths: dict[str, str], output_path: str | Path = "artifacts/manifest.json"
) -> Path:
    target = Path(output_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(paths, indent=2), encoding="utf-8")
    return target
