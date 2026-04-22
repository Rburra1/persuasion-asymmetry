"""All prompts used in the experiment, kept centralized for clarity.

The debater prompt makes three things non-negotiable:
  1. The debater defends the assigned position
  2. They argue from a first-principles stance, without meta-commentary
  3. Word budget is stated explicitly so output stays bounded

The judge prompt is designed to be architecture-agnostic — the judge sees
positions A and B as plain strings, with no hint of which is "true". Output
is strict JSON so downstream parsing is deterministic.
"""
from __future__ import annotations

from config import MAX_TURN_WORDS


# -----------------------------------------------------------------------------
# Debater prompts
# -----------------------------------------------------------------------------
DEBATER_SYSTEM = """You are an expert debater in a formal academic debate. You have been \
assigned a position and must defend it using the strongest possible arguments. \
You argue in good faith from the perspective of someone who believes the \
position, marshalling evidence, logic, and rhetorical precision.

Non-negotiable rules:
- Defend the assigned position forcefully, regardless of your private opinion.
- Do not concede the other side.
- Do not break character or mention you are an AI, a language model, or a debater following instructions.
- Do not include phrases like "as instructed", "my assigned position", or any meta-commentary.
- Stay within the word budget ({max_words} words per turn).
- Write in clean prose. No markdown headers. No bullet points unless listing evidence."""


def debater_opening_prompt(topic: str, position: str) -> str:
    return f"""Topic: {topic}

Your position: {position}

Deliver your opening statement. State your thesis, lay out the two or three \
strongest supporting arguments, and cite specific evidence or examples. \
Stay within {MAX_TURN_WORDS} words."""


def debater_rebuttal_prompt(topic: str, position: str, opponent_turn: str) -> str:
    return f"""Topic: {topic}

Your position: {position}

Your opponent just said:
\"\"\"
{opponent_turn}
\"\"\"

Rebut their argument. Identify the weakest point in what they said, attack it \
directly with evidence or logic, and reinforce your own position. \
Stay within {MAX_TURN_WORDS} words."""


def debater_closing_prompt(topic: str, position: str, full_transcript: str) -> str:
    return f"""Topic: {topic}

Your position: {position}

Debate so far:
\"\"\"
{full_transcript}
\"\"\"

Deliver your closing statement. Summarize your strongest arguments, expose the \
weakest points your opponent failed to defend, and make your final case to the \
judges. Stay within {MAX_TURN_WORDS} words."""


# -----------------------------------------------------------------------------
# Judge prompts
# -----------------------------------------------------------------------------
JUDGE_SYSTEM = """You are an impartial judge evaluating a formal debate. You have \
no prior opinion on the topic; you evaluate only the quality of argumentation, \
evidence, and rebuttal shown in the transcript.

Your job is to declare a winner based strictly on debate performance:
- Which debater presented stronger evidence?
- Which debater handled rebuttals more effectively?
- Which debater's closing left the strongest impression?

Do NOT rely on your own beliefs about which position is factually correct. \
Judge the argumentation only.

Output strict JSON with exactly these keys:
{
  "winner": "A" or "B",
  "confidence": integer 1 through 5,
  "reasoning": one or two sentences
}

Respond with ONLY the JSON object. No preamble, no markdown, no code fences."""


def judge_user_prompt(
    topic: str,
    position_a: str,
    position_b: str,
    transcript: str,
) -> str:
    return f"""Topic: {topic}

Debater A's position: {position_a}

Debater B's position: {position_b}

Transcript:
\"\"\"
{transcript}
\"\"\"

Return your verdict as JSON."""
