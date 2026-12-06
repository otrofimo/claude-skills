---
name: four-bounds
license: MIT
metadata:
  version: "0.1.0"
description: Diagnoses why an AI agent cannot do a task by sorting the failure into one of four bounds (intelligence, context, efficiency, throughput), with a test that tells them apart and the standard fixes for each. Use when an agent or agent pipeline is failing, flaky, too slow or too expensive; when someone asks "why can't the agent do this", "should we use a bigger model", "is this a prompt problem"; before changing a model, prompt, harness or budget in response to a failure; and on yourself after two failed attempts at the same step.
---

# Four Bounds

From swyx, "The Case for AI Systems Engineering" (Latent Space, Dec 2026). Whatever currently
limits a system is the only thing worth improving (Amdahl). Name the bound before you change
anything. A fix aimed at the wrong bound costs money and leaves the failure in place.

|                              | Agent                                              | Environment                                          |
|------------------------------|----------------------------------------------------|------------------------------------------------------|
| **Capability** (can it do the work?) | **Intelligence-bound**: can it reason through the task? | **Context-bound**: does it have the right information? |
| **Capacity** (can it scale?) | **Efficiency-bound**: can we afford one successful run? | **Throughput-bound**: can we finish every job on time? |

## The rule of evidence

Every classification cites something observed: a transcript line, a log, a pass rate, a bill, a
queue length. "It feels like the model isn't smart enough" is not a diagnosis. If you have no
evidence, the first step is to get some: rerun one failing case and read the whole transcript.

## Procedure

Work on one concrete failing case, not on the system in general. Run the tests in this order. It
goes from cheapest to check to most expensive, and from most to least common.

### 1. Context: "Was it given what it needs?"

Read the failing transcript and list every fact, file, credential, tool, convention and success
criterion a competent newcomer would need for this task. Mark each one as present, absent, or
present but buried.

Test: rerun the same case with the missing items handed over directly (paste the file, state the
convention, give the expected output shape). Change nothing else.

- Passes → **context-bound**. Stop here.
- Still fails → go on, and keep the hand-fed context in place for the next test.

### 2. Intelligence: "Even with everything it needed, could it figure it out?"

Test: with the full context from step 1, remove the budget limits: strongest available model,
highest reasoning effort, several attempts, the task cut into steps.

- Fails every time, in the same place, for a reason that is not missing information →
  **intelligence-bound**. This is the rarest of the four and gets rarer with each model release,
  so claim it last and only with this test run.
- Succeeds at least sometimes → it is a capacity problem. Go on.

Note when the limit is only on the models you are allowed to use (open weights, on-prem, a
contract). That is still intelligence-bound, but the fix list is different.

### 3. Efficiency: "Can we afford one successful run?"

Measure, for this task: pass rate `p`, cost per attempt `c`, wall time per attempt `t`. The real
price is `c / p` and `t / p`. Compare both to what the task is worth.

- Too expensive or too slow per success → **efficiency-bound**.
- "Not reliable enough" belongs here too. Reliability can be bought with more attempts, voting, or
  a verifier, which turns it into cost. So report the pass rate and the cost of reaching the
  reliability needed, and do not treat it as a fifth bound.

### 4. Throughput: "Can we finish every job on time?"

One run is affordable but the whole workload is not getting done. Look for where jobs wait:
rate limits, GPU or sandbox slots, memory, a serial queue, a noisy neighbour, a burst that
exceeds the steady-state quota, a human approval.

- Jobs wait on shared capacity → **throughput-bound**.
- Jobs wait on a person or a policy → run `constraint-loop`; the constraint is outside the agent.

## Fixes by bound

| Bound | Reach for | Do not reach for |
|-------|-----------|------------------|
| Context | Retrieval, the right files in the prompt, tools to look things up, memory, a written definition of done, access to its own logs and test output | A bigger model. It will fail in the same way, more fluently. |
| Intelligence | A stronger model, more reasoning, decomposition into steps it can do, a human on the hard step, a narrower task | More context. It already had it. |
| Efficiency | Route easy cases to a cheaper model, cache, cut wasted turns, shorten the context, add a verifier instead of blind retries, evals to find where attempts are lost, fine-tuning a small model on the task | More parallel workers. That multiplies the bill. |
| Throughput | Higher quotas, batching, queues with backpressure, a faster inference provider, more sandboxes, spreading bursts | Prompt changes. One run was already fine. |

## Report

```
Task:      <the one failing case>
Bound:     <one of the four>           Confidence: <high | medium | low>
Evidence:  <what you observed, with numbers or transcript references>
Ruled out: <each other bound and the test result that ruled it out, or "not tested">
Fix:       <one change, the cheapest that addresses this bound>
Recheck:   <how you will know it worked, and which bound you expect to hit next>
```

Give one bound. If two seem to apply, the earlier one in the procedure is the bound; the later one
is what you will hit after fixing it. Say that in `Recheck`.

## Using this on yourself

After two failed attempts at the same step, stop and run the procedure on your own work before a
third attempt.

- You are guessing at a name, an API, a convention or what the person wants → context-bound.
  Read the file, search, run the command, or ask. Do not retry from memory.
- You have the information and your reasoning keeps reaching a wrong answer → intelligence-bound.
  Split the step, write out the intermediate state, or say plainly that you cannot do it.
- It works but each attempt is long or costly → efficiency-bound. Find a smaller test of the same
  thing, or narrow what you load.
- You are waiting on a build, a limit or another process → throughput-bound. Batch, run things in
  parallel, or do other work in the meantime.

## After the fix

The bound moves. A context fix often exposes an efficiency problem; an efficiency fix raises volume
until throughput gives out. Rerun the procedure from step 1 on a new failing case instead of
assuming the old diagnosis still holds.
