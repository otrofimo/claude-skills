# Four Bounds

When an agent can't do a task, there are four possible reasons, and each has a different fix. This
skill makes the agent find out which one applies before it changes a model, a prompt or a budget.

|                | Agent | Environment |
|----------------|-------|-------------|
| **Capability** | Intelligence-bound: can it reason through the task? | Context-bound: does it have the right information? |
| **Capacity**   | Efficiency-bound: can we afford one successful run? | Throughput-bound: can we finish every job on time? |

## Usage

```
/four-bounds the migration agent keeps producing schemas that fail review
/four-bounds should we move the triage bot to a bigger model?
```

The agent takes one failing case, runs up to four tests in order (hand it the missing context;
remove the budget limits; measure cost per success; find where jobs wait), and reports one bound
with the evidence, what was ruled out, one fix, and the bound it expects to hit next.

It also applies the procedure to itself: after two failed attempts at the same step it stops and
works out whether it is guessing (context), stuck (intelligence), slow (efficiency) or waiting
(throughput) before trying a third time.

## Source

Based on swyx, "The Case for AI Systems Engineering" (Latent Space, December 2026). The other two
skills from the same essay: [constraint-loop](../constraint-loop/), [leverage-points](../leverage-points/).

MIT licensed.
