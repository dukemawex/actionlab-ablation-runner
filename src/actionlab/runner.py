from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score

from actionlab.ablate import Variant, generate_variants
from actionlab.config import ExperimentConfig
from actionlab.datasets import load_dataset

LOGGER = logging.getLogger(__name__)


def _build_model(
    config: ExperimentConfig, seed: int
) -> LogisticRegression | RandomForestClassifier:
    if config.model.kind == "logreg":
        return LogisticRegression(
            max_iter=config.model.max_iter,
            C=config.model.c,
            random_state=seed,
        )
    return RandomForestClassifier(
        n_estimators=config.model.n_estimators,
        random_state=seed,
    )


def run_variants(config: ExperimentConfig) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    for variant in generate_variants(config):
        metric = run_variant(variant)
        results.append(metric)
    output_dir = config.output_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    metrics_path = output_dir / "metrics.json"
    metrics_path.write_text(json.dumps(results, indent=2), encoding="utf-8")
    LOGGER.info("saved metrics", extra={"context": {"path": str(metrics_path)}})
    return results


def run_variant(variant: Variant) -> dict[str, Any]:
    x_train, x_test, y_train, y_test = load_dataset(variant.config.dataset, variant.seed)
    model = _build_model(variant.config, variant.seed)
    model.fit(x_train, y_train)
    pred = model.predict(x_test)
    return {
        "variant": variant.name,
        "seed": variant.seed,
        "accuracy": float(accuracy_score(y_test, pred)),
        "f1": float(f1_score(y_test, pred)),
        "model_kind": variant.config.model.kind,
    }


def load_latest_metrics(path: str | Path = "artifacts/metrics.json") -> list[dict[str, Any]]:
    metrics_path = Path(path)
    if not metrics_path.exists():
        return []
    return json.loads(metrics_path.read_text(encoding="utf-8"))
