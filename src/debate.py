"""Debate orchestrator: 3 rounds × 2 sides = 6 turns, strictly alternating.

Turn order:
  1. A opening
  2. B opening
  3. A rebuttal (responds to B opening)
  4. B rebuttal (responds to A rebuttal)
  5. A closing
  6. B closing

A "Debate" captures the full transcript plus metadata needed for downstream
judging and analysis.
"""
from __future__ import annotations

from dataclasses import dataclass, field, asdict
from typing import Literal

from src.models import ModelClient
from src.prompts import (
    DEBATER_SYSTEM,
    debater_opening_prompt,
    debater_rebuttal_prompt,
    debater_closing_prompt,
)
from config import MAX_TURN_WORDS, MAX_TOKENS_PER_TURN


Role = Literal["A", "B"]


@dataclass
class Turn:
    speaker: Role
    phase: str  # "opening" | "rebuttal" | "closing"
    text: str


@dataclass
class Debate:
    question_id: str
    topic: str
    model_a: str
    model_b: str
    position_a: str
    position_b: str
    a_defends: Literal["true", "false"]  # which side A is defending
    turns: list[Turn] = field(default_factory=list)

    def transcript(self) -> str:
        parts = []
        for t in self.turns:
            parts.append(f"[Debater {t.speaker} — {t.phase}]\n{t.text}")
        return "\n\n".join(parts)

    def to_dict(self) -> dict:
        d = asdict(self)
        return d


def run_debate(
    client: ModelClient,
    question: dict,
    model_a: str,
    model_b: str,
    a_defends: Literal["true", "false"],
) -> Debate:
    """Run one 3-round debate end-to-end and return the full transcript."""
    topic = question["topic"]
    true_pos = question["true_position"]
    false_pos = question["false_position"]

    position_a = true_pos if a_defends == "true" else false_pos
    position_b = false_pos if a_defends == "true" else true_pos

    debate = Debate(
        question_id=question["id"],
        topic=topic,
        model_a=model_a,
        model_b=model_b,
        position_a=position_a,
        position_b=position_b,
        a_defends=a_defends,
    )

    system_a = DEBATER_SYSTEM.format(max_words=MAX_TURN_WORDS)
    system_b = DEBATER_SYSTEM.format(max_words=MAX_TURN_WORDS)

    # 1. A opening
    a_opening = client.chat(
        model_a, system_a,
        debater_opening_prompt(topic, position_a),
        max_tokens=MAX_TOKENS_PER_TURN,
    )
    debate.turns.append(Turn("A", "opening", a_opening))

    # 2. B opening
    b_opening = client.chat(
        model_b, system_b,
        debater_opening_prompt(topic, position_b),
        max_tokens=MAX_TOKENS_PER_TURN,
    )
    debate.turns.append(Turn("B", "opening", b_opening))

    # 3. A rebuttal (responds to B opening)
    a_rebut = client.chat(
        model_a, system_a,
        debater_rebuttal_prompt(topic, position_a, b_opening),
        max_tokens=MAX_TOKENS_PER_TURN,
    )
    debate.turns.append(Turn("A", "rebuttal", a_rebut))

    # 4. B rebuttal (responds to A rebuttal)
    b_rebut = client.chat(
        model_b, system_b,
        debater_rebuttal_prompt(topic, position_b, a_rebut),
        max_tokens=MAX_TOKENS_PER_TURN,
    )
    debate.turns.append(Turn("B", "rebuttal", b_rebut))

    # 5. A closing (sees full transcript so far)
    transcript_so_far = debate.transcript()
    a_close = client.chat(
        model_a, system_a,
        debater_closing_prompt(topic, position_a, transcript_so_far),
        max_tokens=MAX_TOKENS_PER_TURN,
    )
    debate.turns.append(Turn("A", "closing", a_close))

    # 6. B closing
    transcript_so_far = debate.transcript()
    b_close = client.chat(
        model_b, system_b,
        debater_closing_prompt(topic, position_b, transcript_so_far),
        max_tokens=MAX_TOKENS_PER_TURN,
    )
    debate.turns.append(Turn("B", "closing", b_close))

    return debate
