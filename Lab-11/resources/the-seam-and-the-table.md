# The seam and the table

*Optional reading for Lab 11, Step 1. About 7 minutes.*

## The idea in plain language

Your product is two kinds of code. The core decides what to do: which sources to read, when to fall back, what counts as a good answer, when to ask the student for a yes. The edge knows who you rent a model from: the address, the key, the model's exact name, the errors that supplier's library raises. The seam is the line between them.

Portable Core puts every vendor fact on the edge side of that line, in two files, and lets a test guard the line. The core asks for a job by name: "cheap", "backup", "judge". One table says which model does that job today.

Business logic is provider-agnostic. Vendor specifics live at the edges, and a test keeps them there.

## Why it matters in production

Model names change faster than any other string in your repo. In one term, the model behind "cheap" may be renamed, repriced, rate-limited during an evening of heavy use, or retired with a few weeks' notice. Each of those is a one-line change if the name lives in one place. If it lives in nine places, it is an afternoon of search-and-replace, and the one you miss is the judge, so your golden set quietly starts grading itself with the wrong model.

Picture a team that switches its chat model before a demo. The chat changes. The router's fallback still points at the old model, the judge still points at the old model, and an embedding model name inside the retrieval threshold means the index check now compares against a model nobody uses. Every test passes, because none of them reads model names. This is a composite of a pattern that comes up whenever a project grows past one model call, not one documented incident. The seam test is the cheap defence: it reads your files, not your behaviour.

## Why the edge is two files

| File | Holds | Changes when |
|---|---|---|
| `src/providers.py` · the table | `PROVIDERS` (supplier → URL and the NAME of the key), `PATHS` (job → supplier and model), `DEFAULT`, `PRICES` | you pick a different model, add a supplier, or read a new price |
| `src/llm.py` · the adapter | the client, the call, the retryable errors, the usage log | a supplier's library changes, or you add a kind of call (streaming, embeddings) |

The table is data, so a teammate who has never read the adapter can change a model safely. The adapter is code, so it has tests. Keeping them apart means a price update never touches the code that talks to the network, and a library upgrade never touches the list of models.

Everything else is core. That includes `evals/`: the judge is a job like any other, and it gets a path name.

## The worked example: CampusPulse

The seam test from the lecture found five leaks in four files in the Week 9 reference. Each went one way:

| Leak | Where it was | Where it went |
|---|---|---|
| two model names | `src/router.py`, the chain | `CHAINS = {"chat": [DEFAULT, ...]}`: path names |
| the judge's model | `evals/judge.py` | `JUDGE_PATH = "judge"`, and a `judge` line in `PATHS` |
| the embedding model's name | `src/answer.py`, a threshold keyed by model | one number, with a setting to change it |
| four error classes from the SDK | `src/agent.py` | `TEMPORARY`, defined once in `src/llm.py` |

Run it yourself in the example: `python -m demo.paths_demo leaks` prints "0 leaks in 0 files". Point it at your team repo with `python -m demo.paths_demo leaks ../your-repo` to see your list before you copy anything.

The last leak surprises people. `from openai import RateLimitError` names no model, but it ties the core to one supplier's library. Swap to a supplier with its own SDK and that import breaks, or worse, keeps working and never matches. The adapter catches the supplier's errors and gives the core one tuple to retry on.

## What the test checks, and what it cannot

`tests/test_seam.py` reads every `.py` file under `src/` and `evals/` except the two edge files, and fails if it finds any of four kinds of text: an SDK import, a gateway model name like `google/gemini-3.8-flash`, a bare model name like `gpt-oss:20b`, or a supplier's address. The failure message is the list: file, then what was found. You do not search for the leak; the test tells you.

It cannot see:

- **A model name built at run time.** `"gemini-" + version` slips past any pattern. Do not do it. If you need a variant, give it its own path name.
- **A name in a file it does not read.** A notebook, a YAML file, a shell script. Add the folder to `FOLDERS` if it holds Python, and keep model names out of config files other than the table.
- **A supplier it does not know.** The template's pattern lists the common ones. Add yours to `VENDOR` the day you add it to `PROVIDERS`.

The template also has a test that plants a leak in a temporary copy and checks that `leaks()` finds it. A seam test that can never fail is worse than none, because it looks like protection. The same is true of the gate in Week 9: a check earns trust by being seen to go red.

## The one setting

`DEFAULT = os.environ.get("CAMPUSPULSE_PATH", "cheap")` is the whole of plan B. The chain starts on `DEFAULT`, the chat uses it, the golden set uses it, and every line in `logs/usage.jsonl` records which path answered. Switching is one variable, set where the product starts, and no file changes. That is why the decision in Step 3 can be undone in seconds on Demo Day, and why the log line matters: when the backup answers, you know which price you paid.

## Check yourself

1. A teammate adds `model="anthropic/claude-haiku-5.5"` to a new helper in `src/summary.py`. What does CI show, and what is the fix?
2. Why is the judge a path and not a constant in `evals/judge.py`?
3. Your product reads a model name from `config.yaml`. Does the seam test catch it? What would you change?
