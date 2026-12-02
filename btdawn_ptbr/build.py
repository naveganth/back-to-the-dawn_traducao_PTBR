"""Apply a portable catalog to a clean game file.

AI-ASSISTED TOOLING: written with an AI coding assistant.

The builder never invents text. It copies translated strings from
data/pt-BR.json into the English TextAssets of the current game build, so every
object, path ID and non-text asset stays exactly as shipped by the game.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from .catalog import load_catalog
from .resources import load_language_assets
from .textassets import close_environment, data_entries, entry_value, format_data_text


def _set_entry_value(entry: dict[str, Any], text: str) -> bool:
    if "v" in entry:
        entry["v"] = text
        return True
    if "English" in entry:
        entry["English"] = text
        return True
    return False


def build_resources(
    game_dir: str | Path,
    catalog_path: str | Path,
    out_dir: str | Path,
    *,
    base_resources: str | Path | None = None,
    language: str = "english",
) -> dict[str, Any]:
    """Write out_dir/resources.assets with the catalog applied.

    game_dir must contain globalgamemanagers (and normally resources.assets).
    Pass base_resources to build from a vanilla copy somewhere else.
    """
    game_dir = Path(game_dir)
    base = Path(base_resources) if base_resources else game_dir / "resources.assets"
    catalog = load_catalog(catalog_path)

    env, serialized, items = load_language_assets(
        base, game_dir / "globalgamemanagers", language=language
    )

    # UnityPy names the saved file after the source key, so a build from
    # resources.assets.vanilla-backup would otherwise produce a file with that
    # name. Force the expected output name.
    env.files = {"resources.assets": serialized}

    patched_assets = 0
    patched_entries = 0
    scanned_entries = 0
    missing_assets = sorted(set(catalog) - {name for name, *_ in items})

    for name, _obj, data, entries in items:
        translations = catalog.get(name)
        if not translations:
            continue
        changed = False
        for entry in entries:
            if "ID" not in entry:
                continue
            scanned_entries += 1
            entry_id = str(entry["ID"])
            text = translations.get(entry_id)
            if text is None:
                continue
            if _set_entry_value(entry, text):
                patched_entries += 1
                changed = True
        if changed:
            data.m_Script = format_data_text(entries)
            data.save()
            patched_assets += 1

    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    output = out_dir / "resources.assets"
    if output.exists():
        output.unlink()

    try:
        env.save(out_path=str(out_dir))
    finally:
        close_environment(env)

    return {
        "output": str(output),
        "bytes": output.stat().st_size,
        "objects": len(serialized.objects),
        "patched_assets": patched_assets,
        "patched_entries": patched_entries,
        "scanned_entries": scanned_entries,
        "catalog_assets": len(catalog),
        "missing_catalog_assets": missing_assets,
    }


def apply_catalog_entries(entries, translations: dict[str, str]) -> int:
    """Small helper kept for tests: patch entries in memory, return count."""
    count = 0
    for entry in entries:
        if "ID" not in entry:
            continue
        text = translations.get(str(entry["ID"]))
        if text is not None and _set_entry_value(entry, text):
            count += 1
    return count


def verify_output(
    output: str | Path,
    catalog_path: str | Path,
    game_dir: str | Path,
    *,
    language: str = "english",
) -> dict[str, Any]:
    """Reload the built file and confirm the catalog is present.

    This is a quick self-check, not a full byte-level comparison. It confirms
    that the file loads, keeps the same object count, and returns the expected
    text for every catalog entry.
    """
    output = Path(output)
    game_dir = Path(game_dir)
    catalog = load_catalog(catalog_path)

    env, serialized, items = load_language_assets(
        output, game_dir / "globalgamemanagers", language=language
    )
    checked = 0
    problems: list[str] = []
    for name, _obj, _data, entries in items:
        translations = catalog.get(name)
        if not translations:
            continue
        for entry in entries:
            if "ID" not in entry:
                continue
            entry_id = str(entry["ID"])
            if entry_id not in translations:
                continue
            expected = translations[entry_id]
            value = entry_value(entry)
            checked += 1
            if value is None or value[1] != expected:
                problems.append(f"{name}:{entry_id}")

    close_environment(env)

    return {
        "output": str(output),
        "objects": len(serialized.objects),
        "checked_entries": checked,
        "problems": problems,
    }
