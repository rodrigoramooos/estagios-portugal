"""Shared helpers for loading programme entries."""
from __future__ import annotations

import datetime as dt
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "programmes"
SCHEMA_PATH = ROOT / "schema" / "programme.schema.json"


def load_schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


def programme_files() -> list[Path]:
    return sorted(p for p in DATA_DIR.glob("*.y*ml") if not p.name.startswith("_"))


def _normalise(value):
    """YAML turns 2027-03-01 into a date object; keep everything as strings."""
    if isinstance(value, (dt.date, dt.datetime)):
        return value.isoformat()[:10]
    if isinstance(value, list):
        return [_normalise(v) for v in value]
    if isinstance(value, dict):
        return {k: _normalise(v) for k, v in value.items()}
    return value


def load_entry(path: Path) -> dict:
    with path.open(encoding="utf-8") as f:
        data = yaml.safe_load(f)
    return _normalise(data) if isinstance(data, dict) else data


def parse_date(value: str | None) -> dt.date | None:
    return dt.date.fromisoformat(value) if value else None


def today() -> dt.date:
    return dt.date.today()
