from pathlib import Path

from actionlab.pipeline import run_pipeline


def test_pipeline_generates_artifacts(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / "configs").mkdir()
    (tmp_path / "data/sample").mkdir(parents=True)
    (tmp_path / "paper").mkdir()

    root = Path(__file__).resolve().parents[1]
    src_cfg = root / "configs/experiment.yaml"
    src_sources = root / "data/sample/sources_seed.json"
    src_paper = root / "paper/paper.typ"

    cfg_text = src_cfg.read_text(encoding="utf-8")
    sources_text = src_sources.read_text(encoding="utf-8")
    paper_text = src_paper.read_text(encoding="utf-8")

    (tmp_path / "configs/experiment.yaml").write_text(cfg_text, encoding="utf-8")
    (tmp_path / "data/sample/sources_seed.json").write_text(sources_text, encoding="utf-8")
    (tmp_path / "paper/paper.typ").write_text(paper_text, encoding="utf-8")

    paths = run_pipeline("configs/experiment.yaml")
    assert Path(paths["metrics"]).exists()
    assert Path(paths["ablations"]).exists()
    assert Path(paths["sources"]).exists()
    assert Path(paths["paper"]).exists()
    assert (tmp_path / "artifacts/figures/accuracy_by_model.png").exists()
