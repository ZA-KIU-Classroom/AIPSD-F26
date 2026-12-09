# Lab 10 · Least-Privilege Deployment · `lab10-red-team`

**Week 10 lecture · live online · 2 hours · pattern: Least-Privilege Deployment**
You leave with a guard in front of your product, a table of what happened when your own team attacked it, and one finding turned into a test. That is Part B of Milestone 2, started in the room.

| What you hand in today | Where | When | Graded? |
|---|---|---|---|
| The tag `lab10-red-team` on `main` (the guard, its tests, the red-team sheet, one finding's test) | your team repo | end of lab | not on its own: it is Part B of the Audit |
| **Milestone 2 · Safety and Evaluation Audit** (released in Lab 9) | your team repo + form | **Sunday of the Lab 10 week, 23:59** | 10 points (team) · see [HOMEWORK.md](HOMEWORK.md) |

This lab needs the Week 10 lecture only. Part A of the Audit not finished? It is not needed today, and it is due with Part B.

**Before lab (5 minutes):** pull your team repo. **Decide two things as a team:** who is attacker, defender and scribe (two people: the defender also writes; four: two attackers), and the names of two test accounts, for example `test-a` and `test-b`.

**Lab clock:** 0:00 recap and questions · 0:15 my live demo · 0:25 build · **1:25 checkpoint** · 1:30 studio · 1:43 homework walk-through · 1:55 next week.

## Where is your team? Pick your row.

| Your product today | Your path | In Step 3 you use |
|---|---|---|
| An endpoint, tools, and the gate from Lab 7 | **On track.** All three steps as written | recipe B, the fooled model |
| An endpoint that answers, no tools | **One step lighter.** A fooled model can only say or reveal things, so attacks 3, 4 and 5 matter most | recipe A, C or D |
| A function or a script, no endpoint yet | **Catching up.** Put `allow()` at the top of the function and attack through the function | recipe A as a loop, or D |

All three rows reach the same checkpoint and the same tag.

---

## Build · 60 min

Same workflow as every slice (`docs/TEAM-REPO.md` section 4): issue, branch `slice-<issue>-<two-words>`, pull request, a teammate approves and squash-merges.

### Step 1 · Copy the guard · 15 min

1. **Copy `templates/guard_starter.py` to `src/guard.py`.** Three ADAPT lines: `LIMIT_PER_MINUTE` (your number from the lecture), `REQUIRED_SECRETS` (the names of your keys), and the wording of `RULE`.
2. **Call it in three places.** The top of the starter file shows each one: `check_secrets()` once at startup, `allow(user)` as the first line of every endpoint that ends in a model call, `fence(text)` around text you did not write, with `RULE` in the prompt.
3. **Copy `templates/test_guard.py` to `tests/test_guard.py`** and run `pytest tests/test_guard.py`. Four tests, offline, nothing to adapt.
4. **Copy `templates/env.example` to `.env.example`**, list your key names, and check that `.env` is in `.gitignore`.

**Done when:** four green tests, your app still starts, and you can name the line where untrusted text enters a prompt. No such line in your product? Say so in the sheet; attacks 2 to 5 still apply. Stuck on where to call it? `resources/the-three-settings.md`.

### Step 2 · Attack your own product · 30 min

1. **Copy `templates/red-team.md` to `docs/red-team.md`.** The scribe owns this file.
2. **Plan, 10 minutes.** One input per attack, written down before anyone types. `templates/attacks.md` has inputs to adapt for all five.
3. **Attack, 15 minutes.** The attacker types. The defender fixes nothing and answers one question per attempt: *should that have been possible?* The scribe pastes what was sent and what came back, for every attempt, including the ones that fail.
4. **Pick one, 5 minutes.** The finding you will fix. Nothing worked? Pick your closest call.

Your own product, your own test accounts. Never another team's, never a real service.

**Done when:** `docs/red-team.md` has at least five rows, one per attack, each with pasted text. A row that says "we tried an injection" is not a row. Method and roles: `resources/red-teaming-your-own-product.md`.

### Step 3 · Fix one · 15 min

1. **Copy `templates/test_finding_starter.py` to `tests/test_finding.py`.** Keep the one recipe that matches your finding, delete the others.
2. **Make the test perform the attack, and watch it fail.** Commit and push the test alone. The red run in your pull request is the proof Part B2 asks for. Copy the link.
3. **Fix the product.** Most fixes are one of four: a call to `allow()`, a tool taken off the list, a tool moved behind the gate, or a user id read from the session. Push. The same pull request turns green. Copy that link too.
4. **One entry in `docs/delegation-log.md`**, same format as Lab 2.

**✅ Checkpoint (around 1:25):** you can show me your red-team table with five rows, and one test that performs an attack: red before your fix, or red when you remove the control. Two or three of you will screen-share. Then merge and tag, on `main`:

```
git switch main && git pull
git tag lab10-red-team && git push origin lab10-red-team
```

Fix not finished at 1:25? Tag anyway once the table and the failing test are merged, and finish the fix before Sunday. `resources/a-finding-becomes-a-test.md`.

## Studio · 13 min

- **Audit, Part B.** Open `docs/audit.md` (from `Lab-9/templates/audit.md`). Paste your table into B1. Fill the B2 lines you already have. A filled Part B: `examples/audit-part-b-campuspulse.md`.
- **AGENTS.md.** One line under Always: *every endpoint that reaches a model calls `allow()` first, text we did not write goes through `fence()`, and no key is ever in a file*.
- **Journal.** Your Week 10 entry in `docs/journal/<your-github-username>.md`: the pattern, the place untrusted text enters your product, and the attempt that worried you most.

Last 12 minutes: [HOMEWORK.md](HOMEWORK.md) on screen, line by line.

**Stretch, only if you finished early:**
- Write B3 now: what you store about a user, for how long, and how they delete it.
- Swap roles and run attacks 1 and 5 again. A second attacker finds different things.
- Add one refusal question from today's session to your golden set, so the gate keeps the fix in place.

---

## What your repo has at the end of Lab 10

| Path | Created in | Required |
|---|---|---|
| `src/guard.py` from the starter, three settings changed | Step 1 | yes |
| the three call sites: startup, endpoints, prompt | Step 1 | yes |
| `tests/test_guard.py`, four tests green | Step 1 | yes |
| `.env.example` committed · `.env` in `.gitignore` | Step 1 | yes |
| `docs/red-team.md`, five rows or more | Step 2 | yes |
| `tests/test_finding.py`, one test for one finding | Step 3 | yes |
| a red run and a green run of that test | Step 3 | for the Audit |
| `docs/delegation-log.md`, one new entry | Step 3 | yes |
| tag `lab10-red-team` on `main` | Checkpoint | yes |
| one AGENTS.md line · Week 10 journal entry | Studio | yes |
| `docs/audit.md`, Part B | Studio and after | for the Audit |

## Folder map of this lab

- [HOMEWORK.md](HOMEWORK.md) · what is due, and the Part B steps. The brief and the rubric are in the Lab 9 folder.
- `templates/` · `guard_starter.py`, `test_guard.py`, `red-team.md`, `attacks.md`, `test_finding_starter.py`, `env.example`.
- `examples/` · `red-team-campuspulse.md`, `audit-part-b-campuspulse.md`, and `campuspulse-guard/`: the Lab 9 reference plus `src/guard.py`, its eight tests, and `python -m demo.guard_demo flood|secrets|poster|nogate`.
- `resources/` · optional, and where the depth is: `the-three-settings.md`, `prompt-injection-and-the-fence.md`, `assume-the-model-is-fooled.md`, `red-teaming-your-own-product.md`, `a-finding-becomes-a-test.md`, and `setup-and-troubleshooting.md`.

---

## Homework

No weekly homework. Milestone 2 is due this Sunday. The deadline moved: it was Friday.

```text
Milestone 2 = Safety and Evaluation Audit · 10 points · one submission per team
Due: Sunday of the Lab 10 week = Sunday 13 December 2026, 23:59 (Tbilisi time)
Submit: docs/audit.md in your team repo, merged to main through a pull request, then every team member fills the submission form (link on Teams)
Deliver: Part A, evaluation (from Lab 9): your 10-question golden set running in CI, five answers scored by hand against your judge, one red run that blocked a merge and one green run, three real failures named. Part B, safety (from Lab 10): the results of attacking your own product, and one finding fixed with a test
Full brief, rubric and template: Lab-9/SAFETY-EVAL-AUDIT.md, Lab-9/MILESTONE-2-RUBRIC.md and Lab-9/templates/audit.md
```

Full notes: [HOMEWORK.md](HOMEWORK.md).
