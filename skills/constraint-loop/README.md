# Constraint Loop

Agents make producing work nearly free, so the limit on delivery moves to whatever comes after:
review, merge, deploy, a decision. This skill runs Goldratt's five focusing steps on a workflow that
has agents in it.

## Usage

```
/constraint-loop we run 12 coding agents and PRs take longer to merge than before
/constraint-loop design the pipeline for the nightly dependency-update agents
```

| Step | What the agent does |
|------|---------------------|
| 0. Draw the flow | Every stage with arrival rate, completion rate, WIP and wait, from records |
| 1. Identify | The stage with work piled in front of it; physical limit or policy? |
| 2. Exploit | Stop sending it work it will reject; shape work so it handles it fast |
| 3. Subordinate | WIP limit, release work only as the constraint finishes it |
| 4. Elevate or dissolve | Question, delete, simplify, speed up, automate, in that order |
| 5. Repeat | Remeasure, and retire the rules made for the old constraint |

It will not recommend more agents until the WIP limit is set, and it reports one constraint, not a
list.

## Source

Based on swyx, "The Case for AI Systems Engineering" (Latent Space, December 2026). The other two
skills from the same essay: [four-bounds](../four-bounds/), [leverage-points](../leverage-points/).

MIT licensed.
