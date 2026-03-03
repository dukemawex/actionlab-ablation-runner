PYTHON ?= python

.PHONY: install lint test pipeline report smoke-api

install:
	$(PYTHON) -m pip install -e .

lint:
	ruff check .

test:
	pytest

pipeline:
	actionlab run --config-path configs/experiment.yaml
	actionlab summarize --output-dir artifacts
	actionlab paper --output-dir artifacts --topic "ablation studies"
	mkdocs build --strict

report:
	actionlab report

smoke-api:
	uvicorn actionlab.api:app --host 0.0.0.0 --port 8000 --lifespan off & \
	pid=$$!; sleep 2; kill $$pid
