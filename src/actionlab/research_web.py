from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

import requests


def build_tavily_payload(topic: str, max_results: int = 5) -> dict[str, Any]:
    return {
        "query": f"machine learning ablation studies {topic}",
        "search_depth": "advanced",
        "max_results": max_results,
    }


def fetch_sources(topic: str, output_dir: str | Path = "artifacts") -> list[dict[str, Any]]:
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "sources.json"

    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        sample = Path("data/sample/sources_seed.json")
        payload = json.loads(sample.read_text(encoding="utf-8"))
        target.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        return payload

    response = requests.post(
        "https://api.tavily.com/search",
        json={**build_tavily_payload(topic), "api_key": api_key},
        timeout=30,
    )
    response.raise_for_status()
    data = response.json().get("results", [])
    target.write_text(json.dumps(data, indent=2), encoding="utf-8")
    return data
