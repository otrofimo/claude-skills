# Leverage Points

Donella Meadows ranked twelve places to intervene in a system by how much effect a change there
has. Prompt wording, reasoning effort and model choice sit at the bottom. This skill places each
proposed change on that ladder, translated for agent systems, and looks for a higher-level change
that addresses the same complaint.

## Usage

```
/leverage-points we've rewritten the system prompt five times and the agent still skips tests
/leverage-points what should the support agent be able to see about its own results?
```

The agent lists the candidate changes, gives each a level, then asks five questions in order: what
information was missing at the moment of decision, what check would have caught the error, how long
the feedback takes, which rule produced the behaviour, and whether the goal is the right one.

It also runs the **hallway meter** check: for each decision the agent makes, is the signal showing
the consequence visible to the agent when it decides? Each gap is a cheap, high-return change.
Self-modifying setups are proposed only with a check, a change record and human approval of goals
and permissions.

## Source

Based on swyx, "The Case for AI Systems Engineering" (Latent Space, December 2026). The other two
skills from the same essay: [four-bounds](../four-bounds/), [constraint-loop](../constraint-loop/).

MIT licensed.
