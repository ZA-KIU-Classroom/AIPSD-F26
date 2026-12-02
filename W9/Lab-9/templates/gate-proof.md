# <Product name> · Proof That the Gate Blocks

Save as `docs/gate-proof.md`. Every line comes from your own repo. If a cell would be a guess, the gate is not proven yet.

**Golden set:** `evals/golden.yaml` at commit `<short SHA>` · 10 items · types: `<paste the counts, for example factual 3, reasoning 2, edge 2, refusal 2, format 1>`
**Judge model:** `<JUDGE_MODEL from evals/judge.py>` · **Answering model:** `<the model your product uses>`

## The green run

Pull request `#<number>` (the one that added the gate) · run link `<url>` · last line of the output, pasted:

```
<n>/10 passed · pass rate <x.xx> · threshold 0.7
```

## The red run

Branch `<name>` · the one-line change you made to break your own product, as a diff:

```
<- the line before>
<+ the line after>
```

Pull request `#<number>` (closed, not merged) · run link `<url>` · the lines that failed, pasted from the run:

```
<FAIL lines with their reasons>
<n>/10 passed · pass rate <x.xx> · threshold 0.7
```

The exact text GitHub showed on the merge button: `<text>`

## What the red run taught us

Two or three sentences. Which question caught the change, and was it the one you expected? Name the item id. If a question you thought was strong passed anyway, say which and why.

## One failure the code checks could not see

Paste one line starting with `judge` from any of your runs, or write "none yet: every failure so far was caught by a code check" and name the kind of wrong answer you think only a judge would catch in your product.
