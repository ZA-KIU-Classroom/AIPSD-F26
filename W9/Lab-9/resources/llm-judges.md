# Judges: a second model that reads

*Optional reading for Lab 9, Step 2. About 8 minutes.*

## The idea in plain language

Some properties of an answer can be checked by code: did it refuse, did it cite the right source, does it contain an exact phrase, does it fit a pattern. Those checks are free and never change their mind.

Other properties need reading. An answer can cite the right regulation, contain "five working days", and then add a sentence about a fee that the regulation never mentions. Every code check passes. A judge is a second model call that reads the answer next to its sources and returns a score.

The rule for this course: **code first, then the judge.** The judge only sees answers that already passed every code check, and it is asked one narrow question.

## Why it matters in production

Teams that skip the judge ship answers that are well cited and partly invented. Teams that use only a judge pay for a model to check things a regular expression could, and inherit its moods. And teams that trust a judge without ever checking it have replaced one unverified model with two.

Researchers who study model-graded evaluation report a recurring effect: a model asked to grade text tends to rate output from its own family more favourably than output from others. You do not need to settle how large that effect is to act on it. Using a judge from a different provider costs nothing extra and removes the question.

## The worked example: CampusPulse

`examples/campuspulse-evals/evals/judge.py`, all of it:

```python
JUDGE_MODEL = "anthropic/claude-haiku-5.5"     # not the family that wrote the answer
THRESHOLD = 0.70

RUBRIC = """You are grading an answer from a campus assistant.
Question: {question}
Sources the assistant was given:
{sources}
Answer: {answer}
Is every claim in the answer supported by the sources? Score from 0 to 1.
Reply with a score and one sentence of reason."""

def judge(question, sources, answer):
    prompt = RUBRIC.format(question=question, sources=sources, answer=answer)
    reply = complete_json(prompt, schema=SCORE, model=JUDGE_MODEL)
    return reply["score"], reply["reason"]
```

Four decisions are in those lines.

1. **Another family.** CampusPulse answers with a Gemini model, so the judge is a Claude model.
2. **One question.** "Is every claim supported by the sources?" Not "is this good?". If you need a second property, such as tone, write a second rubric and a second score. One rubric asking for three things gives you a number you cannot interpret.
3. **The sources are in the prompt.** A judge without the sources is grading from its own memory, which is the failure you are trying to catch.
4. **A reason, in words.** When an item fails, the report prints `judge 0.40: the answer states 35, which is not in the sources`. A bare 0.40 would tell you nothing to fix.

And in `evals/run_golden.py`:

```python
def passes(item, result, judge=judge):
    ok, why = score(item, result)                  # the code checks
    if ok and judge and item["expect"] == "answered":
        points, reason = judge(item["question"], sources_text(result), result.text)
        if points < THRESHOLD:
            ok, why = False, [f"judge {points:.2f}: {reason}"]
    return ok, why
```

`judge` is a parameter, so tests pass in a fake one and decide the score. Refusals never reach the judge: there is no answer text to grade.

Run `python -m demo.gate_demo fee` to watch it work: the answerer adds an invented fee and cites a real page for it; every code check passes; the judge fails the items.

**Check the checker.** Before trusting scores, take five answers. Write your own pass or fail for each first. Then compare. Four or five agreements: carry on. Three or fewer: the rubric is unclear, so fix the rubric. The CampusPulse example in `examples/audit-campuspulse.md` records one disagreement and what it revealed.

**The starter differs in one way.** `templates/judge_starter.py` asks for JSON in plain text and finds it with a regular expression, because not every team has a schema-constrained call. If the reply cannot be read, the score is 0.0: no evidence is not a pass.

## Common mistakes and how to spot them

| Mistake | How you spot it |
|---|---|
| Judge and answerer from the same family | Compare the two model strings before the slash |
| A rubric that asks for several things | The reasons talk about tone on a question about facts |
| The judge runs on every item | Your bill, and judge reasons on items that already failed a code check |
| No sources passed to the judge | `{sources}` is empty in a printed prompt. Print one |
| Scores trusted without a hand check | Nobody on the team can say how often they agree with it |
| A threshold lowered to get green | The diff of `THRESHOLD` in your history |

## Check yourself

1. Your judge gives 0.9 to an answer you would fail. Name the two things you could change and which you try first.
2. Why does a refusal skip the judge?
3. The judge call times out in CI. Should the item pass, fail, or be skipped? Defend it in one sentence.
