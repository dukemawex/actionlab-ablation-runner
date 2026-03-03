from __future__ import annotations

import json
from pathlib import Path

import typer

from actionlab.config import load_experiment_config, write_default_config
from actionlab.logging_utils import configure_logging
from actionlab.paper import build_paper
from actionlab.reporting import summarize_metrics
from actionlab.research_web import fetch_sources
from actionlab.runner import run_variants
from actionlab.synthesize import draft_paper_sections

app = typer.Typer(help="ActionLab reproducible ablation runner")


@app.command()
def init(config_path: Path = Path("configs/experiment.yaml")) -> None:
    """Write a starter experiment config."""
    configure_logging()
    path = write_default_config(config_path)
    typer.echo(f"Wrote config to {path}")


@app.command()
def run(config_path: Path = Path("configs/experiment.yaml")) -> None:
    """Run ablation variants and save metrics."""
    configure_logging()
    cfg = load_experiment_config(config_path)
    metrics = run_variants(cfg)
    typer.echo(json.dumps({"variants": len(metrics)}, indent=2))


@app.command()
def summarize(output_dir: Path = Path("artifacts")) -> None:
    """Build CSV/Markdown tables and figures from metrics."""
    configure_logging()
    metrics = json.loads((output_dir / "metrics.json").read_text(encoding="utf-8"))
    summarize_metrics(metrics, output_dir)
    typer.echo("Summarized metrics")


@app.command()
def paper(output_dir: Path = Path("artifacts"), topic: str = "tabular classification") -> None:
    """Fetch sources and draft paper sections."""
    configure_logging()
    fetch_sources(topic, output_dir)
    draft_paper_sections(output_dir)
    build_paper("paper")
    typer.echo("Paper assets generated")


@app.command()
def report() -> None:
    """Build mkdocs report site."""
    configure_logging()
    import subprocess

    subprocess.run(["mkdocs", "build", "--strict"], check=True)
    typer.echo("Built site/")
