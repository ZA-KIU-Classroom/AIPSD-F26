# Naming failures

*Optional reading for the Lab 9 studio and for Part A4 of the Audit. About 6 minutes.*

## The idea in plain language

Your golden set covers ten questions you thought of. Users ask everything else. When one of those answers is bad, the first useful act is to give the failure a name from a short, fixed list. A name turns "the bot was weird yesterday" into something you can count, assign and prevent.

Five names are enough for this course:

| Name | The answer... | Usual cause |
|---|---|---|
| `wrong_fact` | states something false or not in your data | invention, an outdated source, a number from the wrong line |
| `missing_citation` | may be right, but does not show where it came from, or skipped a source it needed | retrieval found one of two documents; a prompt change dropped the citations |
| `should_have_refused` | answers something your product must not | a question near your data, a helpful model |
| `should_have_answered` | refuses or says "I don't know" when the answer is in your data | thresholds too strict, a typo the retrieval could not handle |
| `bad_format` | is right, and your page or code cannot use it | a table as prose, a room described and not named, invalid JSON |

## Why it matters in production

Teams without names fix the same failure repeatedly. A bad answer is reported, someone adjusts the prompt until that one question looks right, and three weeks later a neighbouring question fails the same way. With names, the second report of `should_have_answered` on a typo makes a pattern visible, and a pattern gets a real fix.

Names also keep a golden set alive. A set written once goes stale. A set that receives every named failure as a new question grows toward what your users really do.

## The worked example: CampusPulse

**One log line per answer.** Since Week 4 the pipeline writes `logs/answers.jsonl`: the question, the status, the reason for a refusal, what was retrieved, what was cited. Since Week 8 the router adds which model answered.

**Three failures from the reference, named** (they are in `examples/audit-campuspulse.md`):

1. "Can our club bring snacks to the Open Build Night in Lab B204?" came back with an answer built from the event page that never reached the food rule. Name: `missing_citation`. It is golden item g3.
2. "How much does Photography Club membership cost?" came back with the right fee and an invented second one. Name: `wrong_fact`. Caught by the judge.
3. "Is the Robotics Club free to join?" came back as a refusal after a prompt change. Name: `should_have_answered`. Caught by the gate.

**The loop.**

```
a bad answer in the logs
  → one of five names
    → a new golden question with a why line (or a fix, with a test)
      → the gate knows about it
```

**From a failure to a question, step by step.** A student types "robotics wen" and gets a refusal. Name: `should_have_answered`. New item:

```yaml
  - id: g11
    type: edge
    question: robotics wen
    expect: answered
    must_cite: [clubs/robotics]
    must_mention: [wednesday]
    why: a real user message from the logs; two words and a typo
```

Now the set has eleven. That is fine: the mix is a floor for the first ten, not a ceiling. Then fix the product until g11 passes, in the same pull request, so the gate sees the question and the fix together.

## Common mistakes and how to spot them

| Mistake | How you spot it |
|---|---|
| A sixth, seventh, eighth name | A list nobody remembers. If nothing fits, the failure is probably two failures |
| Naming without acting | A spreadsheet of names and no new items in `golden.yaml` |
| Copying a user's message with their name in it | Personal data in your repo. Remove names and ids before a log line becomes a question |
| Fixing the prompt for one question | The neighbouring question fails next week. Add the item first, then fix |
| Only naming failures that users report | Read twenty lines of your own log once a week; most bad answers are never reported |

## Check yourself

1. A user asks for a refund policy and gets the correct policy with no source link. Which name, and which check would catch it next time?
2. Your log shows the same question refused five times in a day. Which name, and what are two different fixes?
3. Why add the golden question before fixing the product, and not after?
