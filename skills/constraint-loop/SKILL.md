---
name: constraint-loop
license: MIT
metadata:
  version: "0.2.0"
description: Theory of Constraints for workflows that include AI agents. Use when agents produce more than the rest of the system can absorb (pull requests piling up in review, a merge queue, prototypes nobody evaluates), when adding agents did not make delivery faster, when someone asks where the bottleneck is or how many agents to run, or when designing a multi-stage agent pipeline.
---

# Constraint Loop

From swyx, "The Case for AI Systems Engineering" (Latent Space, Dec 2026), applying Goldratt's
*The Goal*. A system delivers at the rate of its slowest stage. Agents make producing work nearly
free, so the constraint is almost always somewhere after them.

What to know:

- **The constraint is where work piles up**, with idle stages after it. Find it from records
  (timestamps, queue depth, wait per stage), not from which stage feels slow. There is one at a
  time.
- **Most constraints are policies**, not physical limits: an approval rule, a batch size, a
  handoff, a permission the agent lacks. Someone set the rule to protect something. Find out what,
  and whether there is another way to protect it.
- **Goldratt's order**: identify the constraint; exploit it (get the most from it as it is, for
  instance by never sending it work it will reject); subordinate everything else to its pace;
  only then elevate it (add capacity); repeat, because it has moved.
- **More work in progress makes everything slower.** Little's Law: cycle time = WIP ÷ throughput.
  With throughput fixed at the constraint, each extra item an agent starts lengthens every item.
  Idle agents are cheaper than a longer queue.
- **Queues explode near full load, multiplied by variance** (Kingman). Agent output is
  high-variance, more so on long tasks. Leave slack at the constraint, and treat smaller, more
  uniform units of work as equal to added capacity.
- **Dissolve before you solve** (Ackoff; also Musk's order: question the requirement, delete the
  step, simplify, speed up, automate last). Optimizing or automating a stage that should not exist
  makes it permanent.
- **Yesterday's fix is tomorrow's constraint.** Limits and buffers added for the old constraint
  need retiring once it moves.

When the constraint is a person, the output is a proposal to that person, not a way around them.
