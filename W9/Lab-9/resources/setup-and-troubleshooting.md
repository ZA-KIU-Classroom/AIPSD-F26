# Lab 9 · setup and troubleshooting

## If your team has no working golden set

You need one function: ask your product one question and describe what came back.

1. Copy `templates/run_golden_starter.py` to `evals/run_golden.py`, `templates/judge_starter.py` to `evals/judge.py`, and make sure `evals/__init__.py` exists (an empty file).
2. Create `evals/golden.yaml` with `threshold: 0.70` on the first line, then `items:`, then your ten items (the shape is in `templates/golden-additions.yaml`).
3. Fill in `ask()`. The smallest honest version for a product with no retrieval:

```python
def ask(question: str) -> dict:
    reply = your_product_function(question)          # whatever your product calls
    refused = "can't" in reply.lower() or "cannot" in reply.lower()
    return {"status": "refused" if refused else "answered", "text": reply,
            "cited": [], "sources": the_text_your_answer_was_built_from}
```

If your product cites nothing, leave `must_cite` out of your items and lean on `must_mention`, `must_match` and the judge.

## Errors you may meet

| What you see | What it means | What to do |
|---|---|---|
| `ModuleNotFoundError: No module named 'evals'` | you ran the file, not the module, or `evals/__init__.py` is missing | run `python -m evals.run_golden` from the repo root; add the empty `__init__.py` |
| `NotImplementedError: ADAPT 1` | `ask()` is not filled in | fill it in |
| `ModuleNotFoundError: No module named 'src.one_call'` | the judge's import points at a file you do not have | point ADAPT 0 at your Lab 5 or Lab 8 call |
| every judged item fails with "the judge's reply could not be read" | the judge model answered without JSON, or the call failed | print `reply` once inside `judge()`; check the model string |
| `KeyError: 'status'` in `score()` | `ask()` returns something other than the four keys | return exactly `status`, `text`, `cited`, `sources` |
| `yaml.scanner.ScannerError` | a colon or a quote inside a question | put the question in double quotes |
| `re.error` in `must_match` | the pattern is not a valid regular expression | test it at a Python prompt with `re.search` first; use single quotes in YAML |
| the CI step fails with a missing key | the secret is not set, or its name differs | Settings · Secrets and variables · Actions; the name must be `OPENROUTER_API_KEY` |
| CI red, local green | CI has no index, no data file or a different Python | add the build step your product needs before the golden step |
| the red run is green | your change did not hurt any of your ten questions | write the question that would have caught it |
| the pass rate changes between identical runs | an item sits on the edge | read its answers three times; tighten the question or the check |

## Running the reference

```
cd Lab-9/examples/campuspulse-evals
pip install -r requirements.txt
export CAMPUSPULSE_OFFLINE=1
python -m src.index                     # once: builds the offline index
pytest -q                               # 159 passed: 152 from Weeks 4 to 8, 7 new
python -m evals.run_golden              # 9/10 offline (g3 needs two sources; the stand-in cannot)
python -m demo.gate_demo ok
python -m demo.gate_demo short
python -m demo.gate_demo fee
```
