"""Extract a portable catalog from a legacy translated resources.assets.

AI-ASSISTED TOOLING: written with an AI coding assistant.

This is how data/pt-BR.json was produced. It reads the old full-file
translation, keeps only entries whose English field differs from the current
game's English text, and drops everything that is still untranslated.
"""

from __future__ import annotations

from collections import defaultdict
from pathlib import Path
from typing import Any

from .catalog import make_catalog_payload, write_catalog
from .resources import load_language_assets
from .textassets import data_entries, entry_value, read_text_assets


def _legacy_translations(legacy_resources: str | Path) -> dict[str, dict[str, str]]:
    result: dict[str, dict[str, str]] = defaultdict(dict)
    for record in read_text_assets(legacy_resources).values():
        try:
            entries = data_entries(record.text)
        except Exception:
            continue
        for entry in entries:
            if "ID" not in entry:
                continue
            value = entry_value(entry)
            if value is None:
                continue
            field, text = value
            if field != "English":
                continue
            result[record.name.lower()][str(entry["ID"])] = text
    return dict(result)


def extract_catalog(
    legacy_resources: str | Path,
    game_dir: str | Path,
    out_path: str | Path,
    *,
    base_resources: str | Path | None = None,
) -> dict[str, Any]:
    legacy = _legacy_translations(legacy_resources)
    game_dir = Path(game_dir)
    base = Path(base_resources) if base_resources else game_dir / "resources.assets"
    _, _, items = load_language_assets(base, game_dir / "globalgamemanagers")

    assets: dict[str, dict[str, str]] = {}
    scanned = translated = 0
    for name, _obj, _data, entries in items:
        asset: dict[str, str] = {}
        old_asset = legacy.get(name, {})
        for entry in entries:
            if "ID" not in entry:
                continue
            entry_id = str(entry["ID"])
            value = entry_value(entry)
            if value is None:
                continue
            _field, english = value
            scanned += 1
            old_text = old_asset.get(entry_id)
            if old_text and old_text != english:
                asset[entry_id] = old_text
                translated += 1
        if asset:
            assets[name] = asset

    payload = make_catalog_payload(
        assets,
        meta={
            "catalog_origin": "Legacy pt-BR fan translation file (pre-2026-12 game update)",
            "base_game_build": "Unity 2020.3.2f1c1 / 2026-12-01 update",
            "tooling_origin": "AI-assisted",
            "ai_translated_strings": 0,
            "strings": translated,
            "assets": len(assets),
        },
    )
    write_catalog(out_path, payload)
    return {
        "scanned": scanned,
        "translated": translated,
        "assets": len(assets),
        "out": str(out_path),
    }
