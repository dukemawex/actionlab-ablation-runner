from actionlab.ablate import generate_variants
from actionlab.config import AblationAxis, ExperimentConfig


def test_ablation_generation_deterministic() -> None:
    cfg = ExperimentConfig(
        ablations=[
            AblationAxis(name="model.kind", values=["logreg", "rf"]),
            AblationAxis(name="model.c", values=[0.1, 1.0]),
        ],
        seeds=[1, 2],
    )
    names_a = [variant.name for variant in generate_variants(cfg)]
    names_b = [variant.name for variant in generate_variants(cfg)]
    assert names_a == names_b
    assert len(names_a) == 8
