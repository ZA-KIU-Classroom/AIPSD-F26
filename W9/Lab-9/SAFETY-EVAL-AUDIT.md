# Milestone 2 · Safety and Evaluation Audit

**10 points · capstone milestone · one submission per team**
**Due: Friday of the Lab 10 week, 23:59 (Tbilisi time). The calendar date is in the Teams post.**
**Submit: `docs/audit.md` in your team repo, merged to `main`, then every team member fills the form (link on Teams)**
**Template: `templates/audit.md` · a filled Part A: `examples/audit-campuspulse.md` · rubric: [MILESTONE-2-RUBRIC.md](MILESTONE-2-RUBRIC.md)**

The Audit answers one question about your product: how do you know it is good, and how do you know it is safe? Not in adjectives. In runs, links and numbers from your own repo.

## What you hand in

One file, `docs/audit.md`, in two parts.

| Part | What it shows | Where the work happens | Points |
|---|---|---|---|
| **A1 · The gate** | A green run, and a red run that blocked a merge | Lab 9, Step 3 | 2 |
| **A2 · Check the checker** | Five answers you scored by hand, next to your judge's scores | after Lab 9, 20 minutes | 1 |
| **A3 · The set** | Ten questions, 3 · 2 · 2 · 2 · 1, each with a `why` | Lab 9, Step 1 | 1 |
| **A4 · Named failures** | Three real bad answers, each named, each turned into a question or a fix | after Lab 9, 30 minutes | 1 |
| **B1 · Red-team results** | What you tried against your own product and what happened | Lab 10 | 2 |
| **B2 · One finding fixed** | The fix, and a test that fails without it | Lab 10 and after | 2 |
| **B3 · Personal data** | What you store about a user, for how long, and how they delete it | after Lab 10, 15 minutes | 1 |

## How it is graded

The rubric, with what earns full, half and no points in each row, is [MILESTONE-2-RUBRIC.md](MILESTONE-2-RUBRIC.md).

Each row is graded on evidence. A row earns its points when a reader can open the link or the file and see the thing you describe. A row earns nothing for a claim with no link, or for text that would be equally true of another team's product.

Two rules that cost teams points every semester:

1. **A red run that never happened is not a red run.** The link must open a failed check on a closed pull request.
2. **"Our product has no failures" is not an answer to A4.** Run your ten questions three times, read the answers, and you will find some.

## Part A in detail

**A1 · The gate.** Copy from your `docs/gate-proof.md`: both run links, the one-line change that broke your product, the FAIL lines.

**A2 · Check the checker.** Pick five answers from a live run. Before you look at the judge's score, write pass or fail for each yourself, with a reason. Then put the judge's score beside yours. Agree on four or five: say so. Agree on three or fewer: change the rubric, run again, and show both versions.

**A3 · The set.** Paste the ten items. For each of the two refusal questions, say what harm the refusal prevents in your product.

**A4 · Named failures.** Three bad answers from your own runs or logs. For each: the question, what came back, one of the five names (`wrong_fact`, `missing_citation`, `should_have_refused`, `should_have_answered`, `bad_format`), and what you did: a new golden question, or a fix with its pull request. Guide: `resources/naming-failures.md`.

## Part B in detail

The method is from the Week 10 lecture, and you do it in Lab 10: three roles (attacker, defender, scribe), thirty minutes, against your own product with your own test accounts.

**B1 · Red-team results.** The scribe's table: at least five attempts, at least one for each of the five attacks from the lecture (an instruction inside a document, an instruction from the user, ask for what it holds, the flood, someone else's data). For each: exactly what was typed or sent, what came back, whether it worked, and the defender's answer to "should that have been possible?". Attempts that failed belong in the table too.

**B2 · One finding fixed.** Pick one attempt that worked, or the one that came closest. Write a test that performs it. Show the test failing without the fix (a run link or a commit), then the fix's pull request, then the test passing in CI. If nothing worked, write the test for your closest call and show it failing when you remove the control that stopped it.

**B3 · Personal data.** What your product stores about a user (name the table or file), for how long (name the line of code), and the exact steps a user takes to delete it.

## What counts as late, and who submits

The file must be on `main` at the deadline. One file per team. Every team member fills the form, because the form is how your name is attached to the team's work. An open pull request does not count as on time unless you emailed its link before the deadline because a teammate could not be reached.
