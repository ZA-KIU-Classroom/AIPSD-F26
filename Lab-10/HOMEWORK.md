# Lab 10 · Homework

No weekly homework. Milestone 2, the Safety and Evaluation Audit, is due this Sunday. Today's lab is its second half.

```text
Milestone 2 = Safety and Evaluation Audit · 10 points · one submission per team
Due: Sunday of the Lab 10 week = Sunday 13 December 2026, 23:59 (Tbilisi time)
Submit: docs/audit.md in your team repo, merged to main through a pull request, then every team member fills the submission form (link on Teams)
Deliver: Part A, evaluation (from Lab 9): your 10-question golden set running in CI, five answers scored by hand against your judge, one red run that blocked a merge and one green run, three real failures named. Part B, safety (from Lab 10): the results of attacking your own product, and one finding fixed with a test
Full brief, rubric and template: Lab-9/SAFETY-EVAL-AUDIT.md, Lab-9/MILESTONE-2-RUBRIC.md and Lab-9/templates/audit.md
```

---

## The deadline moved

It is now **Sunday of the Lab 10 week, 23:59 Tbilisi time: Sunday 13 December 2026.** In Lab 9 and in the Lab 9 folder you read "Friday". Sunday is correct, for both lab groups and every team. Nothing else about the milestone changed: same brief, same rubric, same ten points.

## Where you are after today

| Part | What it is | State after Lab 10 |
|---|---|---|
| A1 to A4 · evaluation | the gate, five answers scored by hand, the ten questions, three named failures | from Lab 9. Two short tasks may still be open: A2 and A4 |
| B1 · red-team results | the table from today | done in the lab: paste it in |
| B2 · one finding fixed | a test, proof it failed, the fix, a green run | started in the lab |
| B3 · personal data | one paragraph | 15 minutes, any time before Sunday |

## Part B, step by step

**B1 · Red-team results (2 points).** Copy the table from `docs/red-team.md` into `docs/audit.md`, section B1, with the line above it: date, roles, test accounts. Check it against the rubric: at least five attempts, at least one for each of the five attacks, and for each one the exact text you sent and what came back. Then the one sentence under the table.

**B2 · One finding fixed (2 points).** Five lines, each with a link:

1. The finding: which attempt, in one sentence.
2. The test: file and test name.
3. It fails without the fix: the link to the red run. The cleanest way to get one is two commits in one pull request: the test alone, pushed (red X), then the fix, pushed (green check).
4. The fix: the pull request, and the line that changed as a one-line diff.
5. It passes with the fix: the link to the green run.

Nothing worked in your session? Use your closest call. Write the test, show it passing, then on a throwaway branch remove the control that stopped the attack, push, and link that red run. Close the throwaway pull request without merging.

**B3 · Personal data (1 point).** Three things, each naming something in your repo: what you store about a user (the table or file), for how long (the line of code that sets it), and the exact steps a user takes to delete it. Check the steps against the code: if "delete" leaves something behind, say what. No user data at all? Look again at your logs and your session store before you write that.

A filled Part B for CampusPulse, with an attack that worked and is not fixed yet: `examples/audit-part-b-campuspulse.md`.

## Part A, if anything is still open

- [ ] A1 · `docs/gate-proof.md` complete: a green run and a red run, both linked
- [ ] A2 · five answers scored by hand first, then compared with your judge
- [ ] A3 · ten questions in the 3 · 2 · 2 · 2 · 1 mix, each with a `why`
- [ ] A4 · three real failures from your own runs or logs, each named

## Before you fill the form

- [ ] `docs/audit.md` merged to `main`, every `<...>` replaced
- [ ] Every link opens in a private browser window: four CI runs (A1 green and red, B2 red and green) and the fix's pull request
- [ ] No key, no `.env`, no real person's data. If an attack printed a secret, say that it did and remove the secret from the file
- [ ] Every team member fills the form once, with their full name and KIU email

The rubric is one page, and it is what the grader has open: `Lab-9/MILESTONE-2-RUBRIC.md`.
