"""RouterAgent — Picks 1-of-N tools per call."""
from __future__ import annotations

from dataclasses import dataclass

from src.tools import TOOLS


@dataclass
class RouterAgent:
    llm: object  # MockLLM or real-LLM wrapper

    def run(self, user_input: str) -> str:
        raw = self.llm.respond(f'Pick a tool for: {user_input}')
        import json
        try:
            call = json.loads(raw)
            return TOOLS[call['tool']](**call.get('args', {}))
        except Exception as e:
            return f'router error: {e}'
