---
name: leverage-points
license: MIT
metadata:
  version: "0.1.0"
description: Ranks proposed changes to an AI agent system on Donella Meadows' twelve leverage points and pushes toward the higher ones, above all missing information flows and feedback loops, so the agent can see the results of its own work. Use when someone is tuning prompts, reasoning effort, skills or harness settings and results have stopped improving; when choosing which of several improvements to make; when asked how to make an agent improve itself or what feedback to give it; or when designing an agent's harness, memory, evals or goals.
---

# Leverage Points

From swyx, "The Case for AI Systems Engineering" (Latent Space, Dec 2026), applying Donella
Meadows' "Places to Intervene in a System". The same effort gives very different returns depending
on where in the system it lands. Most agent tuning happens at the bottom of the ladder, where
returns are smallest.

## The ladder, translated

Least leverage at the top of the table, most at the bottom.

| # | Meadows | In an agent system | Group |
|---|---------|--------------------|-------|
| 12 | Constants, parameters | Temperature, reasoning effort, token limits, retry counts, prompt wording, which model | Parameters |
| 11 | Buffer sizes | Context budget, queue depth, rate-limit headroom, cache size | Parameters |
| 10 | Stock and flow structure | Pipeline shape: which agent hands what to which, what state persists where | Parameters |
| 9 | Delays | Time from an action to learning its result: CI duration, review latency, eval turnaround | Feedbacks |
| 8 | Balancing feedback loops | Whatever corrects error: tests, type checks, evals, verifier agents, review, budget caps | Feedbacks |
| 7 | Reinforcing feedback loops | Whatever compounds: memory, skills written from past successes; also error cascades and context bloat | Feedbacks |
| 6 | Information flows | Who can see what. Does the agent see its own test output, logs, cost, production errors, user reactions? | Design |
| 5 | Rules | Permissions, instruction files, the definition of done, merge policy, what gets rewarded | Design |
| 4 | Self-organization | Can the system change its own structure: write tools and skills, edit its harness, spawn helpers? | Design |
| 3 | Goals | What the system is in fact optimizing: the metric, the eval, the stated objective | Intent |
| 2 | Paradigm | The assumption the design rests on: "a human reads every diff", "the agent is autocomplete" | Intent |
| 1 | Transcending paradigms | Holding any one paradigm loosely enough to swap it | Intent |

## Procedure

### 1. List the candidates

Write down every change under consideration, including the one that was about to be made when this
skill was invoked. Add the complaint that motivated them, in observable terms.

### 2. Place each on the ladder

One number each. A change that seems to fit two levels is two changes; split it.

### 3. Climb

For every candidate at 9 or above (parameters and delays), ask in this order and stop at the first
question that produces a concrete change:

1. **Information (6):** What did the agent not know at the moment it made the bad decision? Where
   does that information exist, and can it be put in front of the agent at that moment?
2. **Balancing loop (8):** What would have caught this error automatically? Does that check exist,
   does it run, and does its result come back to the agent?
3. **Delay (9):** How long after the action does the agent learn the outcome? Can that be shorter
   than the next decision?
4. **Rule (5):** Which instruction, permission or definition of done produced this behaviour? Was
   the agent doing what it was told?
5. **Goal (3):** Is the agent optimizing what is wanted, or a proxy that has drifted from it
   (tests pass, the diff is small, the reply sounds confident)?

### 4. The hallway meter

Meadows' example: identical Dutch houses used 30% less electricity when the meter was in the front
hall instead of the basement. No rule or price changed. The feedback was put where the decision
was made.

Run this check on any agent system, whether or not something is wrong:

| A decision the agent makes | The signal that shows its consequence | Where the signal lives now | Can the agent see it when deciding? |
|----------------------------|----------------------------------------|----------------------------|-------------------------------------|

Usual rows: wrote code → test and build output; called tools → token and time spend per step;
finished a task → whether the person accepted, edited or reverted it; shipped → production errors
and usage; ran for a week → its own pass rate by task type.

Every "no" in the last column is a candidate change at level 6. These are usually cheap: a command
the agent is allowed to run, a log file it can read, one line added to the tool result.

### 5. Self-organization, with a brake

Level 4 is where an agent writes its own tools, skills and harness changes, and pursues a goal
across runs. It is high leverage in both directions. Propose it only together with:

- a balancing loop that checks each self-made change against the goal (an eval, a test, a review),
- a record of what was changed and why, so the change can be undone,
- a person approving changes to goals, permissions and anything that affects other people.

### 6. Recommend

```
Complaint:  <observable>
Candidates: <each with its level>
Climbed to: <the higher-level change found, and which question found it>
Meter gaps: <signals the agent cannot see at the point of decision>
Do first:   <one change>   Level: <n>   Cost: <effort>   Risk: <what happens if it is pushed the wrong way>
Keep:       <any low-level change still worth making, and why>
Check:      <the observation that will show whether it worked>
```

## Judgment

- The ladder ranks expected return. It does not forbid anything. A parameter change that fixes a
  measured problem in five minutes is worth making. Say its level and make it.
- Higher points are harder to move and easier to push the wrong way. A feedback signal that is
  noisy or gameable will be optimized against. State what the agent could do to satisfy the signal
  without satisfying the intent.
- A reinforcing loop needs a balancing loop beside it. Memory that only accumulates will
  accumulate mistakes.
- If the complaint is "the agent cannot do the task at all", run `four-bounds` first. If it is
  "the work is not getting through", run `constraint-loop`. This skill is for choosing among
  changes once the problem is located.
