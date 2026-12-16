# Choosing a second path

*Optional reading for Lab 11, Step 2. About 8 minutes.*

## The idea in plain language

A second path is a second answer to "who does this job?". It costs one line in `PATHS`, sometimes a second line in `PROVIDERS`, and sometimes a key. What it buys depends on how different it is from the first: a second model behind the same gateway protects you from a bad model; a second supplier protects you from a bad evening at your supplier; an open model on a laptop protects you from having no network at all.

Pick the one your Demo Day is most likely to need. You can add the others later in minutes.

## The three options

| | Another model | Another supplier | An open model |
|---|---|---|---|
| What you add | one line in `PATHS` | a line in `PROVIDERS`, a line in `PATHS`, a key | Ollama, one line in `PATHS` |
| Needs a key | no, the one you have | yes, a new one | no |
| Protects you from | one model being slow, worse or retired | your gateway or supplier being down | no network, no budget |
| Does not protect you from | the gateway being down | your own bugs | a slow laptop |
| Time today | 2 minutes | 10 minutes | 15 minutes, most of it the download |

## Option 1 · Another model, same gateway

```python
PATHS = {
    "cheap":    ("openrouter", "google/gemini-3.8-flash"),
    "flagship": ("openrouter", "anthropic/claude-sonnet-5.5"),     # new: one line
    ...
}
```

Add its price to `PRICES` in the same commit. Then `CAMPUSPULSE_PATH=flagship` and one real question.

Quickest, and it answers a real question: does your prompt work on a different model? Prompts tuned on one model often lean on its habits. Your golden set will tell you in Step 3.

## Option 2 · Another supplier

The Week 11 lecture used Google's own endpoint, which speaks the same chat format as the gateway:

```python
PROVIDERS = {
    "openrouter": ("https://openrouter.ai/api/v1", "OPENROUTER_API_KEY"),
    "google": ("https://generativelanguage.googleapis.com/v1beta/openai/", "GEMINI_API_KEY"),
}
PATHS = {
    "direct": ("google", "gemini-3.8-flash"),        # the maker's own name for it: no "google/" prefix
    ...
}
```

Three things to do, in this order:

1. **Get the key** from the supplier's console. Put it in `.env` as `GEMINI_API_KEY=...`. Never in a file you commit.
2. **Add the name to `.env.example`** (copy `templates/env.example`), so a teammate and CI know it exists. If your Lab 10 guard checks secrets at startup, add the name to `REQUIRED_SECRETS` only if the product cannot start without it. A fallback key usually is optional.
3. **For CI**, add it as a repository secret (Settings · Secrets and variables · Actions) only if your CI runs that path live. The seam test and your offline tests do not need it.

Notice the model name changed shape: the gateway says `google/gemini-3.8-flash`, the maker says `gemini-3.8-flash`. That is why the name lives in the table and nowhere else, and why the template's seam test looks for both shapes. Read `compatible-is-not-identical.md` before you rely on this path for tools or JSON replies.

## Option 3 · An open model on your laptop

Ollama runs open models locally and serves them in the same chat format, at `http://localhost:11434/v1/`. The starter's `"laptop"` supplier and `"open"` path already point there.

1. Install Ollama from its official site, and start it (on most systems it starts itself after install).
2. `ollama pull gpt-oss:20b`. The download is large: start it at the beginning of the step, not the end.
3. Check it answers outside your product first: `ollama run gpt-oss:20b "Say hello in five words."`
4. Then `CAMPUSPULSE_PATH=open` and one real question through your product.

You need about 16 GB of memory. On a smaller laptop the model loads slowly or not at all, and that is not your code. Use the hosted line instead, already in the starter: `"open-hosted": ("openrouter", "openai/gpt-oss-20b")`. Same open model, rented through your gateway, at a fraction of a cent per thousand questions. It gives you the honest answer to "does our product work on an open model?" without the hardware, but not plan C, because it needs the network.

On a laptop there is no bill, but there is a cost: the first question after loading is slow, and every answer takes longer than on a hosted model. The median wait in Step 3 shows how much.

## Which one for Demo Day?

The Week 12 lecture named four plans. Your second path decides which of them you can actually use.

| Demo Day plan | Needs |
|---|---|
| A · live, on the default path | your first path |
| B · live, on another path | any second path, set with one variable |
| C · live, with the network gone | the open model on a laptop, or answers you cached and say you cached |
| D · the video | a real run, recorded |

If you can add only one path today, pick the one that gives you plan B. If one teammate has the laptop for it, add the open model too, and you have plan C for free.

## Done when

`CAMPUSPULSE_PATH=<your new path>` answers one real question, and the last line of `logs/usage.jsonl` names that path. If the answer is worse, write that down: it is a result for Step 3, not a bug to fix today.
