# Lab 11 · Homework

No weekly homework. Two things before Lab 12, because Demo Day is close, and the quiz after that.

```text
Before Lab 12
1. Watch-check 10 on the Week 12 lecture, "One System": three questions on the incident, the gate, and plan B on Demo Day
2. Close one "not yet" row in your pattern map, or write in the README why it stays open
3. Bring your pitch's first sentence: one person, one bad moment, no product name

Quiz: the combined quiz on Weeks 8 to 12 comes between Week 12 and Week 13. Date and points on Teams.
```

---

## 1 · Watch-check 10

Three questions on the Week 12 lecture, "One System". Two minutes, auto-graded, link on Teams. The best 8 of 10 watch-checks count. The three questions follow the lecture's chapters: the Thursday incident (read the trace: what fired, what fell back, what nothing caught), the gate that blocked the "faster" prompt, and plan B on Demo Day.

## 2 · Close one "not yet" row

Your pattern map from the studio has eleven rows. Count your "not yet" rows. That count is your list for the next two weeks, and the reviewer reads the map in the Repository Review.

Pick one row and do one of two things:

- **Close it.** The file exists, and the right-hand column names something a reader can check: a test, a log line, a link to a run. A pattern without a check is a claim.
- **Say why it stays open.** One sentence in the README under the map. "Tool Contract stays open: our product answers questions and takes no actions, so it has no tools" is an honest row. A blank row is not.

Which row first? The one a judge is most likely to ask about. For most teams that is row 1, Context as Budget: a cost line for every request is also what makes your table in `docs/paths.md` believable.

## 3 · Your pitch's first sentence

One person, one bad moment, no product name. From the Week 12 lecture: *"Last month a friend missed the robotics talk. It was on three posters and one club chat, and none of them said room 304."*

Write yours in your journal. Read it aloud. Would a stranger want the second sentence? If your first sentence names a feature, a technology or a market, write it again.

## Bring to Lab 12

Lab 12 is a rehearsal, with the table you built today.

| Bring | What it is |
|---|---|
| **Your plan B** | the path you switch to if the supplier is slow. After today it is one setting: `CAMPUSPULSE_PATH=backup`, or your own variable's name |
| **Your first sentence** | homework item 3 |
| **Your three names** | who talks, who drives the demo, and who switches the path. Never the same person for talking and driving |

## The quiz

The combined quiz covers Weeks 8 to 12: the fallback chain, the golden set gate, least-privilege deployment, the portable core, and the Week 12 lecture. It comes between Week 12 and Week 13. The date, the points and the rules will be on Teams.

## Before you leave the lab, check

- [ ] `lab11-portable` is on `main`, and `git tag --list` shows it on your machine after `git pull --tags`
- [ ] `docs/paths.md` has today's date, and it is the live run, not an offline one. An offline table says so in its last line
- [ ] No key in any file you committed today. `git log -p -S "sk-" | head` prints nothing
- [ ] The README says which of the five checkpoint checks are still open, if any
