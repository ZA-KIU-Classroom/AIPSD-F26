# Where each pattern lives

Paste this section into your README, under the architecture. It is the page from the Week 12 lecture (slide 4) for YOUR repo: a reader picks two rows and follows them to the file and the test. Fill row 11 in Lab 11. Every other row: the file, or "not yet". Never a file that does not exist.

| # | Pattern | Where it lives in our repo | A reader can check |
|---|---|---|---|
| 1 | Context as Budget | `<file>` or not yet | `<a cost line for every request: which log>` |
| 2 | Spec Before Code | `docs/spec.md`, `AGENTS.md` | `<criteria a test can check: which test>` |
| 3 | Uncertainty-Aware UX | `<file>` or not yet | `<what happens to a low-confidence answer>` |
| 4 | Grounded Generation | `<file>` or not yet | `<every answer names its source: which test>` |
| 5 | Tool Contract | `<file>` or not yet | `<a bad argument is refused: which test>` |
| 6 | Session State | `<file>` or not yet | `<delete really removes it: which test>` |
| 7 | Supervised Autonomy Loop | `<file>` or not yet | `<nothing consequential without a yes: which test>` |
| 8 | Fallback Chain | `src/router.py`, `CHAINS` | `tests/test_router.py` |
| 9 | Golden Set Gate | `evals/golden.yaml`, `evals/judge.py`, CI | `<link to the red run that blocked a merge>` |
| 10 | Least-Privilege Deployment | `src/guard.py`: `allow()`, `fence()`, `RULE` | `tests/test_guard.py`, `docs/red-team.md` |
| 11 | Portable Core | `src/providers.py`, `src/llm.py` | `tests/test_seam.py`, `docs/paths.md` |

**Not yet:** `<count>` rows. `<For each one you will not build: one sentence on why it stays open.>`
