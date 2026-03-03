= ActionLab Ablation Runner

== Abstract
See `artifacts/draft.md` for generated abstract text.

== Method
We run deterministic ablations from a typed experiment config.

== Experimental Setup
Synthetic or sklearn tabular datasets are split by seeded train/test partitions.

== Ablation Design
Axes are configured in `configs/experiment.yaml` and expanded by cartesian product.

== Results Table
Primary quantitative results are emitted to `artifacts/ablations.csv`.

== Limitations
Results are baseline-focused and do not yet cover deep model families.

== Ethics
Users should validate dataset licensing, fairness, and harmful downstream use.
