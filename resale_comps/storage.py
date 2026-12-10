"""Local JSON storage for sold comparable sales."""

from __future__ import annotations

import json
import os
from typing import Any

DEFAULT_DB_PATH = os.path.join(os.getcwd(), "comps.json")


def load(path: str = DEFAULT_DB_PATH) -> list[dict[str, Any]]:
    """Load comps from the JSON database file.

    Returns an empty list when the file is missing or empty.
    """
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (json.JSONDecodeError, OSError):
        return []
    if not isinstance(data, list):
        return []
    return [item for item in data if isinstance(item, dict)]


def save(comps: list[dict[str, Any]], path: str = DEFAULT_DB_PATH) -> None:
    """Write comps to the JSON database file."""
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(comps, handle, indent=2, ensure_ascii=False)
        handle.write("\n")


def add_comp(
    comp: dict[str, Any], path: str = DEFAULT_DB_PATH
) -> list[dict[str, Any]]:
    """Append a comp record and persist the database."""
    comps = load(path)
    comps.append(comp)
    save(comps, path)
    return comps
