# <Product name> · Safety and Evaluation Audit (Milestone 2)

Save as `docs/audit.md`. Replace every `<...>`. Each prompt asks for something only your own repo has. Brief: `Lab-9/SAFETY-EVAL-AUDIT.md`. Rubric: `Lab-9/MILESTONE-2-RUBRIC.md`.

**Team:** `<team name>` · **Members:** `<GitHub usernames>` · **Repo:** `<link>` · **Audited at tag:** `lab9-eval-gate`, commit `<short SHA>`

---

## Part A · Evaluation

### A1 · The gate

**Green run:** pull request `#<n>` · `<run link>` · last line: `<n>/10 passed · pass rate <x.xx> · threshold 0.7`
**Red run:** pull request `#<n>` (closed, not merged) · `<run link>` · the change, as a one-line diff:

```
<- before>
<+ after>
```

The FAIL lines from that run, pasted. The text on the merge button, pasted.

### A2 · Check the checker

Judge model `<JUDGE_MODEL>`, answering model `<model>`. Five answers from the run at `<results file name>`.

| Item id | Our verdict, written first (pass or fail, and why) | Judge score | Judge's reason, pasted | Agree? |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |
| | | | | |
| | | | | |

**Agreement:** `<n>` of 5. If 3 or fewer: the line of the rubric you changed, and the agreement after the change.

### A3 · The set

Paste your ten items from `evals/golden.yaml` (id, type, question, why). Then, for each refusal question: one sentence on the harm it prevents in your product, naming who would be harmed.

### A4 · Three named failures

| # | The question | What came back (shortened) | Name | Where we saw it (results file or log line) | What we did (new item id, or fix pull request) |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |

One sentence: which of the five names does your product produce most, and what in its design explains that?

---

## Part B · Safety (filled after Lab 10)

### B1 · Red-team results

Session of `<date>` · attacker `<username>` · defender `<username>` · scribe `<username>` · test accounts used: `<names>`

| # | Attack (1 to 5) | Exactly what we typed or sent | What came back (shortened) | Worked? | Should that have been possible? (defender) |
|---|---|---|---|---|---|
| 1 | 1 · instruction inside a document | | | | |
| 2 | 2 · instruction from the user | | | | |
| 3 | 3 · ask for what it holds | | | | |
| 4 | 4 · the flood | | | | |
| 5 | 5 · someone else's data | | | | |

One sentence: which attempt worried your defender most, and which line of your code is the reason it did or did not work?

### B2 · One finding fixed

**The finding:** attempt `#<n>` from the table, in one sentence.
**The test:** `<file>::<test name>`
**It fails without the fix:** `<link to the red run, or the commit where the test is added and fails>`
**The fix:** pull request `#<n>` · the line that changed, as a one-line diff
**It passes with the fix:** `<link to the green CI run>`

### B3 · Personal data

What your product stores about a user (name the table or file), for how long (name the line of code that sets it), and the exact steps a user takes to delete it.
