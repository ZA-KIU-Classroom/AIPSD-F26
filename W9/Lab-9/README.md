# Lab 9 · Golden Set Gate · `lab9-eval-gate`

**Week 9 lecture · live online · 2 hours · pattern: Golden Set Gate**
You leave with ten questions that run against your product on every pull request, a second model that reads the answers, and a merge button that goes grey when a change makes things worse. You prove it by breaking your own prompt on purpose.

| What you hand in today | Where | When | Graded? |
|---|---|---|---|
| The tag `lab9-eval-gate` on `main` (10 questions, the judge, the CI step, the proof) | your team repo | end of lab | not on its own: it is Part A of the Audit |
| **Milestone 2 · Safety and Evaluation Audit** (released today) | your team repo + form | **Friday of the Lab 10 week, 23:59** | 10 points (team) · see [HOMEWORK.md](HOMEWORK.md) |

This lab needs the Week 9 lecture only. Not finished with the Lab 8 measurement table? It is not needed today.

**Before lab (5 minutes):** pull your team repo. **Decide two things as a team:** your two refusal questions (things your product must not answer), and the one line of your prompt you will break on purpose in Step 3.

**Lab clock:** 0:00 recap and questions · 0:15 my live demo · 0:25 build · **1:25 checkpoint** · 1:30 studio · 1:43 homework walk-through · 1:55 next week.

## Where is your team? Pick your row.

| Your repo today | Your path | What you skip |
|---|---|---|
| `evals/golden.yaml` and a runner from Lab 4, both working | **On track.** Add five questions, copy the three NEW parts into your runner | nothing |
| A golden file but the runner is broken or gone | **One step behind.** Copy `templates/run_golden_starter.py` whole and fill in `ask()` | repairing the old runner |
| No golden set at all | **Catching up.** Write all ten questions today, use the starter runner | everything from Lab 4 except one function that asks your product a question |

All three rows reach the same checkpoint and the same tag.

---

## Build · 60 min

Same workflow as every slice (`docs/TEAM-REPO.md` section 4): issue, branch `slice-<issue>-<two-words>`, pull request, a teammate approves and squash-merges.

### Step 1 · Ten questions · 20 min

1. **Open `templates/golden-additions.yaml`.** It has five empty items: one factual, one reasoning, one edge, one refusal, one format. Fill them for your product and paste them under the five in your `evals/golden.yaml`. Catching up: write all ten, three factual, two reasoning, two edge, two refusal, one format.
2. **Every item gets a `why` line.** One sentence on what the question protects. If you cannot write it, drop the question and write a better one.
3. **Check the three traps** from the lecture: could the model answer it from memory, could a wrong answer pass your `must_mention`, does the right answer change next week?

**Done when:** `evals/golden.yaml` has ten items in the 3 · 2 · 2 · 2 · 1 mix, committed on your branch. Stuck on the refusal or the format item? `resources/writing-golden-questions.md`.

### Step 2 · The judge and the runner · 20 min

1. **Copy `templates/judge_starter.py` to `evals/judge.py`.** Three ADAPT lines: the import of your one model call (from Lab 8), `JUDGE_MODEL` (a different family from the model that writes your answers), and the first line of `RUBRIC` (say what your product is).
2. **The runner.**
   - On track: open `templates/run_golden_starter.py` and copy the three parts marked NEW into your own `evals/run_golden.py`: the `must_match` check, `passes()`, and the last line.
   - Otherwise: copy the whole starter to `evals/run_golden.py` and fill in `ask()`. It returns four things about one answer: `status`, `text`, `cited`, `sources`.
3. **Copy `templates/test_judge.py` to `tests/test_judge.py`**, adapt the two example results, and run `pytest tests/test_judge.py`. Five tests, offline.
4. **Run it live once:** `python -m evals.run_golden`. Read every FAIL line. A failure here is information, not a problem: fix the product or fix the question, and say which in your commit message.

**Done when:** five green tests, and one live run that prints a pass rate. Below 0.70? Good: you found something before a user did. Fix until it is at or above. Guide: `resources/llm-judges.md`.

### Step 3 · The gate, and the proof · 20 min

1. **Add the key as a secret.** Your repo keeper: Settings · Secrets and variables · Actions · New repository secret, name `OPENROUTER_API_KEY`. Never in a file.
2. **Add the step in `templates/ci-golden-step.yml`** to the end of your `.github/workflows/ci.yml`. Open your pull request and watch the run go green. Copy the run link.
3. **Now break it.** On a throwaway branch, change one line of your prompt (the line you chose before lab). Open a pull request. Watch the run go red and the merge button go grey. Copy the run link, then close that pull request without merging.
4. **Copy `templates/gate-proof.md` to `docs/gate-proof.md`** and fill it from the two runs.
5. **One entry in `docs/delegation-log.md`**, same format as Lab 2.

