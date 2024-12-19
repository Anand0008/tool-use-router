"""Deterministic mock LLM for tool-use-router.

Canned responses are matched by prompt substring. If no rule matches, falls back to
``DEFAULT_RESPONSE``. A real LLM can be swapped in via :meth:`MockLLM.with_real_llm`.
"""
from __future__ import annotations

import json
import random
from dataclasses import dataclass, field
from pathlib import Path

DEFAULT_RESPONSE = "{\"tool\": \"echo\", \"args\": {\"text\": \"...\"}}"

CANNED_RULES: list[tuple[str, str]] = [
("shout", "{\"tool\": \"uppercase\", \"args\": {\"text\": \"hello\"}}"),
("reverse", "{\"tool\": \"reverse\", \"args\": {\"text\": \"abc\"}}"),
]


@dataclass
class MockLLM:
    seed: int = 0
    log_path: Path | None = None
    _rng: random.Random = field(init=False)
    _call_count: int = field(default=0, init=False)

    def __post_init__(self) -> None:
        self._rng = random.Random(self.seed)

    def respond(self, prompt: str) -> str:
        self._call_count += 1
        chosen = DEFAULT_RESPONSE
        for substring, response in CANNED_RULES:
            if substring.lower() in prompt.lower():
                chosen = response
                break
        if self.log_path is not None:
            self.log_path.parent.mkdir(parents=True, exist_ok=True)
            with self.log_path.open("a", encoding="utf-8") as f:
                f.write(json.dumps({"prompt": prompt, "response": chosen}) + "\n")
        return chosen

    @classmethod
    def with_real_llm(cls, provider: str):
        """Return a wrapper that calls a real provider when available."""
        if provider == "openai":
            import os
            if not os.environ.get("OPENAI_API_KEY"):
                raise RuntimeError("OPENAI_API_KEY not set")
            try:
                from openai import OpenAI
            except ImportError as e:
                raise RuntimeError("`pip install openai` to use real LLM") from e
            client = OpenAI()
            def _call(prompt: str) -> str:
                r = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[{"role": "user", "content": prompt}],
                )
                return r.choices[0].message.content or ""
            class _Wrapper:
                def respond(self, prompt: str) -> str: return _call(prompt)
            return _Wrapper()
        raise ValueError(f"unsupported provider: {provider}")

    @property
    def call_count(self) -> int:
        return self._call_count
