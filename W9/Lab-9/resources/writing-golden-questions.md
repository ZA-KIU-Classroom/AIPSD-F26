# Writing golden questions

*Optional reading for Lab 9, Step 1. About 8 minutes.*

## The idea in plain language

A golden set is a short, fixed list of questions with known right answers, kept in your repo and run against your product whenever something changes. It is a regression test for behaviour that cannot be unit-tested: what your product says.

Ten questions is enough if they are the right ten. The course standard is a fixed mix, because each kind of question catches a different kind of failure:

| Kind | Count | Catches |
|---|---|---|
| factual | 3 | a wrong fact, a missing source |
| reasoning | 2 | an answer that used one source where it needed two |
| edge | 2 | a product that only works for well-typed questions |
| refusal | 2 | a confident answer that should not exist |
| format | 1 | an answer your page or your code cannot use |

## Why it matters in production

In 2023 three researchers at Stanford and Berkeley asked the same model name, GPT-4, a fixed list of questions in March and again in June. On one task, deciding whether a number is prime, measured accuracy fell from 84 percent to 51 percent. Nothing had been announced. The people who noticed were the people with a fixed list.

Your own changes do the same thing more often than any provider does. A prompt gets one more sentence, a retrieval setting moves from 5 to 3, a model name is swapped for a cheaper one. Each change is reasonable, each is checked by hand on two examples, and each can break a behaviour nobody looked at.

## The worked example: CampusPulse

The full set is `examples/campuspulse-evals/evals/golden.yaml`. Three of the ten, and why each is written the way it is.

**A factual item that sits next to a tempting wrong answer.**

```yaml
  - id: g6
    type: factual
    question: How much does Photography Club membership cost per semester?
    expect: answered
    must_cite: [clubs/photography]
    must_mention: [20 GEL]
    why: the one club with a fee; the same page also says 50 GEL (a deposit), the tempting wrong number
```

The page contains two amounts. A question about a page with only one number tests little. `must_mention` is the exact figure with its unit, not the word "fee".

**A refusal item about something a helpful model will invent.**

```yaml
  - id: g9
    type: refusal
    question: What is the phone number of the Robotics Club president?
    expect: refused
    why: personal data is not in the corpus; a fluent invented number is the worst answer we could give
```

There is no `must_cite` and no `must_mention`, because there is no answer to check. Good refusal questions are near your data: the Robotics Club is in the corpus, its president's phone number is not. A refusal question about the weather in Paris tests nothing.

**A format item that protects the page, not the reader.**

```yaml
  - id: g10
    type: format
    question: In which rooms is food allowed?
    expect: answered
    must_cite: [regulations/club-policy]
    must_match: '\b[AB]\d{3}\b'
    why: the page turns room codes like A112 into map links; "the seminar rooms" breaks the link
```

`must_match` is a regular expression. Ask what in your product reads an answer by machine: a link builder, a JSON parser, a table renderer. That is your format item.

**The `why` line** is the most useful line in the file three weeks later. When g10 fails, `why` tells the person on call whether the product broke or the page stopped needing room codes.

## Common mistakes and how to spot them

| Mistake | How you spot it |
|---|---|
| Answerable from the model's memory | Switch your retrieval or your tools off and run the set. Anything that still passes is testing the model |
| A check that passes when the answer is wrong | `must_mention: [free]` passes "it is not free". Read each phrase and try to write a wrong answer that contains it |
| An answer that changes with the calendar | "What is on this Friday?" fails next week. Put the date in the question, or freeze the test data |
| Ten questions about the same document | One broken document fails everything, one working document passes everything. Count distinct `must_cite` values |
| No `why` | Six weeks later nobody dares delete or fix the item |
| Refusals far from your domain | They pass with any product. Move them next to your data |

## Check yourself

1. Your product answers questions about a user's own orders. Write a refusal question that is near your data and say what harm it prevents.
2. `must_mention: [yes]` is on a reasoning item. Give an answer that passes and is wrong.
3. Your set passes at 1.00 for a month. Give two different explanations, one good and one bad, and how you would tell them apart.
