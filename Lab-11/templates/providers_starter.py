"""Lab 11 starter: the table. It is the file from the Week 11 lecture (slide 9), with ADAPT marks.

Copy this file to src/providers.py in your team repo. It already works. Change the lines marked
ADAPT, then copy templates/llm_starter.py to src/llm.py and templates/test_seam.py to tests/.

After Lab 11, this is the ONLY file in your repo that names a model or a supplier. Everything
else asks for a path by name: "cheap", "backup", "judge". tests/test_seam.py checks that.

    PROVIDERS   supplier name -> (base URL, the NAME of the environment variable that holds its key)
    PATHS       path name     -> (supplier name, model name)
    DEFAULT     the path your product uses when nobody says otherwise. Moving it is one setting:
                    CAMPUSPULSE_PATH=backup python -m your.app
    PRICES      USD per million tokens (in, out), from the price page, with the date you read it
    where()     path name -> (URL, key, model). Only src/llm.py calls it.

Every supplier below speaks the OpenAI-compatible chat format, so one adapter talks to all of them.
Compatible is not identical: read resources/compatible-is-not-identical.md before you add a new one.

The CampusPulse version of this file: Lab-11/examples/campuspulse-portable/src/providers.py
"""
from __future__ import annotations

import os

PROVIDERS = {                                   # ADAPT 1: keep the suppliers you use, delete the rest
    "openrouter": ("https://openrouter.ai/api/v1", "OPENROUTER_API_KEY"),
    "google": ("https://generativelanguage.googleapis.com/v1beta/openai/", "GEMINI_API_KEY"),
    "laptop": ("http://localhost:11434/v1/", None),                  # Ollama: no key, no bill
}

PATHS = {                                       # ADAPT 2: every model name in your repo moves here
    "cheap": ("openrouter", "google/gemini-3.8-flash"),            # the one your product uses today
    "backup": ("openrouter", "anthropic/claude-haiku-5.5"),        # your Lab 8 fallback
    "judge": ("openrouter", "anthropic/claude-haiku-5.5"),         # your Lab 9 judge: not the family that answers
    "open": ("laptop", "gpt-oss:20b"),                             # Step 2: an open model on your laptop
    "open-hosted": ("openrouter", "openai/gpt-oss-20b"),           # the same model, rented, if your laptop cannot
}

PATH_VARIABLE = "CAMPUSPULSE_PATH"              # ADAPT 3: name it after your product, e.g. "TUTORBOT_PATH"
DEFAULT = os.environ.get(PATH_VARIABLE, "cheap")

PRICES = {                                      # ADAPT 4: one line per model in PATHS, from the price page
    "google/gemini-3.8-flash": (0.75, 3.75),
    "anthropic/claude-haiku-5.5": (0.10, 0.50),
    "openai/gpt-oss-20b": (0.017, 0.085),
    "gpt-oss:20b": (0.0, 0.0),                  # on your laptop: no bill
}
PRICES_CHECKED = "2026-12-08"                   # ADAPT 5: the day you read the price pages. A price without a date is a rumour


def where(path: str | None = None) -> tuple[str, str, str]:
    """The URL, the key and the model for one path. A name that is not in PATHS is a KeyError: good."""
    provider, model = PATHS[path or DEFAULT]
    url, key_name = PROVIDERS[provider]
    return url, os.environ.get(key_name, "") if key_name else "none", model


def key_name(path: str | None = None) -> str | None:
    """The name of the variable a path needs, for a clear error message. Never its value."""
    return PROVIDERS[PATHS[path or DEFAULT][0]][1]
