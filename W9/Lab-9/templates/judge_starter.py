"""Lab 9 starter: the judge. It is the file from the lecture (slides 14 to 16), made to work with
the one model call every team has after Lab 8. Copy to evals/judge.py and change the ADAPT lines.

A judge is a second model that reads an answer against its sources and gives a score from 0 to 1.
It is asked one narrow question, and it never sees an answer that already failed a code check.

The CampusPulse version: Lab-9/examples/campuspulse-evals/evals/judge.py
"""
from __future__ import annotations

import json
import re

from src.one_call import one_call          # ADAPT 0: your one model call from Lab 8 (or your Lab 5 call).
                                           # It must accept (messages, tools, timeout=..., model=...)

JUDGE_MODEL = "anthropic/claude-haiku-5.5"     # ADAPT 1: NOT the family that writes your answers
THRESHOLD = 0.70                               # the course standard; raise it later, never lower it

# ADAPT 2: the first line. Say what your product is. Leave the scoring question as it is.
RUBRIC = """You are grading an answer from a campus assistant.
Question: {question}
Sources the assistant was given:
{sources}
Answer: {answer}
Is every claim in the answer supported by the sources? Score from 0 to 1.
Reply with JSON only, like {{"score": 0.0, "reason": "one sentence"}}"""


def judge(question: str, sources: str, answer: str) -> tuple[float, str]:
    prompt = RUBRIC.format(question=question, sources=sources, answer=answer)
    reply = one_call([{"role": "user", "content": prompt}], [], timeout=30, model=JUDGE_MODEL)
    found = re.search(r"\{.*\}", reply.get("content") or "", re.S)       # the JSON object in the reply
    try:
        data = json.loads(found.group(0))
        return float(data["score"]), str(data["reason"])
    except (AttributeError, KeyError, TypeError, ValueError):
        return 0.0, "the judge's reply could not be read"             # no evidence is not a pass
