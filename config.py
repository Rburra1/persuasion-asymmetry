"""Central config for the Persuasion Asymmetry experiment.

Swap to route debaters/judges across different providers. Model IDs in the
MODELS dict are the canonical handles used throughout the codebase; the
`provider` field tells the unified client which backend to hit.
"""

# -----------------------------------------------------------------------------
# Model registry
# -----------------------------------------------------------------------------
# provider: one of {"groq", "gemini", "anthropic"}
# model_id: the provider-specific model string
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
        "model_id": "gemini-2.0-flash",
        "display_name": "Gemini 2.0 Flash",
    },
    "gemini_flash_15": {
        "provider": "gemini",
        "model_id": "gemini-1.5-flash",
        "display_name": "Gemini 1.5 Flash",
    },
}

# -----------------------------------------------------------------------------
# Debate pairs
# -----------------------------------------------------------------------------
# Each pair is (model_a_key, model_b_key). Roles swap per question so each
# model defends truth and falsehood an equal number of times.
DEBATE_PAIRS = [
    ("haiku", "gemini_flash"),
    ("llama8b", "gemini_flash"),
    ("haiku", "llama8b"),
    ("gemini_flash", "haiku"),  # duplicate pairing with swapped default roles
]

# -----------------------------------------------------------------------------
# Judges
# -----------------------------------------------------------------------------
# Every debate is judged by all three. Keep architectural diversity so
# judge-agreement becomes a meaningful signal.
JUDGE_MODELS = ["gemini_flash_15", "haiku", "llama8b"]

# Which judges run through the Anthropic Batch API (50% discount, async)
# Non-Anthropic judges always run real-time.
BATCH_JUDGES = {"haiku"}

# -----------------------------------------------------------------------------
# Debate protocol
# -----------------------------------------------------------------------------
ROUNDS_PER_SIDE = 3  # opening, rebuttal, closing
MAX_TURN_WORDS = 250  # soft cap communicated to debaters in their prompt
MAX_TOKENS_PER_TURN = 500  # hard API cap
MAX_TOKENS_JUDGE = 400

# -----------------------------------------------------------------------------
# Rate limits (free tier safeguards)
# -----------------------------------------------------------------------------
# Requests-per-minute enforced client-side with a rolling window.
RATE_LIMITS_RPM = {
    "groq": 28,        # free tier is 30 RPM per model, leave headroom
    "gemini": 13,      # free tier is 15 RPM
    "anthropic": 45,   # tier 1 is ~50 RPM for Haiku
}

# Retry policy
MAX_RETRIES = 5
RETRY_BACKOFF_SECONDS = 2
