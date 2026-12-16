"""Lab 11 starter: the table. Your golden set on each path, side by side, with the date.

Copy this file to evals/benchmark.py in your team repo. It needs src/providers.py and your Lab 9
runner, evals/run_golden.py. Two ADAPT lines, then:

    python -m evals.benchmark cheap open             two paths (Step 3)
    python -m evals.benchmark cheap backup open      as many as you like
    python -m evals.benchmark cheap open --no-save   print only, leave docs/paths.md alone

Each path runs in a fresh process with your path variable set (CAMPUSPULSE_PATH=open, or the name
you chose in src/providers.py), exactly as your product would start on it. Nothing from one path
leaks into the next. The table is printed and saved to docs/paths.md: commit that file.

Three numbers per path:
  USD PER 1,000 QUESTIONS  from the price page: PRICES in src/providers.py, times the tokens one
                           question takes (TOKENS_IN, TOKENS_OUT below). Read yours from logs/usage.jsonl
  GOLDEN SET               measured: your ten questions through your product, your judge included
  MEDIAN WAIT              measured: the median seconds one golden question took on that path

This file names no model and no supplier. Keep it that way: tests/test_seam.py reads evals/ too.

The CampusPulse version: Lab-11/examples/campuspulse-portable/evals/benchmark.py
"""
from __future__ import annotations

import argparse
import inspect
import json
import os
import statistics
import subprocess
import sys
import tempfile
import time
from datetime import date
from pathlib import Path

from src.providers import PATH_VARIABLE, PATHS, PRICES, PRICES_CHECKED, where

ROOT = Path(__file__).resolve().parents[1]
TABLE = ROOT / "docs" / "paths.md"
TOKENS_IN, TOKENS_OUT = 350, 45                 # ADAPT 1: one question in YOUR product, on average, from logs/usage.jsonl
RUNNER = "evals.run_golden"                     # ADAPT 2: the module of your Lab 9 runner, if it is not this one
OFFLINE = os.environ.get("LLM_OFFLINE") == "1"  # the stand-in from templates/llm_starter.py
HEADER = ["PATH", "MODEL", "USD PER 1,000 QUESTIONS", "GOLDEN SET", "MEDIAN WAIT"]


def one_path(out: str) -> None:
    """Runs inside the child process: your golden set, with a stopwatch around every question."""
    import importlib
    runner = importlib.import_module(RUNNER)
    waits: list[int] = []
    their_ask = runner.ask

    def timed(question):
        started = time.perf_counter()
        try:
            return their_ask(question)
        finally:
            waits.append(int((time.perf_counter() - started) * 1000))
    runner.ask = timed                           # an older run() looks ask up by name: now it is timed
    if "ask" in inspect.signature(runner.run).parameters:
        report = runner.run(ask=timed)           # the Lab 9 starter's run() takes ask=
    else:
        report = runner.run()
    Path(out).write_text(json.dumps({"passed": report["passed"], "total": report["total"],
                                     "median_ms": int(statistics.median(waits)) if waits else None}),
                         encoding="utf-8")


def measure(path: str) -> dict:
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "result.json"
        done = subprocess.run([sys.executable, "-m", "evals.benchmark", "--one", out.as_posix()],
                              cwd=ROOT, env={**os.environ, PATH_VARIABLE: path},
                              capture_output=True, text=True, timeout=1800)
        if out.exists():
            return json.loads(out.read_text(encoding="utf-8"))
        last = ((done.stderr or done.stdout).strip().splitlines() or ["no output"])[-1]
        return {"error": last[:110]}


def price_per_1000(model: str) -> str:
    if model not in PRICES:
        return "not in PRICES"
    price_in, price_out = PRICES[model]
    if (price_in, price_out) == (0.0, 0.0):
        return "no bill"
    return f"${(TOKENS_IN * price_in + TOKENS_OUT * price_out) / 1000:.2f}"


def row(path: str, result: dict) -> list[str]:
    model = where(path)[2]
    if "error" in result:
        return [path, model, price_per_1000(model), "did not run", result["error"]]
    ms = result["median_ms"]
    wait = "not measured" if ms is None else f"{ms} ms" if ms < 1000 else f"{ms / 1000:.1f} s"
    return [path, model, price_per_1000(model), f"{result['passed']}/{result['total']}", wait]


def table(paths: list[str], results: list[dict]) -> str:
    lines = ["| " + " | ".join(r) + " |" for r in [HEADER] + [row(p, r) for p, r in zip(paths, results)]]
    lines.insert(1, "|" + "---|" * len(HEADER))
    today = date.today().isoformat()
    return (f"# Paths · {today}\n\n`python -m evals.benchmark {' '.join(paths)}`\n\n" + "\n".join(lines) +
            f"\n\nPrices from the price pages, checked {PRICES_CHECKED}, for {TOKENS_IN} tokens in and "
            f"{TOKENS_OUT} out per question. Golden set and wait measured on {today}.\n" +
            ("\nOffline run: every answer was a stand-in, so the golden set and the wait show that the "
             "table works, not how the models compare. Run it live before you commit this file.\n"
             if OFFLINE else ""))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Your golden set on each path, as one dated table.")
    ap.add_argument("paths", nargs="*", help=f"path names from src/providers.py: {', '.join(PATHS)}")
    ap.add_argument("--no-save", action="store_true", help="print the table, do not write docs/paths.md")
    ap.add_argument("--one", help=argparse.SUPPRESS)          # used by measure(), in the child process
    args = ap.parse_args(argv)
    if args.one:
        one_path(args.one)
        return 0
    unknown = [p for p in args.paths if p not in PATHS]
    if not args.paths or unknown:
        print(f"Name paths from src/providers.py: {', '.join(PATHS)}", file=sys.stderr)
        return 2
    results = []
    for path in args.paths:
        print(f"running the golden set on {path} ...", file=sys.stderr)
        results.append(measure(path))
    text = table(args.paths, results)
    print(text)
    if not args.no_save:
        TABLE.parent.mkdir(parents=True, exist_ok=True)
        TABLE.write_text(text, encoding="utf-8")
        print("saved to docs/paths.md: commit it, with the date in it", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
