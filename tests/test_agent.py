"""Smoke tests for tool-use-router."""
from src.agent import RouterAgent
from src.mock_llm import MockLLM


def _agent():
    return RouterAgent(llm=MockLLM(seed=42))


def test_routes_to_uppercase():
    agent = _agent()
    _result = agent.run("shout hello")
    assert _result == 'HELLO'


def test_routes_to_reverse():
    agent = _agent()
    _result = agent.run("reverse it")
    assert _result == 'cba'


