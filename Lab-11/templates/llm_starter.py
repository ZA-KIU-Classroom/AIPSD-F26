"""Lab 11 starter: the adapter. The only file that talks to a supplier, for every path in the table.

Copy this file to src/llm.py in your team repo. It already works. It needs src/providers.py
(templates/providers_starter.py) and, for live calls, `pip install openai`. Change the lines marked ADAPT.

    ask(path, messages, tools=None, timeout=None)  one model turn on a named path. Returns
                                                  {"content", "tool_calls", "usage", "path", "model"}
    one_call(messages, tools, timeout=, model=)   Lab 8's signature, kept so your router and judge
                                                  keep working. `model` now carries a PATH name
    TEMPORARY                                     the supplier errors worth a retry. Import them
                                                  from here, never from the supplier's library

Your Lab 8 router and Lab 9 judge change in a few lines each, and nothing else:
    src/router.py   from src.one_call import one_call    ->  from src.llm import one_call
                                                             from src.providers import DEFAULT
                    "chat": ["google/...", "anthropic/..."]  ->  "chat": [DEFAULT] + [p for p in ("cheap", "backup") if p != DEFAULT]
    evals/judge.py  from src.one_call import one_call    ->  from src.llm import one_call
                    JUDGE_MODEL = "anthropic/..."        ->  JUDGE_MODEL = "judge"
The chain starts on DEFAULT, so one setting (CAMPUSPULSE_PATH=backup) moves your whole product.
Then delete src/one_call.py. Its job is done here, for every supplier.

Every call writes one line to logs/usage.jsonl with its path, model, tokens, cost and wait.
That line is how you know which price you paid when the fallback answered.

LLM_OFFLINE=1 answers every call with a stand-in: no key, no network, no cost. Use it to check
the wiring and in tests. It is not a model: never quote a score measured with it.

The CampusPulse version (with JSON replies, embeddings, streaming and voice): Lab-11/examples/campuspulse-portable/src/llm.py
"""
from __future__ import annotations

import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path

from src import providers                       # ADAPT 1: where your table lives, if not src/providers.py

OFFLINE = os.environ.get("LLM_OFFLINE") == "1"
LOG = Path(os.environ.get("LLM_USAGE_LOG", "logs/usage.jsonl"))
_clients: dict[str, object] = {}                # one client per supplier, built on first use

try:                                            # the supplier's error classes stay at the edge
    from openai import APIConnectionError, APITimeoutError, InternalServerError, RateLimitError
    TEMPORARY = (TimeoutError, ConnectionError, APITimeoutError, APIConnectionError,
                 RateLimitError, InternalServerError)
except ImportError:                             # offline, no SDK installed: only Python's own
    TEMPORARY = (TimeoutError, ConnectionError)


def client_for(path: str | None = None):
    url, key, _model = providers.where(path)
    if not key:
        raise RuntimeError(f"{providers.key_name(path)} is not set. Put it in .env, and its name in .env.example")
    if url not in _clients:
        from openai import OpenAI               # every supplier in the table speaks this format
        _clients[url] = OpenAI(base_url=url, api_key=key)
    return _clients[url]


def ask(path: str | None, messages: list[dict], tools: list[dict] | None = None,
        timeout: float | None = None) -> dict:
    path = path or providers.DEFAULT
    model = providers.where(path)[2]
    started = time.perf_counter()
    if OFFLINE:
        last = next((m.get("content") or "" for m in reversed(messages) if m.get("role") == "user"), "")
        reply = {"content": f"(offline stand-in, path {path}) {str(last)[:200]}", "tool_calls": []}
        tokens_in, tokens_out = sum(len(str(m.get("content") or "").split()) for m in messages), 12
        return _logged(reply, path, "offline", tokens_in, tokens_out, started)
    client = client_for(path)
    api = client.with_options(timeout=timeout, max_retries=0) if timeout else client   # the router owns retries
    resp = api.chat.completions.create(model=model, messages=messages, temperature=0,  # ADAPT 2: your settings
                                       **({"tools": tools, "tool_choice": "auto"} if tools else {}))
    message = resp.choices[0].message
    calls = [{"id": c.id, "name": c.function.name, "arguments": c.function.arguments or "{}"}
             for c in (message.tool_calls or [])]
    usage = getattr(resp, "usage", None)
    return _logged({"content": message.content, "tool_calls": calls}, path, model,
                   getattr(usage, "prompt_tokens", 0) or 0, getattr(usage, "completion_tokens", 0) or 0, started)


def one_call(messages: list[dict], tools: list[dict] | None = None, timeout: float | None = None,
             model: str | None = None) -> dict:
    """Lab 8's signature. Since Lab 11, `model` is a path name from src/providers.py, like "cheap"."""
    return ask(model, messages, tools, timeout)


def cost_usd(model: str, tokens_in: int, tokens_out: int) -> float:
    price_in, price_out = providers.PRICES.get(model, (0.0, 0.0))
    return round((tokens_in * price_in + tokens_out * price_out) / 1_000_000, 6)


def _logged(reply: dict, path: str, model: str, tokens_in: int, tokens_out: int, started: float) -> dict:
    line = {"ts": datetime.now(timezone.utc).isoformat(timespec="seconds"), "path": path, "model": model,
            "tokens_in": tokens_in, "tokens_out": tokens_out, "cost_usd": cost_usd(model, tokens_in, tokens_out),
            "ms": int((time.perf_counter() - started) * 1000)}
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(line) + "\n")
    return {**reply, "path": path, "model": model,
            "usage": {k: line[k] for k in ("tokens_in", "tokens_out", "cost_usd")}}
