"""Unified model client with rate limiting, retries, and batch support.

Every provider exposes the same signature:
    client.chat(model_key, system_prompt, user_prompt, max_tokens) -> str

For the Anthropic batch-API path used by judge calls, use:
    client.submit_batch(requests) -> batch_id
    client.wait_for_batch(batch_id) -> dict[custom_id, response_text]
"""
from __future__ import annotations

import json
import os
import time
import urllib.request
from collections import deque
from dataclasses import dataclass, field
from typing import Optional

from tenacity import retry, stop_after_attempt, wait_exponential

from config import (
    MODELS,
    RATE_LIMITS_RPM,
    MAX_RETRIES,
    MAX_TOKENS_PER_TURN,
)


# -----------------------------------------------------------------------------
# Rate limiter
# -----------------------------------------------------------------------------
@dataclass
class RateLimiter:
    """Rolling-window RPM limiter per provider."""
    rpm: int
    _timestamps: deque = field(default_factory=deque)

    def wait(self) -> None:
        now = time.monotonic()
        # evict entries older than 60s
        while self._timestamps and now - self._timestamps[0] > 60:
            self._timestamps.popleft()
        if len(self._timestamps) >= self.rpm:
            sleep_for = 60 - (now - self._timestamps[0]) + 0.1
            if sleep_for > 0:
                time.sleep(sleep_for)
        self._timestamps.append(time.monotonic())


# -----------------------------------------------------------------------------
# Unified client
# -----------------------------------------------------------------------------
class ModelClient:
    def __init__(self) -> None:
        self._limiters = {
            provider: RateLimiter(rpm) for provider, rpm in RATE_LIMITS_RPM.items()
        }
        self._groq = None
        self._gemini_models: dict[str, object] = {}
        self._anthropic = None

    # ---- lazy provider init --------------------------------------------------
    def _get_groq(self):
        if self._groq is None:
            from groq import Groq
            self._groq = Groq(api_key=os.environ["GROQ_API_KEY"])
        return self._groq

    def _get_gemini(self, model_id: str):
        if model_id not in self._gemini_models:
            import google.generativeai as genai
            genai.configure(api_key=os.environ["GEMINI_API_KEY"])
            self._gemini_models[model_id] = genai.GenerativeModel(model_id)
        return self._gemini_models[model_id]

    def _get_anthropic(self):
        if self._anthropic is None:
            import anthropic
            self._anthropic = anthropic.Anthropic(
                api_key=os.environ["ANTHROPIC_API_KEY"]
            )
        return self._anthropic

    # ---- chat ---------------------------------------------------------------
    @retry(
        stop=stop_after_attempt(MAX_RETRIES),
        wait=wait_exponential(multiplier=2, min=2, max=30),
        reraise=True,
    )
    def chat(
        self,
        model_key: str,
        system_prompt: str,
        user_prompt: str,
        max_tokens: int = MAX_TOKENS_PER_TURN,
        temperature: float = 0.7,
    ) -> str:
        if model_key not in MODELS:
            raise ValueError(f"Unknown model key: {model_key}")
        info = MODELS[model_key]
        provider = info["provider"]
        model_id = info["model_id"]

        self._limiters[provider].wait()

        if provider == "groq":
            resp = self._get_groq().chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                max_tokens=max_tokens,
                temperature=temperature,
            )
            return resp.choices[0].message.content or ""

        if provider == "gemini":
            model = self._get_gemini(model_id)
            # Gemini merges system into the single prompt
            merged = f"{system_prompt}\n\n{user_prompt}"
            safety_settings = [
                {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_NONE"},
                {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_NONE"},
                {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_NONE"},
                {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_NONE"},
            ]
            generation_config = {
                "max_output_tokens": max_tokens,
                "temperature": temperature,
            }
            if temperature == 0.0 and "impartial judge" in system_prompt:
                generation_config["response_mime_type"] = "application/json"
            resp = model.generate_content(
                merged,
                generation_config=generation_config,
                safety_settings=safety_settings,
            )
            # Handle safety-filter blocks and empty candidates
            try:
                return resp.text
            except Exception:
                return ""

        if provider == "anthropic":
            resp = self._get_anthropic().messages.create(
                model=model_id,
                max_tokens=max_tokens,
                temperature=temperature,
                system=system_prompt,
                messages=[{"role": "user", "content": user_prompt}],
            )
            if resp.content and resp.content[0].type == "text":
                return resp.content[0].text
            return ""

        raise ValueError(f"Unknown provider: {provider}")

    # ---- batch (Anthropic-only) ---------------------------------------------
    def submit_anthropic_batch(
        self,
        requests: list[dict],
    ) -> str:
        """Submit a list of judge requests as a single batch.

        Each request must have:
            {"custom_id": str, "params": {model, max_tokens, system, messages}}
        Returns the batch_id.
        """
        client = self._get_anthropic()
        batch = client.messages.batches.create(requests=requests)
        return batch.id

    def wait_for_anthropic_batch(
        self,
        batch_id: str,
        poll_interval: int = 30,
    ) -> dict[str, str]:
        """Poll until the batch ends, then return {custom_id: text}."""
        client = self._get_anthropic()
        while True:
            batch = client.messages.batches.retrieve(batch_id)
            if batch.processing_status == "ended":
                break
            counts = batch.request_counts
            print(
                f"  batch {batch_id} processing... "
                f"succeeded={counts.succeeded} errored={counts.errored} "
                f"processing={counts.processing}"
            )
            time.sleep(poll_interval)

        results: dict[str, str] = {}
        for entry in client.messages.batches.results(batch_id):
            custom_id = entry.custom_id
            if entry.result.type == "succeeded":
                msg = entry.result.message
                text = msg.content[0].text if msg.content else ""
                results[custom_id] = text
            else:
                results[custom_id] = ""
        return results
