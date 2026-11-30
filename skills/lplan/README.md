# lplan

Plan with an agent by reading less and typing less. Written by
[Lucas Meijer](https://github.com/lucasmeijer); "lplan" is short for "Lucas plan".

Instead of interviewing you one question at a time ("how do you want to do X? A, B or C?"), the
agent researches the task, then writes every choice as a numbered **proposal**, already phrased as
its recommendation. The rationale and the lettered alternatives sit in a collapsed fold-out next to
each proposal. If you agree, keep reading. Open a fold-out only when you don't.

## Usage

Ask for an lplan:

```
/lplan add CSV import for 100k-row contact lists
```

Then reply tersely:

| Reply | Meaning |
| --- | --- |
| `accept` | Accepts all proposals. |
| `accept, but I don't know about 4..` | Accepts 1, 2 and 3. Assumes you have not read 5, 6 or 7. |
| `3b` | Accepts 1 and 2, rejects 3 and takes alternative 3b. Assumes you have not read 4, 5 or 6. |
| `implement` | Accepts all, leaves lplan mode and starts building. |

## How it works

- Proposals are ordered by how much of the plan would change if you pushed back on them, biggest first.
- Each round has 4–10 proposals. Open ones carry over; later-stage choices wait for later rounds.
- Every reply after feedback opens with one line saying how the agent read your decision, plus a tally of what is still open.
- When you push back on a proposal, the agent assumes you stopped reading there and may rewrite the ones after it.

## Files

| File | Purpose |
| --- | --- |
| `SKILL.md` | The skill instructions. |
| `fallback-render.html` | Template for hosts that can't show inline HTML: the agent fills it in, and each proposal in the chat links to its fold-out (`#p3` opens proposal 3). |

## Source

Copied unchanged from
[lucasmeijer/AgentsInTheCloud](https://github.com/lucasmeijer/AgentsInTheCloud/tree/66b309655bb1cea824e8531a9a0b499b231a2565/.agents/skills/lplan)
at commit `66b3096` (Nov 9, 2026). That is the newest version: it shows the reply guide as a table,
which the copy in [lucasmeijer/lucas-skills](https://github.com/lucasmeijer/lucas-skills/tree/main/skills/lplan)
doesn't have yet. More about the idea: [lucasmeijer.com/skills/lplan](https://lucasmeijer.com/skills/lplan/).

MIT licensed, © 2026 Lucas Meijer. See [LICENSE](LICENSE).
