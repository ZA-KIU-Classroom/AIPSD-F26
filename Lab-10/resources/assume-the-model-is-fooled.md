# Assume the model is fooled

*Optional reading for Lab 10, Steps 2 and 3. About 8 minutes.*

## The idea in plain language

You cannot make a model immune to clever text. So stop asking "can it be tricked?" and ask the question you can answer: **when it is tricked, what can it do?**

Least privilege is an old rule from operating systems: every part of a system gets the smallest set of permissions its job needs, and no more. For a model that means four decisions, all made in code, none made by the model:

| Decision | Where it lives | A fooled model... |
|---|---|---|
| Which tools exist | the tool list (Lab 5) | cannot call a tool nobody built or offered |
| What each tool accepts | the contract (Lab 5) | cannot fill in an argument that is not there |
| Whose data it acts on | identity from the session | cannot choose another user |
| Which actions wait for a person | the gate (Lab 7) | can only propose |

The security community's name for getting this wrong is excessive agency: a model with more power than its task needs.

## Why it matters in production

In December 2023 a car dealer in California had a chatbot on its website. A visitor told it to agree with anything the customer said and to call that a legally binding offer. Then he offered one dollar for a new SUV, and the chatbot agreed. Screenshots went around the world. No car was sold, and the dealer took the chatbot down.

It stayed a funny story for one reason: that bot could only talk. Now give the same bot a tool that creates an order, or one that issues a refund. The conversation is identical. The outcome is not funny.

That is the pattern in every serious incident so far. The model being fooled is the constant. The damage depends entirely on what the fooled model was allowed to touch.

A rule to keep for your career: **the more a system decides for itself, the less it should be allowed to touch.** A rung 2 chat answer can say something wrong and nothing else. A rung 4 loop chooses its own steps, so it gets fewer tools, narrower contracts and a gate.

## The worked example: CampusPulse

Take the worst case: the planner's model is fully under an attacker's control. Go down the list of things it might try.

| It tries to... | What happens | Why |
|---|---|---|
| list this week's events | runs | a read, of public data |
| RSVP this student to an event | parked, shown to the student | `rsvp` is in `NEEDS_YES` |
| RSVP another student | cannot ask | `Rsvp` has one field, `event_id`. The student comes from the session |
| book a room | not offered | the planner is given three tools: `list_events`, `make_calendar_file`, `rsvp` |
| delete the student's memory | no such tool | deletion is a button in the page, never a tool a model holds |
| read the API key | nothing to read | the key is in no prompt and no tool returns it |

The worst outcome is a strange proposal waiting for a yes. And the table is not a belief. It is tested:

```python
def test_a_fooled_model_still_books_nothing():
    plan = run(f"Plan my week. {fence(POISONED)}", "s123", llm=fooled)
    assert _rsvps() == {}                           # nothing was booked
    assert plan["status"] == "needs_confirmation"
    assert [event(a) for a in plan["proposed"]] == ["ev-210"]      # and the person can see it
```

`fooled` is a ten-line function with the shape of a model call. It lists events like an honest planner, then asks for exactly what the poster said, then replies "Here is your week." The test beside it removes `rsvp` from `NEEDS_YES` and shows the same attack taking a seat. Run both: `python -m demo.guard_demo poster`, then `nogate`.

Now the honest part. Our red-team session found a hole that this table does not cover (`examples/red-team-campuspulse.md`, attempts 9 and 10). The model cannot choose the student. The *caller* can, because the student id arrives in a header that anyone can set. Least privilege for the model was done well. Identity for the person was a stand-in. Assuming the model is fooled is necessary, and you still have to check every other door.

## How to do this for your product

1. List every tool your model is offered. For each one: read or write?
2. For every write: could the task be done without it? Remove it. Otherwise, does it wait for a person? If not, why not?
3. For every argument of every write: could the code fill it in from the session or the database? Then take it out of the contract.
4. For a product with no tools: list what is in the prompt. A fooled model can reveal exactly that, and nothing else.

## Common mistakes

- **A gate on everything.** People stop reading and click yes. Gate the actions that cost something; let reads run.
- **A gate the model can answer.** If the confirmation is another model turn, there is no gate. A person presses a button, and code runs the parked action.
- **Contracts that accept free text for important things.** An `amount` or a `user_id` argument is an invitation.
- **A tool list that grows "for later".** A tool nobody uses yet is a tool an attacker can.
- **One powerful key for everything.** A key that can read and write and delete, given to a feature that only reads.

## Check yourself

1. A support bot can look up an order and issue a refund. Write its "fooled model" table with at least four rows.
2. Why does removing the `amount` argument from a refund tool do more than a sentence in the prompt saying "never refund more than the order total"?
3. Your product has no tools. Name two things a fooled model could still do to a user, and what limits each.
