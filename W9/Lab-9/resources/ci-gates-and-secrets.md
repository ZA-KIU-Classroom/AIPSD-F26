# The gate: CI, exit codes and secrets

*Optional reading for Lab 9, Step 3. About 7 minutes.*

## The idea in plain language

A check becomes a gate when a failure stops something. Three small pieces make that happen:

1. Your runner ends with an **exit code**: 0 when the pass rate is at or above the threshold, 1 when it is below.
2. Your **CI workflow** runs the runner on every pull request. A step that exits with 1 fails the job.
3. Your **branch rule** on `main` (from Lab 2) requires that job to pass before a merge.

After that, nobody has to remember to run anything, and nobody has to argue that a change made things worse. The button is unavailable.

## Why it matters in production

A golden set that someone runs by hand before a release works for about three weeks. Then there is a deadline, the run is skipped once, nothing bad happens, and it is skipped again. The value of a gate is that it cannot be skipped quietly: to merge past it, someone has to change the workflow or the branch rule in a pull request that everyone can see.

Secrets are the other half. A live golden run needs an API key in CI. Keys pasted into workflow files or committed in `.env` files are found by automated scanners within minutes of a push to a public repository, and security firms that monitor GitHub report millions of leaked credentials every year. A leaked key on a course budget is an inconvenience. On a company card it is an incident.

## The worked example: CampusPulse

**The exit code**, the last line of `evals/run_golden.py`:

```python
sys.exit(0 if report["pass_rate"] >= report["threshold"] else 1)
```

**The workflow step**, added to the end of `.github/workflows/ci.yml` (`templates/ci-golden-step.yml`):

```yaml
      - name: golden set gate
        run: python -m evals.run_golden
        env:
          OPENROUTER_API_KEY: ${{ secrets.OPENROUTER_API_KEY }}
```

The key is not in the file. `secrets.OPENROUTER_API_KEY` is read from the repository's secret store, set once under Settings · Secrets and variables · Actions. GitHub masks it in logs.

**The proof**, offline, in the reference:

```
python -m demo.gate_demo ok       # 9/10 · exit code 0 · the merge button is green
python -m demo.gate_demo short    # 2/10 · exit code 1 · MERGE BLOCKED
```

`short` simulates a teammate adding "Answer in one short sentence only." The answers lose their source numbers, the Week 4 pipeline refuses to show uncited answers, and eight of ten items fail with the same reason.

**Two speeds.** Keep `pytest` (offline, seconds, free) on every push. The golden run is live and takes about a minute; it belongs on pull requests. When your team is comfortable, narrow it further so it only runs when prompts or pipeline code change:

```yaml
on:
  pull_request:
    paths: ["src/**", "evals/**", "prompts/**"]
```

**When the red run stays green.** In the lab you break your own prompt to prove the gate. If the run stays green, the gate is working and your set is not: none of your ten questions depends on the line you changed. Write the question that would have caught it. That is the most useful thing that can happen to you in this lab.

## Common mistakes and how to spot them

| Mistake | How you spot it |
|---|---|
| The key in the workflow file or in a committed `.env` | Search your repo and its history for `sk-`. Revoke anything you find; deleting the line is not enough |
| The step runs but the job is not required | A red run with a green merge button. Check the branch rule names this job |
| The runner prints a pass rate and always exits 0 | Run it locally on a broken prompt, then `echo $?` |
| The gate runs on pushes to `main` only | It reports the damage after the merge. Trigger on `pull_request` |
| A flaky item makes the team re-run until green | The same item fails one run in three. Fix or replace the item; never get used to re-running |
| Secrets unavailable to the run | The log shows a missing key. Secrets are not passed to pull requests from forks; work on branches of the team repo |

## Check yourself

1. Your red run is red, but the merge button is still green. Which of the three pieces is missing?
2. A teammate proposes `continue-on-error: true` on the golden step "so CI is not blocked by the model being down". What do you lose, and what would you do about a judge outage instead?
3. Where does your key live on your laptop, in CI, and in production? Name the three places and who can read each.
