from pathlib import Path

from actionlab.config import load_experiment_config, write_default_config


def test_config_roundtrip(tmp_path: Path) -> None:
    cfg_path = tmp_path / "experiment.yaml"
    write_default_config(cfg_path)
    cfg = load_experiment_config(cfg_path)
    assert cfg.name == "demo-experiment"
    assert cfg.seeds
    assert cfg.ablations
