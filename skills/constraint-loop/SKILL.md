---
name: constraint-loop
license: MIT
metadata:
  version: "0.1.0"
description: Applies Goldratt's Theory of Constraints (identify, exploit, subordinate, elevate, repeat) to a workflow that includes AI agents, with Little's Law, Kingman's formula and a delete-before-optimize ladder. Use when agents produce more than the rest of the system can absorb (pull requests piling up in review, a merge queue, prototypes nobody evaluates), when adding agents did not make delivery faster, when someone asks where the bottleneck is or how many agents to run, or when designing a multi-stage agent pipeline.
---

# Constraint Loop

From swyx, "The Case for AI Systems Engineering" (Latent Space, Dec 2026), which applies Eliyahu
Goldratt's *The Goal* to AI engineering. A system delivers at the rate of its slowest stage. Making
any other stage faster adds inventory and adds no output. Agents make one stage (producing work)
almost free, so the constraint is nearly always somewhere else, and usually it is a rule that
people made and can change.

## 0. Draw the flow with numbers

List the stages a unit of work passes through from request to value delivered, including the human
ones: specify, implement, test, review, merge, deploy, confirm. For each stage, measure:

| Stage | Arrives per day | Finished per day | Waiting now (WIP) | Median wait | Who or what does it |
|-------|-----------------|------------------|-------------------|-------------|---------------------|

Take the numbers from records, not from memory: commit and PR timestamps, CI durations, queue
depth, ticket state changes. If a stage has no record, say so. A stage nobody measures is a
suspect.

## 1. Identify

The constraint is the stage with work piling up in front of it and idle stages after it. It is not
the stage that feels slow or the one people complain about.

Then classify it:

- **Physical**: a real limit, such as GPU count, a rate limit, test runtime, hours in a reviewer's day.
- **Policy**: a rule, such as "two approvals on every change", "deploys on Thursday", "the agent may
  not run the integration tests", a handoff between teams, a batch size.

Most constraints are policy. Write down who set the rule and what it was protecting. You need that
for step 4.

## 2. Exploit

Get everything out of the constraint as it is, before spending anything.

- Nothing reaches the constraint that would be rejected there. Move checks in front of it: tests
  green, lint clean, an agent review done, evidence attached.
- The constraint never waits for input and never does work another stage could do.
- Each unit is shaped so the constraint handles it fast: small changes, one concern each, with a
  description of what to look at.

If the constraint is human review, this step is where most of the gain is.

## 3. Subordinate

Everything else runs at the constraint's pace. This is the step people skip, because it means
letting cheap agents sit idle.

- **Cap work in progress.** Little's Law: `cycle time = WIP / throughput`. Throughput is fixed at
  the constraint, so every extra item an agent starts makes every item take longer. Set a WIP
  limit and write the number down.
- **Release work on a rope.** Start a new item only when the constraint finishes one. Keep a small
  buffer in front of the constraint so it never starves, and nothing more.
- **Use the freed capacity on the constraint's behalf**: pre-review, reproduction of bugs, test
  writing, splitting large changes. Not on starting more.

## 4. Elevate, or dissolve

Only now add capacity or change the design. Go down this ladder in order and stop at the first
rung that works (it is Musk's five-step algorithm, and the order is the point):

1. **Question the requirement.** Who asked for this stage, and is the reason still true?
2. **Delete the stage.** Ackoff's distinction: you can solve a problem inside the system, or
   dissolve it by redesigning the system so it does not arise. Review of every change might become
   review of the spec plus property tests on the result.
3. **Simplify** what remains.
4. **Speed it up**: more reviewers, more runners, a higher quota.
5. **Automate it.** Last, because automating a stage that should have been deleted makes it
   permanent.

For a policy constraint, rungs 1 and 2 are the fix and rungs 4 and 5 are waste. Go back to what the
rule was protecting and propose another way to protect it.

## 5. Repeat, and check for inertia

The constraint is now somewhere else. Remeasure from step 0. Then list every limit, buffer and rule
you added in steps 2 and 3 and remove the ones that served the old constraint. Left in place, they
become the next policy constraint.

## Two more checks

**Utilization and variance (Kingman).** Waiting time at a stage is roughly

```
wait ≈ (ρ / (1 − ρ)) × ((Ca² + Cs²) / 2) × mean service time
```

where `ρ` is utilization and `Ca`, `Cs` are the variability of arrivals and of service times. Wait
grows without limit as `ρ` nears 1, and variance multiplies it. Agent output is high-variance,
more so on long tasks. So: plan the constraint for about 80% load, not 100%, and treat cutting
variance (smaller tasks, shorter horizons, a standard shape for every unit) as equal to adding
capacity.

**Over-production.** If measured delivery got slower after adding agents, suspect WIP before
anything else. Count the open items per stage and compare with the count before.

## Report

```
Flow:        <stages, each with rate in, rate out, WIP>
Constraint:  <stage>   Type: <physical | policy>   Evidence: <the numbers>
Exploit:     <changes that cost nothing>
Subordinate: <WIP limit, release rule, what idle agents do instead>
Elevate:     <the rung of the ladder chosen, and why the rungs above it did not apply>
Expect:      <cycle time now → predicted, and where the constraint moves next>
Retire:      <rules from an earlier round that no longer serve>
```

## Rules

- One constraint at a time. A list of five bottlenecks means the measurement is not finished.
- Do not optimize a non-constraint stage, even when the improvement is free and obvious. Note it
  and move on.
- Do not recommend more agents until step 3 is done.
- When the constraint is a person, the output is a proposal for that person. Do not route around
  them.
