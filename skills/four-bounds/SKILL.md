---
name: four-bounds
license: MIT
metadata:
  version: "0.2.0"
description: A way to name why an AI agent cannot do a task: intelligence, context, efficiency or throughput. Use when an agent or agent pipeline is failing, flaky, too slow or too expensive; when someone asks "why can't the agent do this", "should we use a bigger model", "is this a prompt problem"; before changing a model, prompt, harness or budget in response to a failure; and on yourself when you have failed at the same step twice.
---

# Four Bounds

From swyx, "The Case for AI Systems Engineering" (Latent Space, Dec 2026). Whatever currently
limits a system is the only thing worth improving, so name the limit before changing anything.

|                | Agent | Environment |
|----------------|-------|-------------|
| **Capability** | **Intelligence**: can it reason through the task? | **Context**: does it have the right information? |
| **Capacity**   | **Efficiency**: can we afford one successful run? | **Throughput**: can we finish every job on time? |

What separates them:

- **Context or intelligence?** "Even if I gave it everything it needed, could it figure it out?"
  Hand a failing case the missing information and see. Context is the common one and intelligence
  the rare one, more so with each model release. A bigger model on a context problem fails the
  same way, more fluently.
- **Capability or capacity?** If it succeeds sometimes, or succeeds with the budget removed, the
  capability is there and the problem is cost.
- **Efficiency or throughput?** Is one run too expensive, or is one run fine and the whole
  workload not getting done (rate limits, GPUs, sandboxes, queues)?
- **Reliability** is efficiency. It can be bought with retries, voting or a verifier, so the real
  price of a task is cost per attempt divided by pass rate.

Two things to hold to:

- A diagnosis rests on something observed in a real failing case: a transcript, a pass rate, a
  bill, a queue length. Without that, getting the observation is the next step.
- Fixing one bound exposes the next. Say which one you expect.

If jobs are waiting on a person or a rule and not on compute, the limit is outside the agent; see
`constraint-loop`.
