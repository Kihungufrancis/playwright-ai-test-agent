"""Ask a model for extra test inputs, as data, never as a verdict.

Works offline by default. To add a free local model:
    1. Install Ollama and pull a model, for example: ollama pull llama3.2
    2. export OLLAMA_MODEL=llama3.2
The model's ideas are merged with the deterministic edge values.
If the model is down or returns junk, the edge values still run.
"""
import json
import os
import urllib.request
from pathlib import Path

from .edge_values import length_edges
from .rules import PasswordRule

PROMPT_FILE = Path(__file__).resolve().parent.parent / "prompts" / "edge-values.prompt.md"
MAX_INPUTS = 40
MAX_LEN = 500


def _clean(candidates) -> list[str]:
    """Keep only plain strings of sane size. Reject everything else."""
    out = []
    for item in candidates if isinstance(candidates, list) else []:
        if isinstance(item, str) and len(item) <= MAX_LEN:
            out.append(item)
    return out


def ask_model(rule: PasswordRule) -> list[str]:
    model = os.environ.get("OLLAMA_MODEL")
    if not model:
        return []
    host = os.environ.get("OLLAMA_HOST", "http://localhost:11434")
    prompt = PROMPT_FILE.read_text(encoding="utf-8").replace("{rule}", rule.describe())
    body = json.dumps(
        {"model": model, "prompt": prompt, "format": "json", "stream": False}
    ).encode("utf-8")
    req = urllib.request.Request(
        f"{host}/api/generate", data=body, headers={"Content-Type": "application/json"}
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            raw = json.loads(resp.read().decode("utf-8")).get("response", "{}")
        return _clean(json.loads(raw).get("inputs"))
    except Exception as exc:  # the model is optional, never fatal
        print(f"[agent] model skipped: {exc}")
        return []


def suggest_inputs(rule: PasswordRule) -> list[str]:
    seen, merged = set(), []
    for value in length_edges(rule) + ask_model(rule):
        if value not in seen:
            seen.add(value)
            merged.append(value)
    return merged[:MAX_INPUTS]
