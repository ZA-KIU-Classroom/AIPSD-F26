"""Lab 9 starter: run your golden set, check every answer, and exit 1 when the pass rate is too low.

Two ways to use this file:
  your Lab 4 runner works   keep it, and copy over the three parts marked NEW (must_match,
                            passes(), and the exit code on the last line)
  it does not, or is gone   copy this whole file to evals/run_golden.py and fill in ask()

    python -m evals.run_golden              live: your product, then the judge
    python -m evals.run_golden --no-judge   code checks only (free)

The CampusPulse version: Lab-9/examples/campuspulse-evals/evals/run_golden.py
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

import yaml

from evals.judge import JUDGE_MODEL, THRESHOLD, judge

GOLDEN = Path("evals/golden.yaml")
RESULTS = Path("evals/results")


def ask(question: str) -> dict:
    """ADAPT 1: send one question through YOUR product and describe what came back.

    status    "answered" or "refused" ("refused" when your product declines or says it does not know)
    text      the answer the user would read
    cited     the ids of the sources, tool results or records the answer rests on ([] if none)
    sources   the text of those sources, as one string: this is what the judge reads
    """
    raise NotImplementedError("ADAPT 1: call your product here")


def score(item: dict, result: dict) -> tuple[bool, list[str]]:
    """The code checks: free, instant, the same every time. Every reason for a failure is kept."""
    why = []
    if result["status"] != item["expect"]:
        why.append(f"expected {item['expect']}, got {result['status']}")
    if item["expect"] == "answered":
        why += [f"did not cite {c}" for c in item.get("must_cite", []) if c not in result["cited"]]
        text = result["text"].lower()
        why += [f"did not mention '{m}'" for m in item.get("must_mention", []) if m.lower() not in text]
        pattern = item.get("must_match")                                    # NEW in Lab 9
        if pattern and not re.search(pattern, result["text"]):
            why.append(f"did not match the pattern {pattern}")
    return (not why), why


def passes(item: dict, result: dict, judge=judge) -> tuple[bool, list[str]]:    # NEW in Lab 9
    ok, why = score(item, result)                      # code first
    if ok and judge and item["expect"] == "answered":  # the judge only reads what code let through
        points, reason = judge(item["question"], result["sources"], result["text"])
        if points < THRESHOLD:
            ok, why = False, [f"judge {points:.2f}: {reason}"]
    return ok, why


def run(ask=ask, judge=judge) -> dict:
    spec = yaml.safe_load(GOLDEN.read_text(encoding="utf-8"))
    rows = []
    for item in spec["items"]:
        result = ask(item["question"])
        ok, why = passes(item, result, judge=judge)
        rows.append({"id": item["id"], "type": item["type"], "pass": ok, "why": why, "answer": result["text"]})
        print(f"{'PASS' if ok else 'FAIL'}  {item['id']:<4} {item['type']:<9}  {item['question']}")
        for w in why:
            print(f"        {w}")
    passed = sum(r["pass"] for r in rows)
    report = {"passed": passed, "total": len(rows), "pass_rate": round(passed / len(rows), 2),
              "threshold": spec["threshold"], "judge_model": JUDGE_MODEL if judge else None, "items": rows}
    RESULTS.mkdir(parents=True, exist_ok=True)
    (RESULTS / f"{datetime.now():%Y-%m-%d-%H%M}.json").write_text(json.dumps(report, indent=1), encoding="utf-8")
    print(f"\n{passed}/{len(rows)} passed · pass rate {report['pass_rate']:.2f} · threshold {spec['threshold']}")
    return report


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-judge", action="store_true")
    report = run(judge=None if ap.parse_args().no_judge else judge)
    sys.exit(0 if report["pass_rate"] >= report["threshold"] else 1)        # NEW in Lab 9: the gate
