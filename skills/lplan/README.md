# lplan

An **lplan** (Lucas plan) is a way of aligning on a design before any code is written. Instead of
asking the user questions, Claude researches the codebase until it has an opinion, then writes the
*answers* as numbered proposals. Each proposal carries a collapsed background section with the
rationale and lettered alternatives, so the user reads one line per decision and only opens the
fold-out when they want to push back.

Written by [Lucas Meijer](https://github.com/lucasmeijer) and vendored here unchanged from
[`llvm-rewrite/.agents/skills/lplan`](https://github.com/lucasmeijer/llvm-rewrite/tree/main/.agents/skills/lplan).

## Usage

```
/lplan add rate limiting to the public API
/lplan migrate the job queue off Redis
```

Claude answers with a round of 4–10 proposals, ordered by how much of the plan would change if you
rejected them. The first round ends with the response grammar:

```
accept                          -> accepts all
accept, but I don't know about 4 -> accepts 1–3, assumes you have not read 5+
3b                              -> accepts 1 & 2, rejects 3, takes alternative 3b
implement                       -> accepts all, leaves lplan mode, starts implementing
```

Every reply after that opens with one line stating how your feedback was interpreted and a tally of
which proposals are still open. Open proposals are carried into the next round; accepted ones
become decisions.

## How proposals are presented

The background sections are meant to be available, not in the way. The skill has two modes:

- **Inline visualization**, when the host offers a way to embed HTML in a reply (an
  `inline-content:` image or a `visualize` skill). Each proposal gets a `<details>` fold-out right
  next to it.
- **Fallback**, everywhere else. Claude writes a standalone HTML page from `fallback-render.html`
  into a temporary location, lists the proposals without background in the reply, and links each one
  to its anchor in that page. The page opens the linked fold-out automatically.

Raw `<details>` or other HTML is never placed in the reply text itself.

## What ships

```
SKILL.md               the protocol
fallback-render.html   template for the fallback presentation (light/dark, anchors open fold-outs)
```

## Install

```bash
/plugin marketplace add otrofimo/claude-skills
/plugin install lplan@claude-skills
```

## Credit and license

The skill text and template are Lucas Meijer's, from the
[llvm-rewrite](https://github.com/lucasmeijer/llvm-rewrite) repository. That repository does not
carry a license file, so unlike the other skills in this collection this one is **not** offered
under MIT; it is redistributed here with attribution for convenience. If you are the author and
would prefer it removed or relicensed, open an issue.
