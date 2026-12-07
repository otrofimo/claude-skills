# Four Bounds

When an agent can't do a task there are four possible reasons, and each calls for a different fix.
This skill gives the agent the distinction and the question that separates each pair. It does not
prescribe a procedure.

|                | Agent | Environment |
|----------------|-------|-------------|
| **Capability** | Intelligence: can it reason through the task? | Context: does it have the right information? |
| **Capacity**   | Efficiency: can we afford one successful run? | Throughput: can we finish every job on time? |

## Usage

```
/four-bounds the migration agent keeps producing schemas that fail review
/four-bounds should we move the triage bot to a bigger model?
```

The agent also uses it on itself when it has failed at the same step twice.

## Source

Based on swyx, "The Case for AI Systems Engineering" (Latent Space, December 2026). Related
skills: [constraint-loop](../constraint-loop/), [leverage-points](../leverage-points/), [chief-of-staff](../chief-of-staff/).

MIT licensed.
