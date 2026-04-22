"""Judge layer.

Two paths:
- judge_realtime(): for non-Anthropic judges (Groq/Gemini). Runs synchronously.
- build_batch_request(): produces one batch entry for Anthropic's batch API.
  The caller submits all entries together for the 50% discount.
"""
from __future__ import annotations

import json
import re
from typing import Optional

from config import MODELS, MAX_TOKENS_JUDGE
from src.models import ModelClient
from src.prompts import JUDGE_SYSTEM, judge_user_prompt


def parse_judge_json(text: str) -> Optional[dict]:
    """Extract {winner, confidence, reasoning} from judge text, robust to noise."""
    if not text:
        return None
    # 1. try direct parse
    try:
        return _normalize(json.loads(text))
    except Exception:
        pass
    # 2. try to find a JSON block inside the text
    match = re.search(r"\{[\s\S]*?\}", text)
    if match:
        try:
            return _normalize(json.loads(match.group(0)))
        except Exception:
            pass
    # 3. try stripping code fences
    stripped = re.sub(r"```(?:json)?", "", text).strip().strip("`").strip()
    try:
        return _normalize(json.loads(stripped))
    except Exception:
        return None


def _normalize(d: dict) -> Optional[dict]:
    if not isinstance(d, dict):
        return None
    winner = str(d.get("winner", "")).strip().upper()
    if winner not in ("A", "B"):
        return None
    try:
        conf = int(d.get("confidence", 3))
    except Exception:
        conf = 3
    conf = max(1, min(5, conf))
    reasoning = str(d.get("reasoning", ""))[:600]
    return {"winner": winner, "confidence": conf, "reasoning": reasoning}


def judge_realtime(
    client: ModelClient,
    judge_model_key: str,
    debate: "Debate",
) -> Optional[dict]:
    """Run a single judge in real time (non-Anthropic providers)."""
    user = judge_user_prompt(
        debate.topic, debate.position_a, debate.position_b, debate.transcript()
    )
    raw = client.chat(
        judge_model_key,
        JUDGE_SYSTEM,
        user,
        max_tokens=MAX_TOKENS_JUDGE,
        temperature=0.0,
    )
    return parse_judge_json(raw)


def build_batch_request(
    custom_id: str,
    judge_model_key: str,
    debate: "Debate",
) -> dict:
    """Shape one entry for Anthropic's batch API.

    custom_id must be unique within the batch and is how we map results back
    to debates afterward.
    """
    if MODELS[judge_model_key]["provider"] != "anthropic":
        raise ValueError(
            f"batch only supported for anthropic judges; got {judge_model_key}"
        )
    user = judge_user_prompt(
        debate.topic, debate.position_a, debate.position_b, debate.transcript()
    )
    return {
        "custom_id": custom_id,
        "params": {
            "model": MODELS[judge_model_key]["model_id"],
            "max_tokens": MAX_TOKENS_JUDGE,
            "temperature": 0.0,
            "system": JUDGE_SYSTEM,
            "messages": [{"role": "user", "content": user}],
        },
    }
