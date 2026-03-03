# actionlab-ablation-runner

![CI](https://img.shields.io/github/actions/workflow/status/example/actionlab-ablation-runner/ci.yml?label=ci)
![Pipeline](https://img.shields.io/github/actions/workflow/status/example/actionlab-ablation-runner/pipeline.yml?label=pipeline)
![Python](https://img.shields.io/badge/python-3.11-blue)

A reproducible ablation runner that takes an experiment config, generates deterministic ablations, runs them, produces tables/plots, fetches citation sources, and drafts paper sections.

## Features
- Typed config schema with Pydantic.
- Deterministic ablation generation and seeded runs.
- Metrics reporting to CSV/Markdown + matplotlib figures.
- Tavily research fetch with offline fallback.
- Gemini synthesis with offline templated fallback.
- Typst paper build with fallback PDF generation.
- MkDocs Material report site.
- FastAPI endpoints (`/health`, `/latest`) for live demo readiness.

## Quickstart
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
actionlab init --config-path configs/experiment.yaml
make pipeline
```

Outputs:
- `artifacts/metrics.json`
- `artifacts/ablations.csv`
- `artifacts/sources.json`
- `paper/paper.pdf`
- `site/`

## CLI
```bash
actionlab init
actionlab run --config-path configs/experiment.yaml
actionlab summarize --output-dir artifacts
actionlab paper --output-dir artifacts --topic "ablation studies"
actionlab report
```

## Secrets
- `TAVILY_API_KEY`: enables live Tavily search. If missing, `data/sample/sources_seed.json` is used.
- `GEMINI_API_KEY`: enables Gemini drafting. If missing, templated markdown is generated.

## Architecture
```text
configs/experiment.yaml
      |
      v
[actionlab.config] -> [actionlab.ablate] -> [actionlab.runner] -> artifacts/metrics.json
                                             |
                                             v
                                     [actionlab.reporting] -> ablations.csv/md + figures
                                             |
                    +------------------------+------------------------+
                    v                                                 v
          [actionlab.research_web] -> sources.json        [FastAPI /latest]
                    |
                    v
           [actionlab.synthesize] -> draft.md -> [actionlab.paper] -> paper.pdf
                    |
                    v
                mkdocs build -> site/
```

## Development
```bash
ruff check .
pytest
make smoke-api
```

## License
MIT
