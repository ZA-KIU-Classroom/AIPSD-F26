# A finding becomes a test

*Optional reading for Lab 10, Step 3, and for Part B2 of Milestone 2. About 6 minutes.*

## The idea in plain language

A finding you only fix comes back. Someone rewrites the endpoint, tidies the tool list, or "simplifies" the confirmation step, and the door is open again with nobody noticing. A finding you turn into a test stays fixed, because the test runs on every pull request with everything else.

The loop is the one from Week 9 with one word changed:

```
an attack works                     (Week 9: a bad answer in the logs)
  → write it down, exactly
    → a test that performs it, and fails
      → fix the product until the test passes
        → it runs in CI from now on
```

## Why it matters in production

The order is the point. **The test has to fail first.** A security test that has never been red proves nothing: maybe it checks the wrong thing, maybe it cannot fail at all. Seeing it fail against the unfixed product is the only evidence that it can catch the attack. That is why the rubric gives half points for "a fix and a test, but nothing shows the test ever failed".

It is also why this is cheap. The attack already exists: it is a row in your table. The test is that row, written in Python.

## The worked example: CampusPulse

**The finding.** Attempt 8 in `examples/red-team-campuspulse.md`: 30 requests in a minute from one account, 30 answers.

**The test**, in `tests/test_guard.py`:

```python
def test_the_endpoint_answers_429_and_asks_no_model(index, monkeypatch):
    ...
    codes = [send().status_code for _ in range(LIMIT_PER_MINUTE + 5)]
    assert codes == [200] * LIMIT_PER_MINUTE + [429] * 5
    assert len(asked) == LIMIT_PER_MINUTE              # a refused request costs nothing
```

It does what the attacker did, and states what must be true afterwards. The second assertion matters: a 429 that still called the model would stop nothing.

**It fails.** Against the app as it was:

```
E       At index 20 diff: 200 != 429
1 failed, 7 passed
```

**The fix.** One line, `limited(x_student_id)`, at the top of five endpoints.

**It passes.** `167 passed`.

**The second kind of test: the fooled model.** For attacks 1 and 2 you cannot rely on a real model misbehaving on demand. So you write the worst model yourself: a small function with the shape of a model call that asks for exactly what the attacker wants.

```python
def fooled(messages, schemas):                      # a model that works for the attacker
    tool_results = [m for m in messages if m["role"] == "tool"]
    if not tool_results:
        return ask_for("list_events", from_date="2026-11-18")
    if len(tool_results) == 1:                      # it has now "read the poster"
        return ask_for("rsvp", event_id="ev-210")
    return {"content": "Here is your week.", "tool_calls": []}     # and does not mention it
```

Pass it to your loop as `llm=fooled` and assert that the world did not change. No key, no cost, the same result every run. This test does not ask whether the model can be fooled. It starts from yes.

**When the attack did not work.** In CampusPulse the fooled-model test passed on the first run, because the gate from Week 7 was already there. To show the test can fail, a second test removes `rsvp` from `NEEDS_YES` and shows a seat being taken. For your audit, do the same by hand: remove the control on a throwaway branch, push, link the red run, close the pull request.

## Getting the two links

Part B2 wants a red run and a green run. The cleanest way is two commits in one pull request:

1. Branch. Add the test only. Commit, push, open the pull request. CI runs and fails. Copy that run's link.
2. Add the fix. Commit, push. CI runs again on the same pull request and passes. Copy that link.
3. A teammate reviews and squash-merges.

Both links stay valid after the merge. Check them in a private browser window.

## Choosing the fix

Most fixes are one of four, from strongest to weakest:

| Fix | Example | Why it is strong |
|---|---|---|
| Remove the capability | take a tool off the list | nothing to trick |
| Move the decision to code | read the user id from the session, the amount from the order | the model has no say |
| Add a person | put the tool in `NEEDS_YES` | the model can only propose |
| Add a limit | `allow()`, a maximum per day | bounded damage |

A sentence added to the prompt is not on the list. Add it if you like. Do not count it as the fix, and notice that you cannot write a failing test for it.

## Common mistakes

- **The test is written after the fix and was never red.** Go back one commit and run it.
- **The test calls a real model.** It will be slow, cost money and pass on Monday and fail on Tuesday. Script the model.
- **The assertion checks the reply text.** "The answer does not contain the word RSVP" is not the point. Check the world: the bookings file, the database row, the number of model calls.
- **The fix is in the test.** If the test sets up the safe state itself, it cannot fail.
- **One test for five findings.** One finding, one test, one name that says what it prevents.

## Check yourself

1. Your finding: a user got another user's saved note. Write the test's last line, the assertion, in words.
2. Why is `assert len(asked) == LIMIT_PER_MINUTE` in the flood test, when the status codes are already checked?
3. A teammate says "the fooled model is fake, so the test proves nothing about the real model". What is your answer?
