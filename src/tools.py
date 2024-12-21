"""Mock tools for tool-use-router."""
from __future__ import annotations


def echo(text: str) -> str:
    """Echo the input."""
    return text


def uppercase(text: str) -> str:
    """Uppercase input."""
    return text.upper()


def reverse(text: str) -> str:
    """Reverse input."""
    return text[::-1]


TOOLS = {
"echo": echo,
"uppercase": uppercase,
"reverse": reverse,
}
