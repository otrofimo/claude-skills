# Chief of Staff

An agent that works for one person: it takes in requests, delegates them to other agents, keeps
them moving, and brings its principal only what needs them. The principal's attention is treated as
the constraint of the whole system, in the Theory of Constraints sense.

The skill is short on purpose. It gives the agent what it cannot work out for itself (where the
state is, what it may decide, which limits are enforced) and a description of good outcomes. It
does not script a procedure.

## Usage

```
/chief-of-staff set up here; I'll forward you requests through the day
/chief-of-staff brief me
/chief-of-staff what is waiting on me and what is stuck?
```

## What is enforced and what is judgment

| Mechanism (the script and hook do it) | Judgment (the agent does it) |
|---------------------------------------|------------------------------|
| Timestamps, counts, age and cycle time per stage | What to delegate, to whom, with what context |
| WIP limits: a move into a full stage is refused | What is ready for the principal and how to present it |
| Run ledger: attempts, tokens, time, outcome per item | Why an item is stuck and what to change |
| Flow shown at session start when `.cos/` exists | When to propose a new standing authority |

## State

`scripts/cos.py` keeps everything in `.cos/` (override with `COS_DIR`):

| File | Holds | Who writes it |
|------|-------|---------------|
| `queue.jsonl` | Every stage change of every item | `cos.py add`, `cos.py move` |
| `runs.jsonl` | Every delegated attempt | `cos.py run` |
| `decisions.md` | What the principal decided and why | `cos.py decide` |
| `authority.md` | What the agent may decide without asking | The principal |
| `config.json` | Stages and WIP limits (default: 3 active, 5 waiting on the principal) | The principal |

Python 3 standard library only.

## Works with

[four-bounds](../four-bounds/) for diagnosing a stalled delegation,
[constraint-loop](../constraint-loop/) and [leverage-points](../leverage-points/) for reviewing
the system. Each is optional.

MIT licensed.
