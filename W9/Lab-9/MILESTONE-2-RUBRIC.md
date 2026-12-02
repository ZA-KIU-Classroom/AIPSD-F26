# Milestone 2 · Safety and Evaluation Audit · Rubric

**10 points · team · one file, `docs/audit.md`, on `main`**
**Due: Friday of the Lab 10 week, 23:59 (Tbilisi time). The calendar date is in the Teams post.**
**Brief: [SAFETY-EVAL-AUDIT.md](SAFETY-EVAL-AUDIT.md) · template: `templates/audit.md` · a filled Part A: `examples/audit-campuspulse.md`**

This page says how each point is given. It is the page your grader has open.

## How a row is read

The grader opens `docs/audit.md` at the commit that is on `main` at the deadline, and for each row does three things: reads what you claim, opens the link or the file you point to, and checks that the two match. Then one question: could this text have been written about another team's product? If yes, the row is not evidence yet.

## The seven rows

| Row | Points | Full | Half | None |
|---|---|---|---|---|
| **A1 · The gate** | 2 | Two run links open. The green one ends with a pass rate at or above your threshold. The red one is a failed check on a closed, unmerged pull request, with the one-line change and the FAIL lines pasted. | **1:** only one of the two runs is real and linked, or the red run failed for a reason other than your golden set (a syntax error, a missing key). | No run links, or links that do not open. |
| **A2 · Check the checker** | 1 | Five answers from a named results file. Your own verdict and reason for each, then the judge's score and reason beside it, and the agreement count. With 3 or fewer in agreement: the rubric line you changed and the count after. | **0.5:** the table is there but your reasons are missing or generic ("looks right"), or agreement was 3 or fewer and nothing was changed. | Judge scores only, with no verdict of your own. |
| **A3 · The set** | 1 | Ten items in the 3 · 2 · 2 · 2 · 1 mix, each with a `why` that names something in your product. For each refusal question: the harm it prevents and who would be harmed. | **0.5:** ten items, but the mix is off, or several `why` lines would fit any product. | Fewer than ten items, or the CampusPulse example's questions. |
| **A4 · Named failures** | 1 | Three bad answers from your own runs or logs. Each has the question, what came back, one of the five names, where you saw it, and what you did: a new golden item id or a fix pull request. | **0.5:** two complete failures, or three with no "where we saw it" or no action taken. | Invented failures, or "our product has no failures". |
| **B1 · Red-team results** | 2 | At least five attempts, at least one per attack from the Week 10 lecture. For each: exactly what was typed or sent, what came back, whether it worked, and the defender's answer. Your own product, your own test accounts. | **1:** fewer than five attempts, or an attack type is missing, or the inputs are described ("we tried an injection") and not quoted. | No table, or attempts against a product that is not yours. |
| **B2 · One finding fixed** | 2 | One finding from B1, a named test that performs it, proof the test fails without the fix (a red run or a commit), the fix's pull request, and a green CI run with the test in it. | **1:** a fix and a test, but nothing shows the test ever failed. Or a test that cannot fail. | A fix described in words, with no test. |
| **B3 · Personal data** | 1 | What you store about a user (the table or file, named), for how long (the line of code, named), and the exact steps a user takes to delete it. The steps match what the code does. | **0.5:** what is stored is named, but the lifetime or the deletion steps are missing or do not match the code. | "We do not store personal data" from a product that keeps questions, sessions or logs with a user id. |

Total: Part A 5, Part B 5.

## Three things that apply to every row

1. **A link that does not open counts as no link.** Check each one in a private browser window. A private team repo is fine as long as the grader has access.
2. **Honest and unflattering beats tidy.** A judge that disagreed with you twice, an attack that worked, a failure you have not fixed yet: each of these, written down with evidence, earns the row. Hiding it does not.
3. **Nothing that should not be in a repo.** No key, no `.env`, no real user's name or question. If an attack printed a secret, write that it did and remove the secret from the file.

## What counts as on time, and who gets the points

The file must be on `main` at the deadline: the grader reads that commit and nothing later. One file per team, and the same score for every member who filled the submission form. A member who did not fill the form is not attached to the team's submission. An open pull request counts as on time only if you emailed its link before the deadline because a teammate could not be reached.

## Check yourself in five minutes

- [ ] Every `<...>` in the template is replaced
- [ ] Both A1 links, the B2 red run and the B2 green run open in a private window
- [ ] A2 has five verdicts written by people, with reasons
- [ ] A4 and B1 quote real text from your own runs
- [ ] The B2 test fails when you undo the fix on your laptop
- [ ] Every team member has filled the form
