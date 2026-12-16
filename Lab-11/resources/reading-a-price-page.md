# Reading a price page

*Optional reading for Lab 11, Step 3. About 7 minutes.*

## The idea in plain language

A model's price page gives two numbers: US dollars per million tokens in, and per million tokens out. Nobody can picture a million tokens. Your judges, your users and your future self can picture a thousand questions. The middle column of your table turns one into the other, with arithmetic you can check by hand.

The other two columns, the golden set and the wait, you cannot look up. You measure them, on your product, with your questions, on a date.

## The arithmetic, once by hand

You need three things:

1. **Tokens in** for one ordinary question in your product: the prompt, the retrieved sources, the history. Read it from `logs/usage.jsonl`, the `tokens_in` field, over a few real questions. Do not guess from the question's length: the question is the smallest part of what you send.
2. **Tokens out** for one ordinary answer: the `tokens_out` field.
3. **The two prices** from the price page, in `PRICES` in `src/providers.py`.

CampusPulse, with 350 tokens in and 45 out per question, on the `cheap` path at 0.75 in and 3.75 out:

```
in:   1,000 questions × 350 tokens = 350,000 tokens = 0.35 million × $0.75 = $0.2625
out:  1,000 questions ×  45 tokens =  45,000 tokens = 0.045 million × $3.75 = $0.1688
                                                          per 1,000 questions = $0.43
```

That is the first number in CampusPulse's table, and `evals/benchmark.py` does exactly this sum. Do it once by hand for your own `cheap` path and check it against your table. If the two disagree, one of them has the wrong token counts.

## The same sum for every CampusPulse path

Prices read on 8 December 2026 for the Week 11 lecture.

| Path | Model | In / out per million | Per 1,000 questions |
|---|---|---|---|
| `cheap` | `google/gemini-3.8-flash` | $0.75 / $3.75 | $0.43 |
| `backup` | `anthropic/claude-haiku-5.5` | $0.10 / $0.50 | $0.06 |
| `flagship` | `anthropic/claude-sonnet-5.5` | $2.00 / $10.00 | $1.15 |
| `open-hosted` | `openai/gpt-oss-20b` | $0.017 / $0.085 | $0.01 |
| `open` | `gpt-oss:20b`, on a laptop | none | no bill |

Two things in that table are worth a second look.

**The path called "cheap" is not the cheapest.** A path name is a job, not a promise. CampusPulse's `cheap` path was chosen in Week 8 for speed and answers at a low price; the backup's price, read in November, turned out lower. That is exactly the kind of change the table is for: when the numbers move, the decision line in `docs/decisions/` says which number would make you switch, and you re-run the table.

**Prices carry conditions.** The note above `PRICES` in the example records that the `gemini-3.8-flash` price read in October was promotional, with a higher price from 2027. A cost answer on Demo Day that is true only until January is still true, if you say so. That is why `PRICES_CHECKED` exists and why the table prints it.

## Why output tokens matter more than they look

On every hosted path in the table, output costs five times as much per token as input. In the CampusPulse sum, 45 tokens out cost almost two thirds as much as 350 tokens in. So:

- An answer that rambles costs more than a long prompt. A limit on answer length is a cost control.
- Retrieval that sends ten sources instead of five raises the input side. The Week 4 decision on `k` was also a price decision.
- A model that "thinks" before answering may bill those thinking tokens as output. Check the price page and your usage log for a model that does this; the log is the truth.

## No bill is not free

A model on your laptop sends no invoice. It still costs:

- **Time.** The median wait column will usually be longer than for a hosted path. A student who waits twelve seconds is paying.
- **Hardware.** It runs on the laptop that has about 16 GB of memory, and only while that laptop is on.
- **Electricity**, which nobody in this course will measure, and which is real.

Write "no bill" in the table, not "$0.00", and say in your decision what it does cost you.

## Where the 1,000 comes from

A thousand questions is roughly a busy day for a campus product with a few hundred users. It is small enough to picture and large enough that a cost of a fraction of a cent per question becomes a number you can compare. If your product is used differently, say a code review bot that sends 6,000 tokens per pull request, keep the column at 1,000 and say in one line what one of your "questions" is.

## What a judge will ask, and what you show

"What does it cost?" The answer is a sentence and a file: *"Forty-three cents per thousand questions on our default path, from the price pages on 8 December, and here is the table with today's golden set score next to it."* Then the log line for the answer you just demoed, which shows the path and the cost of that one question.

## Check yourself

1. Your product sends 1,200 tokens in and 300 out per question on a model at $0.75 / $3.75. What is the cost per 1,000 questions?
2. Your teammate's table says $0.43 and yours says $0.12 for the same path. Name two possible reasons.
3. Why is "no bill" not the same as "free" in your decision line?

*Answer to 1: 1.2 × 0.75 + 0.3 × 3.75 = $0.90 + $1.125 = $2.03 per 1,000 questions.*
