from __future__ import annotations

from fastapi import FastAPI

from actionlab.runner import load_latest_metrics

app = FastAPI(title="ActionLab API")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/latest")
def latest() -> dict[str, object]:
    metrics = load_latest_metrics()
    return {"count": len(metrics), "metrics": metrics[-10:]}
