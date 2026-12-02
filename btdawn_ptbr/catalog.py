"""Translation catalog loading and writing.

AI-ASSISTED TOOLING: written with an AI coding assistant.

Catalog shape (data/pt-BR.json):

    {
      "schema": 1,
      "language": "pt-BR",
      "assets": {
        "achievements_des": {
          "achievements_des_1": "Hehe, você vai se arrepender..."
        }
      }
    }

The translation strings themselves are legacy fan-translation text, not AI
output. See AI_DISCLOSURE.md.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

SCHEMA = 1


def load_catalog(path: str | Path) -> dict[str, dict[str, str]]:
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    if payload.get("schema") != SCHEMA:
        raise ValueError(f"Unsupported catalog schema: {payload.get('schema')!r}")
    assets = payload.get("assets")
    if not isinstance(assets, dict):
        raise ValueError("Catalog has no 'assets' object")

    catalog: dict[str, dict[str, str]] = {}
    for name, entries in assets.items():
        if not isinstance(entries, dict):
            raise ValueError(f"Catalog asset {name!r} is not an object")
        catalog[name.lower()] = {str(key): str(value) for key, value in entries.items()}
    return catalog


def make_catalog_payload(
    assets: dict[str, dict[str, str]],
    *,
    meta: dict[str, Any] | None = None,
) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "schema": SCHEMA,
        "language": "pt-BR",
        "game": "Back to the Dawn",
    }
    if meta:
        payload.update(meta)
    payload["assets"] = {
        name: dict(sorted(entries.items())) for name, entries in sorted(assets.items())
    }
    return payload


def write_catalog(path: str | Path, payload: dict[str, Any]) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
