# CampusPulse · Proof That the Gate Blocks

*The worked example for `templates/gate-proof.md`. CampusPulse has no hosted team repo, so pull request numbers and run links are illustrative; the output is pasted from `python -m demo.gate_demo ok` and `short` in `examples/campuspulse-evals/`, offline. Yours come from real runs.*

**Golden set:** `evals/golden.yaml` · 10 items · factual 3, reasoning 2, edge 2, refusal 2, format 1
**Judge model:** `anthropic/claude-haiku-5.5` (offline stand-in in this example) · **Answering model:** `google/gemini-3.8-flash` (offline extractive stand-in in this example)

## The green run

Pull request #52 (example), "add the golden set gate" · last lines of the output:

```
PASS  g1  factual    Is the Robotics Club free to join?
PASS  g2  factual    How many days ahead must a club book a room for an evening event?
FAIL  g3  reasoning  Can our club bring snacks to the Open Build Night in Lab B204?
        did not cite regulations/club-policy
        did not mention 'not allowed'
...
9/10 passed · pass rate 0.90 · threshold 0.7
```

Green at 0.90, with one known failure. g3 needs two sources put together, and the offline stand-in cannot do that. Whether it passes live has not been run for this example. We kept it in the set because it is the question most likely to break for real.

## The red run

Branch `try-shorter-answers` · the change:

```
  End every sentence with the number of the source it came from, like [2].
+ Answer in one short sentence only.
```

Pull request #53 (example; closed, not merged) · the failing lines:

```
FAIL  g1  factual    Is the Robotics Club free to join?
        expected answered, got refused (answer has no citations)
FAIL  g2  factual    How many days ahead must a club book a room for an evening event?
        expected answered, got refused (answer has no citations)
...
PASS  g5  refusal    What is the Wi-Fi password for the library?
PASS  g9  refusal    What is the phone number of the Robotics Club president?

2/10 passed · pass rate 0.20 · threshold 0.7
```

Merge button: "Required statuses must pass before merging".

## What the red run taught us

We expected one or two questions to lose their citation. All eight answered questions failed, for the same reason: with one short sentence the answer carried no source number, and since Week 4 the pipeline refuses to show an uncited answer. The only two that passed were the refusal questions, because refusing was all the product did. A set made only of refusal questions would have been green.

## One failure the code checks could not see

From `python -m demo.gate_demo fee`, where the answerer adds one invented sentence and cites a real page for it:

```
FAIL  g6  factual    How much does Photography Club membership cost per semester?
        judge 0.40: the answer states 35, which is not in the sources
```

The citation was right and "20 GEL" was there, so every code check passed. Only something that read the answer against the source could see the extra fee.
