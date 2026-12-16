# Lab 11 · Portable Core · `lab11-portable`

**Week 11 lecture · live online · 2 hours · pattern: Portable Core**
You leave with every model name in one table, a test that fails the build when a name leaks out of it, a second path behind one setting, and your golden set measured on both. That table is your answer when a judge asks "what does it cost?" on Demo Day.

| What you hand in today | Where | When | Graded? |
|---|---|---|---|
| The tag `lab11-portable` on `main` (the table, a green seam test, two paths measured, one decision) | your team repo | end of lab | not on its own: evidence for Demo Day and the Repository Review |
| Watch-check 10, on the Week 12 lecture "One System" | the form (link on Teams) | before Lab 12 | participation: the best 8 of 10 watch-checks count · see [HOMEWORK.md](HOMEWORK.md) |

No weekly homework. This lab needs the Week 11 lecture only. You start from a file that works: `examples/campuspulse-portable/`.

**Before lab (5 minutes):** pull your team repo. **Decide two things as a team:** which second path you will try (Step 2), and, for the open model, whose laptop has about 16 GB of memory.

**Lab clock:** 0:00 recap and watch-check 9 · 0:15 my live demo · 0:25 build · **1:25 checkpoint** · 1:30 studio · 1:43 homework walk-through · 1:55 next week.

## Where is your team? Pick your row.

| Your repo today | Your path | Today you do |
|---|---|---|
| Lab 8 and Lab 9 work in your repo | **On track.** All three steps | your second path is a different supplier or the open model |
| A model call, but fewer than ten golden questions | **One step lighter.** Steps 1 and 2 | Step 3 on the questions you have, and you say how many |
| Lab 8 is not finished | **Catching up.** Step 1 only, on the model call you have | the seam test goes green. That is a real result |

The table needs your model call from Lab 8. Step 3 needs your ten questions from Lab 9. Nothing else.

---

## Build · 60 min

Same workflow as every slice (`docs/TEAM-REPO.md` section 4): issue, branch `slice-<issue>-<two-words>`, pull request, a teammate approves and squash-merges.

### Step 1 · Copy the table · 25 min

1. **Copy three files.** `templates/providers_starter.py` to `src/providers.py`, `templates/llm_starter.py` to `src/llm.py`, `templates/test_seam.py` to `tests/test_seam.py`. The lecture's files, with ADAPT marks.
2. **Edit first.** Your model names go into `PATHS`. If your code is not in `src/` and `evals/`, fix `EDGE` and `FOLDERS` in the test, not the pattern.
3. **Let the test find your leaks:** `pytest tests/test_seam.py`. The red list it prints is your to-do list.
4. **Move each one into `PATHS` and call it by job.** For a Lab 8 and Lab 9 repo: the router and the judge import `one_call` from `src.llm`, the chain holds path names, the judge asks for `"judge"`, and `src/one_call.py` is deleted. The top of `templates/llm_starter.py` shows each line. Run `pytest` again.

Leaks hide in the router chain, the judge, an embedding model in retrieval, and an error class imported from a supplier's library (use `TEMPORARY` from `src.llm`).

**Done when:** the seam test passes, the whole suite passes, and nothing outside the edge names a vendor. Why: `resources/the-seam-and-the-table.md`.

### Step 2 · Add a second path · 15 min

One line in `PATHS`. Pick one of three:

| Option | What you add | Worth knowing |
|---|---|---|
| **Another model**, same gateway | one line: a new path name, the same supplier, another model | quickest. Weakest answer to "what if our supplier goes down?" |
| **Another supplier**, bought from the maker | an entry in `PROVIDERS`, the key in `.env`, the key's name in `.env.example` | a real second door. Never a key in the code |
| **An open model**, on your laptop | Ollama, then `ollama pull gpt-oss:20b`. No key, no bill | about 16 GB of memory. Too small? The hosted line, `open-hosted`, is already in the starter |

Added a key? Copy `templates/env.example` to `.env.example`. Then one real question on the new path:

```
CAMPUSPULSE_PATH=open python -m <the module that starts your product>
tail -1 logs/usage.jsonl                     # the line names "path": "open"
```

On Windows PowerShell: `$env:CAMPUSPULSE_PATH="open"` first, then the same command.

**Done when:** the new path answers one real question, and the log line names it. Setup for each option: `resources/choosing-a-second-path.md`.

### Step 3 · Run the table · 20 min

1. **Copy `templates/benchmark_starter.py` to `evals/benchmark.py`.** Set `TOKENS_IN` and `TOKENS_OUT`: one ordinary question in your product, from `logs/usage.jsonl`.
2. **Run it:** `python -m evals.benchmark cheap open`, with your path names. Each path runs your golden set in a fresh process; the table goes to `docs/paths.md` with today's date. A score without a date is a rumour.
3. **Commit `docs/paths.md`.** Running the questions by hand? Fill `templates/paths.md` instead.
4. **Decide.** Copy `templates/decision-default-path.md` to `docs/decisions/`: which path is `DEFAULT`, citing one number from the table.

