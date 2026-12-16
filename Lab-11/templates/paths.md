# <Product name> · Paths · <date>

Save as `docs/paths.md`. Normally `python -m evals.benchmark <path> <path>` writes this file for you; this template is for a team that runs the questions by hand (the "One step lighter" and "Catching up" rows), or wants to check what the script wrote.

`python -m evals.benchmark <the command you ran, or "by hand">`

| PATH | MODEL | USD PER 1,000 QUESTIONS | GOLDEN SET | MEDIAN WAIT |
|---|---|---|---|---|
| `<cheap>` | `<model, exactly as in PATHS>` | `<$0.00>` | `<passed>/<asked>` | `<ms or s>` |
| `<second path>` | `<model>` | `<$0.00, or "no bill">` | `<passed>/<asked>` | `<ms or s>` |

Prices from the price pages, checked `<PRICES_CHECKED in src/providers.py>`, for `<tokens in>` tokens in and `<tokens out>` out per question. Golden set and wait measured on `<date>`.

## How each number was made

- **USD per 1,000 questions:** (tokens in × price in + tokens out × price out) ÷ 1,000,000 × 1,000. The prices are USD per million tokens from the supplier's price page. The token counts are one ordinary question in YOUR product: read them from `logs/usage.jsonl`, do not guess. A model on your own laptop is "no bill", not $0.00 forever: say so in the decision.
- **Golden set:** your questions from Lab 9, through your product, judge included, on that path. Fewer than ten? Write how many you asked: 6/7 is a result; 6/10 with three questions missing is not.
- **Median wait:** the middle value of the seconds each question took. Not the average: one slow answer should not hide nine fast ones.

## What the table says

`<One or two sentences in your own words. Which path is cheaper, which scores better, and by how much. If the second path dropped questions, which ones and why.>`
