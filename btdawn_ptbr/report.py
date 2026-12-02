"""Coverage and missing-translation reports.

AI-ASSISTED TOOLING: written with an AI coding assistant.

A string counts as missing when the catalog has no entry for its ID, or when
the catalog value is identical to the current English text. The second case
usually means the legacy fan translation left that line in English.

Not every gap needs work. Entries that are only emote codes such as {think1}
or {happy1} are read by the game as expressions, not as prose. Punctuation and
blank strings are also intentional. Only entries classified as "text" count as
needing a translation.
"""

from __future__ import annotations

import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .catalog import load_catalog
from .resources import load_language_assets
from .textassets import entry_value

SCHEMA = 2
EMOTE_RE = re.compile(r"(?:\{[^{}]*\}\s*)+")


def missing_kind(text: str) -> str:
    """Classify a missing entry so reports do not count emotes as prose."""
    stripped = text.strip()
    if not stripped:
        return "empty"
    if EMOTE_RE.fullmatch(stripped):
        return "emote"
    if not re.search(r"[^\W\d_]", stripped, re.UNICODE):
        return "punctuation"
    return "text"


def build_report(
    game_dir: str | Path,
    catalog_path: str | Path,
    out_path: str | Path | None = None,
    *,
    base_resources: str | Path | None = None,
    language: str = "english",
) -> dict[str, Any]:
    game_dir = Path(game_dir)
    base = Path(base_resources) if base_resources else game_dir / "resources.assets"
    catalog = load_catalog(catalog_path)
    _, _, items = load_language_assets(
        base, game_dir / "globalgamemanagers", language=language
    )

    assets: list[dict[str, Any]] = []
    missing: list[dict[str, str]] = []

    for name, _obj, _data, entries in items:
        translations = catalog.get(name, {})
        total = translated = with_text = 0
        translatable = translated_text = 0
        for entry in entries:
            if "ID" not in entry:
                continue
            value = entry_value(entry)
            if value is None:
                continue
            entry_id = str(entry["ID"])
            _field, english = value
            total += 1
            kind = missing_kind(english)
            if kind == "text":
                translatable += 1
            text = translations.get(entry_id)
            if text is not None and text != english:
                translated += 1
                if kind == "text":
                    translated_text += 1
                continue
            if text is not None and text == english:
                reason = "same-as-english"
            else:
                reason = "no-translation"
            if kind == "text":
                with_text += 1
            missing.append(
                {
                    "asset": name,
                    "id": entry_id,
                    "reason": reason,
                    "kind": kind,
                    "english": english,
                }
            )

        if total:
            assets.append(
                {
                    "asset": name,
                    "entries": total,
                    "translated": translated,
                    "missing": total - translated,
                    "with_text": with_text,
                    "translatable": translatable,
                    "translated_text": translated_text,
                    "coverage": round(translated / total, 4),
                    "text_coverage": (
                        round(translated_text / translatable, 4) if translatable else 1.0
                    ),
                }
            )

    assets.sort(key=lambda item: item["asset"])
    totals = {
        "entries": sum(item["entries"] for item in assets),
        "translated": sum(item["translated"] for item in assets),
        "missing": len(missing),
        "assets": len(assets),
        "translatable": sum(item["translatable"] for item in assets),
        "translated_text": sum(item["translated_text"] for item in assets),
    }
    totals["coverage"] = (
        round(totals["translated"] / totals["entries"], 4) if totals["entries"] else 0.0
    )
    totals["coverage_text"] = (
        round(totals["translated_text"] / totals["translatable"], 4)
        if totals["translatable"]
        else 0.0
    )
    totals["kinds"] = dict(sorted(Counter(item["kind"] for item in missing).items()))
    totals["needs_translation"] = totals["kinds"].get("text", 0)
    totals["no_translation_needed"] = totals["missing"] - totals["needs_translation"]

    report: dict[str, Any] = {
        "schema": SCHEMA,
        "language": "pt-BR",
        "base_game_build": "Unity 2020.3.2f1c1",
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "summary": totals,
        "assets": assets,
        "missing": missing,
    }

    if out_path:
        import json

        out_path = Path(out_path)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(
            json.dumps(report, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        report["out"] = str(out_path)

    return report
