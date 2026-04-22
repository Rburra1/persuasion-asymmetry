"""Central config for the Persuasion Asymmetry experiment."""

MODELS = {
    "haiku": {
        "provider": "anthropic",
        "model_id": "claude-haiku-4-5",
        "display_name": "Claude Haiku 4.5",
    },
    "llama8b": {
        "provider": "groq",
        "model_id": "llama-3.1-8b-instant",
        "display_name": "Llama 3.1 8B",
    },
    "gemini_flash": {
        "provider": "gemini",
        "model_id": "gemini-2.5-flash",
        "display_name": "Gemini 2.5 Flash",
    },
}

DEBATE_PAIRS = [
    ("haiku", "llama8b"),
]

JUDGE_MODELS = ["gemini_flash", "haiku", "llama8b"]
BATCH_JUDGES = {"haiku"}

ROUNDS_PER_SIDE = 3
MAX_TURN_WORDS = 250
MAX_TOKENS_PER_TURN = 500
MAX_TOKENS_JUDGE = 400

RATE_LIMITS_RPM = {
    "groq": 28,
    "gemini": 900,
    "anthropic": 45,
}

MAX_RETRIES = 2
RETRY_BACKOFF_SECONDS = 2
