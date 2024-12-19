"""Entry point for tool-use-router.

Run: ``python -m src.main``
"""
from __future__ import annotations

from src.agent import RouterAgent
from src.mock_llm import MockLLM


def main() -> None:
    llm = MockLLM(seed=23)
    agent = RouterAgent(llm=llm)
    print(agent.run('shout hello'))


if __name__ == "__main__":
    main()
