from __future__ import annotations

import hashlib
import itertools
import json
from copy import deepcopy
from dataclasses import dataclass
from typing import Any

from actionlab.config import AblationAxis, ExperimentConfig


@dataclass(frozen=True)
class Variant:
    name: str
    seed: int
    config: ExperimentConfig


def _set_nested(target: dict[str, Any], dotted_key: str, value: object) -> None:
    parts = dotted_key.split(".")
    cursor: dict[str, Any] = target
    for part in parts[:-1]:
        cursor = cursor.setdefault(part, {})
    cursor[parts[-1]] = value


def _variant_name(overrides: dict[str, Any], seed: int) -> str:
    canonical = json.dumps({"overrides": overrides, "seed": seed}, sort_keys=True)
    suffix = hashlib.sha1(canonical.encode("utf-8")).hexdigest()[:8]
    chunks = [f"{key}={value}" for key, value in sorted(overrides.items())]
    return f"ablation__{'__'.join(chunks)}__seed={seed}__{suffix}"


def _combinations(axes: list[AblationAxis]) -> list[dict[str, Any]]:
    if not axes:
        return [{}]
    keys = [axis.name for axis in axes]
    products = itertools.product(*[axis.values for axis in axes])
    return [dict(zip(keys, combo, strict=True)) for combo in products]


def generate_variants(config: ExperimentConfig) -> list[Variant]:
    variants: list[Variant] = []
    for seed in config.seeds:
        for overrides in _combinations(config.ablations):
            dumped = deepcopy(config.model_dump(mode="python"))
            for key, value in overrides.items():
                _set_nested(dumped, key, value)
            dumped["seeds"] = [seed]
            variant_cfg = ExperimentConfig.model_validate(dumped)
            variant = Variant(
                name=_variant_name(overrides, seed),
                seed=seed,
                config=variant_cfg,
            )
            variants.append(variant)
    return sorted(variants, key=lambda variant: variant.name)
