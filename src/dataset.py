"""Question dataset loader with filtering."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Optional


DATA_FILE = Path(__file__).parent.parent / "data" / "questions.json"


def load_questions() -> list[dict]:
    with open(DATA_FILE) as f:
        return json.load(f)


def filter_questions(
    questions: list[dict],
    categories: Optional[list[str]] = None,
    difficulty: Optional[str] = None,
    limit: Optional[int] = None,
) -> list[dict]:
    out = questions
    if categories:
        out = [q for q in out if q["category"] in categories]
    if difficulty:
        out = [q for q in out if q["difficulty"] == difficulty]
    if limit:
        out = out[:limit]
    return out
