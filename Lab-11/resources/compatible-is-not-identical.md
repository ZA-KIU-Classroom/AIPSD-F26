# Compatible is not identical

*Optional reading for Lab 11, Steps 2 and 3. About 6 minutes.*

## The idea in plain language

Every supplier in the starter table speaks the OpenAI-compatible chat format: the same address shape, the same request body, the same reply shape. That is why one adapter, `src/llm.py`, can talk to a gateway, to a model's maker and to Ollama on your laptop by changing only a URL, a key and a model name.

"Compatible" means the common parts work. It does not mean every part works the same way. The differences are small, they live at the edge, and the place to find them is your golden set, not Demo Day.

## Where suppliers differ

None of these is a rule about one supplier. Each is a question to check when you add a path.

| Part of the call | What can differ | How you notice |
|---|---|---|
| **The model's name** | a gateway writes `maker/model`, the maker writes `model`, a laptop writes `model:size` | a 404 or "model not found" on the first call |
| **Tools** | some models or servers support tool calls, some ignore the `tools` field, some return calls in a slightly different shape | the planner never calls a tool, or crashes reading `tool_calls` |
| **JSON replies** | a "reply in JSON" or schema option may be supported, ignored, or named differently | your parser fails on a reply that starts with a sentence |
| **Streaming** | whether token counts arrive at the end of a stream, and in which field | the usage line in your log shows zero tokens for streamed answers |
| **Usage and cost** | the reply may or may not include a cost field; token counts may be counted differently | your cost column disagrees with the supplier's own dashboard |
| **Errors** | which status code means "too many requests", and what a timeout looks like | the fallback does not fire, or fires on your own bug |
| **Limits** | the longest prompt a model accepts, the longest answer, how many requests a minute | long questions fail on one path and not the other |
| **Embeddings** | not every supplier offers the same embedding model, or any | retrieval fails on a path whose chat works |

## Why it matters, and why it is still fine

The point of Portable Core is not that every path behaves the same. It is that when one behaves differently, the difference is handled in one file, and the core never learns about it.

CampusPulse shows both halves. The adapter already smooths three differences: it builds a client per supplier, it passes `timeout` and turns the library's own retries off, and it keeps the supplier's retryable error classes in one tuple, `TEMPORARY`, so the fallback chain fires the same way whichever supplier answered. What it does not smooth is retrieval: the `open` path changes who answers the question, but the index was built with the embedding model behind the `embed` path, so retrieval still calls the gateway. The troubleshooting page says so. A team that needs fully offline answers would need an embedding model on the laptop as well, and a rebuilt index.

## How to check a new path in ten minutes

1. **One plain question.** `CAMPUSPULSE_PATH=<new> ` and the simplest question your product answers. If this fails, it is the name, the key or the address.
2. **One question that uses each feature.** A tool call if you have tools. A JSON reply if you parse one. A streamed answer if your chat streams. Each one is a different part of the table above.
3. **Read the usage line.** `tail -1 logs/usage.jsonl`. The path is right, the tokens are not zero, the cost is not zero (unless it is the laptop).
4. **Run the golden set on it.** `python -m evals.benchmark cheap <new>`. A drop here is the honest summary of everything above.

If step 2 fails, the fix goes in `src/llm.py`, never in the core. For example, if one path returns JSON wrapped in a sentence, the adapter can strip it before it parses, for every caller at once. Then add a test for it in the adapter's tests, with a fake reply in that shape.

## When to give up on a path

A path that needs special cases in the core is not portable, it is a second product. If you find yourself writing `if path == "open":` anywhere outside `src/llm.py`, stop. Either the difference belongs in the adapter, or that path should not do that job. It is fine for the `open` path to answer chat and not run the planner, if the table and the decision line say so. The seam test will not catch an `if` on a path name, so this one is on you and your reviewer.

## Check yourself

1. Your new path answers plain questions, but the week planner never proposes an event on it. Which row of the table do you check first?
2. Where does the fix for "this supplier calls the rate limit error something else" go, and why there?
3. Your teammate writes `if providers.DEFAULT == "open": k = 3` in `src/answer.py`. Does the seam test fail? Should it be there?
