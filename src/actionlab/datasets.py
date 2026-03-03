from __future__ import annotations

import numpy as np
from sklearn.datasets import load_breast_cancer, make_classification
from sklearn.model_selection import train_test_split

from actionlab.config import DatasetConfig


def load_dataset(
    config: DatasetConfig, seed: int
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    if config.kind == "synthetic":
        x, y = make_classification(
            n_samples=config.n_samples,
            n_features=config.n_features,
            n_informative=config.n_informative,
            random_state=seed,
        )
    else:
        if config.sklearn_name == "breast_cancer":
            dataset = load_breast_cancer()
            x, y = dataset.data, dataset.target
        else:
            raise ValueError(f"unsupported sklearn dataset: {config.sklearn_name}")
    return train_test_split(
        x,
        y,
        test_size=config.test_size,
        random_state=seed,
        stratify=y,
    )
