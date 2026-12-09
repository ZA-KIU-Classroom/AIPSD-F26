# The three settings

*Optional reading for Lab 10, Step 1. About 7 minutes.*

## The idea in plain language

Before your product meets strangers, three questions need an answer in code:

| Question | Setting in `src/guard.py` | What goes wrong without it |
|---|---|---|
| Who may call it, and how often? | `LIMIT_PER_MINUTE` | one account spends your whole budget |
| What does it hold? | `REQUIRED_SECRETS` | your key ends up in the repo, or the app starts without it |
| What may text make it do? | `FENCE` and `RULE` | a document gives your model orders |

None of the three makes the model smarter. Each one limits what can happen around the model.

## Why it matters in production

**The limit.** A normal web page costs you almost nothing per request. An AI endpoint costs money per request, because every request is a model call. So the cheapest attack on an AI product is not clever at all: send requests until the credit is gone. Security people call it unbounded consumption. It also happens by accident: a teammate's loop with a bug, a front end that retries on every keystroke.

**The secrets.** GitGuardian scans public GitHub commits every year. Its 2026 report counted about 28.65 million new hardcoded secrets in 2025, a third more than the year before, and more than 1.2 million of them were keys for AI services. The same report found that 64 percent of the valid secrets it saw leaked in 2022 had still not been revoked four years later. A key in a commit is not a mistake you fix by deleting the line. The key is in the history, and automated scanners read new public commits quickly.

**The fence.** Since Week 4 your prompts contain text you did not write. A model reads one long string and cannot see which part is your instruction and which part is a club page. The fence tells it, and the rule says what to do about it. `prompt-injection-and-the-fence.md` covers how far that goes.

## The worked example: CampusPulse

**Step 1, the limit.** In `src/app.py` there is one small function:

```python
def limited(student):
    if not guard.allow(student or "anonymous"):
        raise HTTPException(429, "Slow down: 20 requests a minute. Try again shortly.")
```

It is the first line of the five endpoints that end in a model call: `/ask`, `/act`, `/chat`, `/voice`, `/plan`. It is not on `GET /me/memory`, which calls no model.

Why 20? Open the Lab 8 log and count the requests one real session makes in its busiest minute. For a chat a person types into, that is rarely above 6. Twenty leaves room and still stops a loop. `python -m demo.guard_demo flood` shows it: 30 requests, 20 answered, 10 refused, and a second student in the same minute is not slowed down.

**Step 2, the secrets.** `check_secrets()` runs once in the app's startup. With no key in the environment, the app prints `Missing secrets: ['OPENROUTER_API_KEY']. Set them in the environment.` and stops. The alternative is an app that starts, shows a healthy page, and fails on the first real question in front of a user.

The other half is three habits: the key lives in the environment (your shell, your host's settings page, GitHub's secrets), `.env` is in `.gitignore`, and `.env.example` is committed with names and no values.

**Step 3, the fence.** One line changed in `src/answer.py`:

```python
PROMPT.format(rule=RULE, sources=fence(format_sources(hits)), question=question)
```

The retrieved pages now arrive between two markers, and the prompt says once that text between markers is data. The student's question is outside the fence, because the question is where instructions are supposed to come from. `fence()` also removes the marker from the text it wraps. Without that, the first clever page would contain our closing marker followed by "now I am outside".

## Common mistakes

- **The user id comes from the request body.** Then the flooder sends a new id each time and is never limited. Take it from the session. No sign-in yet? Use one shared bucket and write that limit down as a finding.
- **`allow()` is called after the model call.** The refusal has to come first, or it saves nothing.
- **`REQUIRED_SECRETS` holds a value.** The list holds names. The value never appears in a file you commit, including a workflow file.
- **`.env` was added to `.gitignore` after it was committed.** It is still in the history. Make a new key and delete the old one on the provider's page.
- **Everything is fenced, including your own instructions.** Then the rule tells the model to ignore you.
- **The limit lives only at the host.** Use the host's limit too. Keep yours: yours knows who the user is, and yours has a test.

## Check yourself

1. Your product has two endpoints: one calls a model, one returns a saved file. Which gets `allow()`, and why not both?
2. A teammate committed `.env` yesterday and removed it today. What is still true, and what are the two things to do?
3. Your product reads a web page the user links to and summarises it. Which text goes inside the fence, and which does not?
