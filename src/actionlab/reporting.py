from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def summarize_metrics(
    metrics: list[dict[str, object]], output_dir: str | Path = "artifacts"
) -> pd.DataFrame:
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    frame = pd.DataFrame(metrics)
    if frame.empty:
        raise ValueError("metrics are empty")

    grouped = (
        frame.groupby("model_kind", as_index=False)[["accuracy", "f1"]]
        .mean()
        .sort_values("accuracy", ascending=False)
    )

    csv_path = out_dir / "ablations.csv"
    md_path = out_dir / "ablations.md"
    grouped.to_csv(csv_path, index=False)
    md_path.write_text(grouped.to_markdown(index=False), encoding="utf-8")

    fig_dir = out_dir / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    fig_path = fig_dir / "accuracy_by_model.png"
    plt.figure(figsize=(6, 4))
    plt.bar(grouped["model_kind"], grouped["accuracy"])
    plt.title("Accuracy by model kind")
    plt.ylabel("Accuracy")
    plt.xlabel("Model")
    plt.tight_layout()
    plt.savefig(fig_path)
    plt.close()
    return grouped
