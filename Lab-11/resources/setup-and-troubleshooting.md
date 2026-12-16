# Lab 11 · setup and troubleshooting

## If your files are not where the starter expects

The starter assumes `src/` for your code, `evals/` for the golden set, and Lab 8's `one_call()` in `src/one_call.py`. If yours differ, change the settings, not the pattern:

| Your repo has | Change |
|---|---|
| code in `app/`, `api/` or `bot/` | `FOLDERS` in `tests/test_seam.py`, and `EDGE` to the real paths of your table and adapter |
| the model call in another file, say `src/model.py` | point your imports at `src.llm`, then delete the old file. Its job moves into `src/llm.py` |
| no `src/` package at all, only scripts | make `src/` with an empty `__init__.py`, put `providers.py` and `llm.py` there, and run with `python -m` from the repo root |
| a runner that is not `evals/run_golden.py` | `RUNNER` in `evals/benchmark.py` |
| a product with its own name | `PATH_VARIABLE` in `src/providers.py`, for example `"TUTORBOT_PATH"`. Use that name wherever this lab says `CAMPUSPULSE_PATH` |

## Offline, for tests and CI

`LLM_OFFLINE=1` makes every call in `templates/llm_starter.py` answer with a stand-in: no key, no network, no cost. Your seam test never needs it, because it reads files and calls nothing. Your router tests already use fakes. Use it when you want to see the wiring run end to end without a key.

A table made offline says so in its last line. The golden set and the wait in it are about the stand-in, not a model. Commit the live run.

## Errors you may meet

| What you see | What it means | What to do |
|---|---|---|
| the seam test passes on the first run, on a repo that names models everywhere | it is not reading your files | check `FOLDERS` and `EDGE`; then plant `x = "google/gemini-3.8-flash"` in a core file and run it again. It must go red |
| `ModuleNotFoundError: No module named 'src.providers'` | Step 1, item 1 is not done, or you are not in the repo root | copy the file, and run `python -m pytest` from the root |
| `ModuleNotFoundError: No module named 'src'` | pytest does not know where your code is | add `pythonpath = .` under `[pytest]` in `pytest.ini` |
| `KeyError: 'chaep'` | a path name that is not in `PATHS`: a typo, here or in `CAMPUSPULSE_PATH` | that is the table working. Fix the spelling |
| `RuntimeError: OPENROUTER_API_KEY is not set` | the path needs a key and this shell has none | `export OPENROUTER_API_KEY=...` (PowerShell: `$env:OPENROUTER_API_KEY="..."`), or load `.env` |
| the key is `"none"` or empty | the key's name in `PROVIDERS` does not match `.env` | check the spelling in both, then restart the app |
| `Connection refused` on `localhost:11434` | Ollama is not running | start it, `ollama pull gpt-oss:20b` again, or use `open-hosted` |
| `model not found` on a new path | the name's shape is wrong for that supplier | a gateway wants `maker/model`, the maker wants `model`. See `compatible-is-not-identical.md` |
| `CAMPUSPULSE_PATH=open` and the log still says `cheap` | the core does not start from `DEFAULT` | the router's chain should be `[DEFAULT] + [...]`, and nothing else should name a path for the chat |
| `CAMPUSPULSE_PATH=open` is ignored on Windows | `VAR=value command` is bash syntax | `$env:CAMPUSPULSE_PATH="open"` on its own line, then the command |
| the benchmark row says "did not run" | the golden set crashed on that path | the error is in the last column. Run `python -m evals.run_golden` with that path set to see all of it |
| the second path's golden set is lower | a result, not a bug | write it in the table and in the decision |
| `docs/paths.md` shows 0 ms for every path | you ran it offline | run it live. An offline table says so in its last line |

## The open model on a laptop

- **The download stalls or takes the whole step.** Start `ollama pull` at the beginning of Step 2, on a good network. If it is not done by Step 3, measure `open-hosted` instead and say so in the table.
- **The first answer takes a minute.** The model is loading into memory. Ask one question before you run the benchmark, so the first golden question does not carry the load time.
- **The laptop has 8 GB.** It will be very slow or will not load. Use `open-hosted`. That is a fine answer for today.

## The CampusPulse reference: two things that look like bugs

**Retrieval still calls the gateway on the `open` path.** The `open` path changes who writes the answer. The index was built with the embedding model behind the `embed` path, and every question is embedded the same way to search it. A fully offline CampusPulse would need an embedding model on the laptop and an index rebuilt with it.

**`IndexMismatch` when you go from offline to live.** The offline index was built with the offline stand-in's vectors. A live run needs `python -m src.index` again with `CAMPUSPULSE_OFFLINE` unset, which costs a few cents of embeddings.

## Running the CampusPulse reference

```
cd Lab-11/examples/campuspulse-portable
pip install -r requirements.txt
export CAMPUSPULSE_OFFLINE=1
python -m src.index
pytest                                   # 172 offline tests
python -m demo.paths_demo leaks          # 0 leaks in 0 files
CAMPUSPULSE_PATH=backup python -m demo.paths_demo
python -m evals.benchmark cheap open
```

No key is needed for any of it. The lab slides copy from `../campuspulse-portable/`: that works when a copy of this folder sits next to your team repo, in the same parent folder. For your own repo, copy from `templates/` instead. CampusPulse's `src/llm.py` depends on its offline stand-in (`src/offline.py`) and on numpy, and carries CampusPulse's JSON, embedding and voice calls; `templates/llm_starter.py` needs only `src/providers.py`.