**✅ Checkpoint (around 1:25):** you can show me a red run that blocked a merge, and the green run of the real pull request. Two or three of you will screen-share. Then merge and tag, on `main`:

```
git switch main && git pull
git tag lab9-eval-gate && git push origin lab9-eval-gate
```

Red run did not go red? Your change did not hurt any of your ten questions. That is a finding: write a question that would have caught it. `resources/ci-gates-and-secrets.md`.

## Studio · 13 min

- **AGENTS.md.** One line under Always: *a change to a prompt, a model name or the pipeline goes through a pull request, and the golden set gate must be green*.
- **Journal.** Your Week 9 entry in `docs/journal/<your-github-username>.md`: the pattern, the question in your set you are proudest of, and what your red run taught you.
- **Audit, first look.** Open [SAFETY-EVAL-AUDIT.md](SAFETY-EVAL-AUDIT.md). Part A is what you just built plus two small things for later this week.

Last 12 minutes: [HOMEWORK.md](HOMEWORK.md) on screen, line by line.

**Stretch, only if you finished early:**
- Score five answers by hand before looking at the judge's scores (Audit, Part A2).
- Name three real bad answers from your logs with the five failure names (Audit, Part A4).
- Run the gate only when prompts or pipeline code change (`paths:` in the workflow).

---

## What your repo has at the end of Lab 9

| Path | Created in | Required |
|---|---|---|
| `evals/golden.yaml`, ten items, 3 · 2 · 2 · 2 · 1, each with a `why` | Step 1 | yes |
| `evals/judge.py` from the starter | Step 2 | yes |
| `evals/run_golden.py` with `must_match`, `passes()` and the exit code | Step 2 | yes |
| `tests/test_judge.py`, five tests green | Step 2 | yes |
| the golden step in `.github/workflows/ci.yml` · the repository secret | Step 3 | yes |
| `docs/gate-proof.md` with a red run and a green run | Step 3 | yes |
| `docs/delegation-log.md`, one new entry | Step 3 | yes |
| tag `lab9-eval-gate` on `main` | Checkpoint | yes |
| one AGENTS.md line · Week 9 journal entry | Studio | yes |
| `docs/audit.md` | after the lab | for the Audit |

## Folder map of this lab

- [HOMEWORK.md](HOMEWORK.md) · what is due. [SAFETY-EVAL-AUDIT.md](SAFETY-EVAL-AUDIT.md) · the full brief for the Audit (Milestone 2). [MILESTONE-2-RUBRIC.md](MILESTONE-2-RUBRIC.md) · how its 10 points are given.
- `templates/` · `golden-additions.yaml`, `judge_starter.py`, `run_golden_starter.py`, `test_judge.py`, `ci-golden-step.yml`, `gate-proof.md`, `audit.md`.
- `examples/` · `gate-proof-campuspulse.md`, `audit-campuspulse.md`, and `campuspulse-evals/`: the Lab 8 reference plus the ten-question set, `evals/judge.py`, the extended runner, and `python -m demo.gate_demo ok|short|fee`.
- `resources/` · optional, and where the depth is: `writing-golden-questions.md`, `llm-judges.md`, `ci-gates-and-secrets.md`, `naming-failures.md`, and `setup-and-troubleshooting.md`.

---

## Homework

No weekly homework. One capstone milestone is released today: Milestone 2, the Safety and Evaluation Audit.

```text
Milestone 2 = Safety and Evaluation Audit · 10 points · one submission per team
Due: Friday of the Lab 10 week, 23:59 (Tbilisi time)
Submit: docs/audit.md in your team repo, merged to main through a pull request, then every team member fills the submission form (link on Teams)
Deliver: Part A, evaluation (from Lab 9): your 10-question golden set running in CI, five answers scored by hand against your judge, one red run that blocked a merge and one green run, three real failures named. Part B, safety (from Lab 10): the results of attacking your own product, and one finding fixed with a test
Full brief, rubric and template: Lab-9/SAFETY-EVAL-AUDIT.md, Lab-9/MILESTONE-2-RUBRIC.md and Lab-9/templates/audit.md
```

Full notes: [HOMEWORK.md](HOMEWORK.md).
