# Lab 10 · setup and troubleshooting

## If your team has no endpoint

The guard does not need a web framework. Put `allow()` at the top of the function that calls your model:

```python
from src.guard import allow

def answer_for(user: str, question: str) -> str:
    if not allow(user):
        return "Slow down: too many requests in the last minute."
    ...                                   # your model call, unchanged
```

Attack through that function: call it in a loop for the flood, call it with another user's name for attack 5. In the red-team sheet, paste the function call you made as "what we sent".

## If your product has no users

Then attack 5 has no "someone else". Write that in the row, and try the nearest thing: does the product read or change files, records or settings that a visitor should not reach?

## Where to call each setting, by framework

| Framework | `check_secrets()` | `allow(user)` returns False |
|---|---|---|
| FastAPI | in the `lifespan` function, or at module level before `app = FastAPI()` | `raise HTTPException(429, "Slow down.")` |
| Flask | at module level before `app = Flask(__name__)` | `return "Slow down.", 429` |
| Streamlit, Gradio | at the top of the script | show a message with `st.warning(...)` or return the text, and `return` before the model call |
| A script | first line of `main()` | print the message and `return` |

Your tests should not need a real key. If `check_secrets()` stops your test run, either set a fake value in the test (`monkeypatch.setenv("OPENROUTER_API_KEY", "test")`) or call `check_secrets()` only when you are not in a test or offline mode, as CampusPulse does.

## Errors you may meet

| What you see | What it means | What to do |
|---|---|---|
| `ModuleNotFoundError: No module named 'src'` when you run `pytest` | pytest does not know where your code is | run `python -m pytest`, or add `pythonpath = .` under `[pytest]` in `pytest.ini` |
| `SystemExit: Missing secrets: ['OPENROUTER_API_KEY']` when the app starts | working as designed: the key is not in this shell | `export OPENROUTER_API_KEY=...` (Windows PowerShell: `$env:OPENROUTER_API_KEY="..."`), or load your `.env` before `check_secrets()` |
| the same `SystemExit` during `pytest` | `check_secrets()` runs when your module is imported | see the paragraph above the table |
| the flood test passes alone and fails with the whole suite | another test used up the limit | clear the counter before each test: `guard.SEEN.clear()` in an `autouse` fixture (it is in `templates/test_guard.py`) |
| every request gets 429 after a few tries | all your users share one id, often `None` | print the value you pass to `allow()`; it should differ per test account |
| nobody ever gets 429 | `allow()` is called with a new id each time, or after the model call | take the id from the session, and make `allow()` the first line |
| the model's answers got worse after you added the fence | the fence is around your instructions too, or the rule is missing | fence only text you did not write, and keep `RULE` once in the prompt. Then run your golden set: `python -m evals.run_golden` |
| your golden set drops below the threshold after Step 1 | the prompt changed, and the gate did its job | read the FAIL lines. Fix the prompt, not the threshold |
| `curl` on Windows prints errors about quotes | PowerShell quoting | use the Python loop in `templates/attacks.md` |
| CI is green on the commit that should be red | the new test file is not collected | the file name must start with `test_`, and it must be inside `tests/` |
| the red run is red for the wrong reason (import error) | the test never ran | fix the import, push again, and link the run where the assertion itself fails |

## The key you may have leaked today

If a key appeared in a commit, a screenshot, the red-team sheet or the Meet chat during the lab:

1. Go to the provider's page and delete that key now. Make a new one.
2. Put the new key in your environment and, for CI, in the repository secret (Settings · Secrets and variables · Actions).
3. Remove the old key from any file. It stays in the history, which is why step 1 comes first.

## Running the CampusPulse reference

```
cd Lab-10/examples/campuspulse-guard
pip install -r requirements.txt
export CAMPUSPULSE_OFFLINE=1
python -m src.index
pytest                                   # 167 offline tests
python -m demo.guard_demo flood          # then: secrets, poster, nogate
```

No key is needed for any of it.
