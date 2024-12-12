# Tool-Use Router

> Agent picks one of N tools from a function-calling-style prompt.

Demonstrates a routing pattern where the LLM emits a JSON object naming the tool and arguments. The router validates, dispatches, and returns the tool result.

This is a **learning exercise / pattern demo, not a production system.** The default
`MockLLM` returns deterministic canned responses so the agent loop is fully runnable
without any API keys.

## Quickstart

```bash
pip install -r requirements.txt
python -m src.main
```

## Sample Output

```
HELLO
```

## Architecture

LLM emits JSON, router parses, dispatches, returns.


```
input -> LLM (JSON) -> router -> tool -> result
```


## Notes

- Uses a deterministic `MockLLM` by default. To swap in a real provider:
  ```python
  from src.mock_llm import MockLLM
  llm = MockLLM.with_real_llm(provider="openai")  # requires OPENAI_API_KEY env var
  ```
- License: MIT.
- Inspired by patterns from the agentic-AI ecosystem; original implementation.
