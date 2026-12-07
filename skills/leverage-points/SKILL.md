---
name: leverage-points
license: MIT
metadata:
  version: "0.2.0"
description: Donella Meadows' twelve leverage points, translated for AI agent systems. Use when someone is tuning prompts, reasoning effort, skills or harness settings and results have stopped improving; when choosing which of several improvements to make; when asked how to make an agent improve itself or what feedback to give it; or when designing an agent's harness, memory, evals or goals.
---

# Leverage Points

From swyx, "The Case for AI Systems Engineering" (Latent Space, Dec 2026), applying Meadows'
"Places to Intervene in a System". The same effort returns very different amounts depending on
where it lands. Most agent tuning happens at the low end.

Lowest leverage first:

| # | Meadows | In an agent system |
|---|---------|--------------------|
| 12 | Parameters | Temperature, reasoning effort, token limits, retry counts, prompt wording, model choice |
| 11 | Buffers | Context budget, queue depth, rate-limit headroom, cache |
| 10 | Stock and flow structure | Pipeline shape: who hands what to whom, what state persists where |
| 9 | Delays | Time from an action to learning its result: CI, review latency, eval turnaround |
| 8 | Balancing loops | What corrects error: tests, type checks, evals, verifiers, review, budget caps |
| 7 | Reinforcing loops | What compounds: memory, skills learned from past work; also error cascades and context bloat |
| 6 | Information flows | Who sees what: does the agent see its own test output, logs, cost, production errors, user reactions? |
| 5 | Rules | Permissions, instruction files, the definition of done, merge policy |
| 4 | Self-organization | Can the system change itself: write tools and skills, edit its harness? |
| 3 | Goals | What is in fact being optimized: the metric, the eval, the stated objective |
| 2 | Paradigm | The assumption under the design: "a human reads every diff", "the agent is autocomplete" |
| 1 | Transcending paradigms | Holding any paradigm loosely enough to swap it |

How to use it:

- **Look up the ladder before turning a knob.** For a change at 9–12, ask whether a missing
  signal, a missing check, a rule or the goal is producing the behaviour.
- **The hallway meter.** Identical Dutch houses used 30% less electricity when the meter was in
  the front hall instead of the basement. For each decision an agent makes, ask whether the signal
  showing its consequence is visible to the agent when it decides. Each gap is usually a cheap,
  high-return fix: a command it may run, a log it can read, a line in a tool result.
- **The ranking is expected return, not a prohibition.** A parameter change that fixes a measured
  problem is worth making.
- **Higher points are easier to push the wrong way.** A signal that can be gamed will be. A
  reinforcing loop needs a balancing loop beside it. Self-modification (4) needs a check against
  the goal, a record that allows undoing, and a person deciding changes to goals and permissions.