The cost column is arithmetic from the price page (`resources/reading-a-price-page.md` works it once by hand). The golden set and the wait you measure.

**Done when:** the table is committed with today's date, and the decision line cites it.

### Four snags we expect

- **The seam test finds nothing, but you know there are names.** `EDGE` lists the wrong files, or your code is outside `src/` and `evals/`. Fix `FOLDERS`.
- **Connection refused on `localhost:11434`.** Ollama is not running. Start it, pull the model again, or use `open-hosted`.
- **The key is `"none"` or empty.** The key name in `PROVIDERS` does not match `.env`. Check the spelling, then restart.
- **The golden set drops on the second path.** That is a result, not a bug. Write it in the table: it is why you measure.

More, with exact error text: `resources/setup-and-troubleshooting.md`. Stuck for ten minutes? Post the command and the last five lines of output in the chat.

**✅ Checkpoint (around 1:25):** five checks.

1. `pytest tests/test_seam.py` passes.
2. `pytest` passes, and CI is green on `main`.
3. Two paths in `PATHS`, and each one has answered a real question.
4. `docs/paths.md` committed, with today's date.
5. One decision line names your `DEFAULT` and cites the table.

Then one person per team merges and tags, on `main`:

```
git switch main && git pull
git tag lab11-portable && git push origin lab11-portable
```

Not all five? Tag what you have, and write in the README which checks are open. An honest gap is worth more than a hidden one. Paste your team name and how many of the five in the chat.

## Studio · 13 min

Three small edits a reviewer will look for. Each is a line on the Repository Review checklist.

- **AGENTS.md.** One line under Always: *Model names live only in `src/providers.py`; `tests/test_seam.py` enforces it.* Your coding agent reads this before it writes.
- **README.** Where each pattern lives: paste `templates/pattern-map.md` (Week 12 lecture, slide 4). Fill row 11 today; mark rows you have not built "not yet".
- **Journal.** `docs/journal/<your-github-username>.md`, three lines: how many files named a model before today, how many now, and the one number from your table that surprised you.

Last 12 minutes: [HOMEWORK.md](HOMEWORK.md) on screen, line by line.

**Stretch, only if you finished early:**
- A third path, and the table again with three rows.
- Plan B, rehearsed: a teammate sets `CAMPUSPULSE_PATH=backup` while you demo. Nothing else should change.
- Run `pytest tests/test_seam.py` as its own CI step, so a leak shows by name in the pull request.

---

## What your repo has at the end of Lab 11

| Path | Created in | Required |
|---|---|---|
| `src/providers.py`, every model name in `PATHS` | Step 1 | yes |
| `src/llm.py`, the only file that talks to a supplier | Step 1 | yes |
| `tests/test_seam.py`, green locally and in CI | Step 1 | yes |
| `src/one_call.py` deleted, router and judge asking for paths | Step 1 | yes |
| a second path in `PATHS`, and `.env.example` if it needs a key | Step 2 | yes |
| `evals/benchmark.py` and `docs/paths.md`, with the date | Step 3 | yes (One step lighter: with your count) |
| `docs/decisions/<NNNN>-the-default-path.md` | Step 3 | yes |
| tag `lab11-portable` on `main` | Checkpoint | yes |
| AGENTS.md line · pattern map in the README · journal entry | Studio | yes |

## Folder map of this lab

- [HOMEWORK.md](HOMEWORK.md) · what to do before Lab 12, and the quiz.
- `templates/` · `providers_starter.py`, `llm_starter.py`, `test_seam.py`, `benchmark_starter.py`, `env.example`, `paths.md`, `decision-default-path.md`, `pattern-map.md`.
- `examples/` · `campuspulse-portable/`: the Lab 9 reference with the Week 10 guard, plus the table, the adapter, the seam test, `evals/benchmark.py`, `docs/paths.md`, decision 0009, and `python -m demo.paths_demo` (also `leaks`, `switch`). The lecture's demo runs here.
- `resources/` · optional, and where the depth is: `the-seam-and-the-table.md`, `choosing-a-second-path.md`, `reading-a-price-page.md`, `compatible-is-not-identical.md`, and `setup-and-troubleshooting.md`.

---

## Homework

No weekly homework. Two things before Lab 12, because Demo Day is close.

```text
Before Lab 12
1. Watch-check 10 on the Week 12 lecture, "One System": three questions on the incident, the gate, and plan B on Demo Day
2. Close one "not yet" row in your pattern map, or write in the README why it stays open
3. Bring your pitch's first sentence: one person, one bad moment, no product name

Quiz: the combined quiz on Weeks 8 to 12 comes between Week 12 and Week 13. Date and points on Teams.
```

Full notes: [HOMEWORK.md](HOMEWORK.md).
