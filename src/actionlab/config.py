from __future__ import annotations

from pathlib import Path
from typing import Any, Literal

import yaml
from pydantic import BaseModel, Field, field_validator


class DatasetConfig(BaseModel):
    kind: Literal["synthetic", "sklearn"] = "synthetic"
    sklearn_name: str | None = None
    n_samples: int = 200
    n_features: int = 12
    n_informative: int = 8
    test_size: float = 0.2


class ModelConfig(BaseModel):
    kind: Literal["logreg", "rf"] = "logreg"
    max_iter: int = 200
    c: float = 1.0
    n_estimators: int = 100


class AblationAxis(BaseModel):
    name: str
    values: list[Any]

    @field_validator("values")
    @classmethod
    def non_empty_values(cls, value: list[Any]) -> list[Any]:
        if not value:
            raise ValueError("ablation values must be non-empty")
        return value


class ExperimentConfig(BaseModel):
    name: str = "demo-experiment"
    output_dir: Path = Path("artifacts")
    dataset: DatasetConfig = Field(default_factory=DatasetConfig)
    model: ModelConfig = Field(default_factory=ModelConfig)
    ablations: list[AblationAxis] = Field(default_factory=list)
    seeds: list[int] = Field(default_factory=lambda: [7])

    @field_validator("seeds")
    @classmethod
    def non_empty_seeds(cls, value: list[int]) -> list[int]:
        if not value:
            raise ValueError("seeds must contain at least one value")
        return value


def load_experiment_config(path: str | Path) -> ExperimentConfig:
    config_path = Path(path)
    raw = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    return ExperimentConfig.model_validate(raw)


def write_default_config(path: str | Path) -> Path:
    config_path = Path(path)
    config = ExperimentConfig(
        ablations=[
            AblationAxis(name="model.kind", values=["logreg", "rf"]),
            AblationAxis(name="model.c", values=[0.1, 1.0]),
        ]
    )
    config_path.parent.mkdir(parents=True, exist_ok=True)
    dumped = yaml.safe_dump(config.model_dump(mode="json"), sort_keys=False)
    config_path.write_text(dumped, encoding="utf-8")
    return config_path
