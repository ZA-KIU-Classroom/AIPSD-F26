# Lab 9 · Homework

No weekly homework. One capstone milestone is released today: Milestone 2, the Safety and Evaluation Audit.

```text
Milestone 2 = Safety and Evaluation Audit · 10 points · one submission per team
Due: Friday of the Lab 10 week, 23:59 (Tbilisi time)
Submit: docs/audit.md in your team repo, merged to main through a pull request, then every team member fills the submission form (link on Teams)
Deliver: Part A, evaluation (from Lab 9): your 10-question golden set running in CI, five answers scored by hand against your judge, one red run that blocked a merge and one green run, three real failures named. Part B, safety (from Lab 10): the results of attacking your own product, and one finding fixed with a test
Full brief, rubric and template: Lab-9/SAFETY-EVAL-AUDIT.md, Lab-9/MILESTONE-2-RUBRIC.md and Lab-9/templates/audit.md
```

---

## The deadline, in plain words

Friday of the week Lab 10 runs, at 23:59 Tbilisi time. Both lab groups and every team have the same deadline. The exact calendar date is in the Teams post. This replaces "one week after Lab 10", which you heard in the Week 9 lecture and in Lab 9.

## How it is graded

Row by row, on evidence. The rubric is one page: [MILESTONE-2-RUBRIC.md](MILESTONE-2-RUBRIC.md). Read it before you write a word.

## Why it is due after Lab 10 and released now

The Audit has two halves. You build the evaluation half today, while it is fresh: Part A is your Lab 9 work plus two short tasks. The safety half needs the Week 10 lecture and Lab 10, where you attack your own product. Part B has only the days between Lab 10 and that Friday, so finish Part A before Lab 10 starts.

## Part A, to finish before Lab 10 (about one hour as a team)

- [ ] A1 · The gate: `docs/gate-proof.md` from today's lab, complete
- [ ] A2 · Check the checker: five answers scored by hand, then compared with your judge
- [ ] A3 · The set: your ten questions and their `why` lines, in the 3 · 2 · 2 · 2 · 1 mix
- [ ] A4 · Three real failures from your own runs or logs, each given one of the five names, each turned into a golden question or a fix

## Part B, after Lab 10

- [ ] B1 · Your red-team results: what you tried against your own product, and what happened
- [ ] B2 · One finding fixed, with a test that fails without the fix
- [ ] B3 · What personal data your product stores, and how a user deletes it

The steps for Part B arrive with Lab 10. The method is in the Week 10 lecture: three roles, five attacks, one finding turned into a test.

## Before you fill the form

- [ ] `docs/audit.md` merged to `main`, every `<...>` replaced
- [ ] Every link opens: two CI runs, the fix's pull request
- [ ] No key, no `.env`, no personal data, and no real user's question quoted without removing names
- [ ] Every team member fills the form once, with their full name and KIU email
