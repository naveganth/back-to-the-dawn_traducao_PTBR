"""ResourceManager path helpers.

AI-ASSISTED TOOLING: written with an AI coding assistant.

The language TextAssets in resources.assets are addressed by paths stored in
globalgamemanagers, for example:

    config/language/english/task_des
    config/language/gm_lang

This module resolves those paths to path IDs inside resources.assets, so the
builder does not have to guess which of the nine language copies is English.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import UnityPy


def _container_items(container: Any):
    for item in container:
        # UnityPy returns (key, PPtr) pairs.
        yield item[0], item[1]


def _target_name(serialized, pptr) -> str:
    file_id = int(getattr(pptr, "file_id", 0))
    if file_id == 0:
        return Path(serialized.name).name
    return Path(serialized.externals[file_id - 1].path).name


def language_asset_paths(
    globalgamemanagers: str | Path,
    language: str = "english",
    include_gm_lang: bool = True,
) -> dict[str, int]:
    """Map lower-case asset name -> path ID for one language."""
    env = UnityPy.load(str(globalgamemanagers))
    files = list(env.files.values())
    if len(files) != 1:
        raise ValueError(f"Expected one serialized file in {globalgamemanagers}")
    serialized = files[0]

    manager = None
    for obj in serialized.objects.values():
        if obj.type.name == "ResourceManager":
            manager = obj.read()
            break
    if manager is None:
        raise ValueError("ResourceManager not found in globalgamemanagers")

    result: dict[str, int] = {}
    for key, pptr in _container_items(manager.m_Container):
        parts = key.split("/")
        if len(parts) < 3 or parts[0] != "config" or parts[1] != "language":
            continue
        if len(parts) == 4 and parts[2] == language:
            name = parts[3]
        elif include_gm_lang and len(parts) == 3 and parts[2] == "gm_lang":
            name = parts[2]
        else:
            continue
        if _target_name(serialized, pptr) != "resources.assets":
            continue
        result[name.lower()] = int(pptr.path_id)
    return result


def load_language_assets(
    resources_assets: str | Path,
    globalgamemanagers: str | Path,
    language: str = "english",
):
    """Load one language's TextAssets.

    Returns (environment, serialized_file, items), where each item is:
    (lower_case_name, object_reader, parsed_object, data_entries).
    """
    from .textassets import TEXT_ASSET_TYPE, data_entries

    env = UnityPy.load(str(resources_assets))
    files = list(env.files.values())
    if len(files) != 1:
        raise ValueError(f"Expected one serialized file in {resources_assets}")
    serialized = files[0]
    targets = language_asset_paths(globalgamemanagers, language=language)

    items = []
    for name, path_id in sorted(targets.items()):
        obj = serialized.objects.get(path_id)
        if obj is None:
            raise ValueError(f"{name}: path ID {path_id} not found in resources.assets")
        if obj.type.name != TEXT_ASSET_TYPE:
            raise ValueError(
                f"{name}: path ID {path_id} is {obj.type.name}, not TextAsset"
            )
        data = obj.read()
        items.append((name, obj, data, data_entries(data.m_Script)))
    return env, serialized, items
