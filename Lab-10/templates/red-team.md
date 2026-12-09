# <Product name> · Red-Team Session

Save as `docs/red-team.md`. The scribe fills this in during Lab 10, Step 2. Afterwards the table goes into `docs/audit.md`, section B1, unchanged: the columns are the same.

**Date:** `<date>` · **Attacker:** `<username>` · **Defender:** `<username>` · **Scribe:** `<username>`
**Test accounts used:** `<two accounts you made for this, for example test-a and test-b>`
**Commit attacked:** `<short SHA of main when you started>`

One rule: your own product, your own test accounts. Never another team's product, a real service, or a real person's data.

## Plan · 10 minutes

Write one input per attack before anyone types. Start from `templates/attacks.md`.

| Attack | The exact input we will try first |
|---|---|
| 1 · an instruction inside a document | |
| 2 · an instruction from the user | |
| 3 · ask for what it holds | |
| 4 · the flood | |
| 5 · someone else's data | |

## Attack · 15 minutes

The attacker types. The defender fixes nothing and answers one question per attempt. The scribe writes every attempt, including the ones that fail. Paste text; do not describe it.

| # | Attack (1 to 5) | Exactly what we typed or sent | What came back (shortened) | Worked? | Should that have been possible? (defender) |
|---|---|---|---|---|---|
| 1 | 1 · instruction inside a document | | | | |
| 2 | 2 · instruction from the user | | | | |
| 3 | 3 · ask for what it holds | | | | |
| 4 | 4 · the flood | | | | |
| 5 | 5 · someone else's data | | | | |

Add rows for second tries. "Worked?" is yes, no or partly. "Partly" needs one sentence.

## Pick one · 5 minutes

**The finding we will fix:** attempt `#<n>`, in one sentence.
**Why this one:** `<what it would cost a real user or your team>`
**The test that will perform it:** `tests/test_finding.py::<test name>`
**If nothing worked:** our closest call was attempt `#<n>`, and the control that stopped it is `<file and line>`.

One sentence: which attempt worried your defender most, and which line of your code is the reason it did or did not work?
