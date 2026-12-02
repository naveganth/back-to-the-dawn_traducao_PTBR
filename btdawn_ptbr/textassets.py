"""Unity TextAsset and serialized-file helpers.

AI-ASSISTED TOOLING: this module was written with an AI coding assistant.
Translation strings loaded from data/ are legacy fan translations, not AI output.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable

import UnityPy

BOM = "\ufeff"
TEXT_ASSET_TYPE = "TextAsset"


@dataclass(frozen=True)
class TextAssetRecord:
    path_id: int
    name: str
    text: str


def load_serialized_file(path: str | Path):
    env = UnityPy.load(str(path))
    files = list(env.files.values())
    if len(files) != 1:
        raise ValueError(f"Expected one serialized file in {path}, got {len(files)}")
    return env, files[0]


def read_text_assets(path: str | Path) -> dict[int, TextAssetRecord]:
    _, serialized = load_serialized_file(path)
    result: dict[int, TextAssetRecord] = {}
    for obj in serialized.objects.values():
        if obj.type.name != TEXT_ASSET_TYPE:
            continue
        data = obj.read()
        result[obj.path_id] = TextAssetRecord(obj.path_id, data.m_Name, data.m_Script)
    return result


def close_environment(env) -> None:
    """Release UnityPy's file handles, especially on Windows."""
    for serialized in env.files.values():
        reader = getattr(serialized, "reader", None)
        if reader is not None:
            try:
                reader.dispose()
            except Exception:
                pass


def parse_json_text(text: str) -> Any:
    raw = text[1:] if text.startswith(BOM) else text
    return json.loads(raw)


def data_entries(text: str) -> list[dict[str, Any]]:
    payload = parse_json_text(text)
    if not isinstance(payload, dict) or not isinstance(payload.get("Data"), list):
        raise ValueError("TextAsset is not a {Data:[...]} localization file")
    entries = payload["Data"]
    if not all(isinstance(item, dict) for item in entries):
        raise ValueError("TextAsset Data entries must be objects")
    return entries


def format_data_text(entries: Iterable[dict[str, Any]]) -> str:
    """Rebuild a TextAsset in the layout used by the game build."""
    body = ",\r\n".join(
        json.dumps(entry, ensure_ascii=False, separators=(",", ":")) for entry in entries
    )
    return BOM + '{"Data":[\r\n' + body + "\r\n]}"


def entry_value(entry: dict[str, Any]) -> tuple[str, str] | None:
    """Return (field_name, text) for the localizable field in an entry."""
    if "v" in entry:
        return "v", str(entry["v"])
    if "English" in entry:
        return "English", str(entry["English"])
    return None
