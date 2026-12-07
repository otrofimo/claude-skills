# Claude Skills

A collection of skills for [Claude Code](https://docs.anthropic.com/en/docs/claude-code). Each skill adds a slash command or automation that extends what Claude can do in your terminal.

## Skills

| Skill | Command | Description |
|-------|---------|-------------|
| [Council](skills/council/) | `/council` | Virtual advisory board of domain experts. Feynman is always present to ask first-principles questions. |
| [Council Grill](skills/council-grill/) | `/grill` | Grill-me meets the council: an interrogator walks the decision tree asking the whole frontier each round, the council answers and pushes back, and the loop runs until every decision is settled and a spec falls out. Council runs on the Codex MCP where available, otherwise two Fable-class agents taking turns. |
| [Interrogation Protocol](skills/interrogation-protocol/) | `/interrogate` | Cognitive lens analysis — 36 operational protocols across design, engineering, business, product, refactoring, security, and AI. Not persona simulation; transferable methods. |
| [Auto-Archive](skills/auto-archive/) | `/archive` | Auto-archive sessions at 60% context window with keyword-indexed summaries for LLM discoverability. |
| [Cognitive Mesh](skills/cognitive-mesh/) | `/mesh` | BDI+OODA cognitive mesh for structured problem-solving. Beliefs-Desires-Intentions manage internal state, Observe-Orient-Decide-Act drive execution. The mesh tightens each cycle until the problem is solved. Execution, not analysis. |
| [Picasso Bull](skills/picasso/) | `/picasso` | Progressive code refinement through deliberate waves, inspired by Picasso's Bull lithograph series. Wave 1 makes behavior and invariants explicit; later waves remove non-essential complexity while preserving them. |
| [Rails PBT](skills/rails-pbt/) | `/rails-pbt` | Property-based tests for Rails with the `pbt` gem. Ranks targets by blast radius, writes a property catalog for human review, then generates plain RSpec property specs from eight recipes and triages the failures. |
| [lplan](skills/lplan/) | `/lplan` | Lucas Meijer's planning skill: the agent writes every choice as a numbered proposal, with rationale and alternatives folded away. Reply tersely (`accept`, `3b`, `implement`) instead of answering one question at a time. |
| [Four Bounds](skills/four-bounds/) | `/four-bounds` | Name why an agent can't do a task: intelligence, context, efficiency or throughput, with the question that separates each pair. Concepts, not a procedure. |
| [Constraint Loop](skills/constraint-loop/) | `/constraint-loop` | Theory of Constraints for agent workflows: the constraint is where work piles up, most constraints are policies, more WIP means longer cycle time, delete before you optimize. For when more agents did not mean faster delivery. |
| [Leverage Points](skills/leverage-points/) | `/leverage-points` | Meadows' twelve leverage points translated for agent systems, plus the hallway-meter question: can the agent see the consequence of a decision when it makes it? |
| [Chief of Staff](skills/chief-of-staff/) | `/chief-of-staff` | Works for one principal: takes in work, delegates to other agents, and brings back only decision-ready items. A script keeps the queue and run ledger and enforces WIP limits; the method is left to the agent. |

## Installation

### Via Plugin Marketplace

```bash
# Add the marketplace
/plugin marketplace add otrofimo/claude-skills

# Install a skill
/plugin install council@claude-skills
/plugin install council-grill@claude-skills
/plugin install interrogation-protocol@claude-skills
/plugin install auto-archive@claude-skills
/plugin install cognitive-mesh@claude-skills
/plugin install picasso@claude-skills
/plugin install rails-pbt@claude-skills
/plugin install lplan@claude-skills
/plugin install four-bounds@claude-skills
/plugin install constraint-loop@claude-skills
/plugin install leverage-points@claude-skills
/plugin install chief-of-staff@claude-skills
```

### Uninstalling

```bash
# Remove a skill
/plugin uninstall council@claude-skills
/plugin uninstall council-grill@claude-skills
/plugin uninstall interrogation-protocol@claude-skills
/plugin uninstall auto-archive@claude-skills
/plugin uninstall cognitive-mesh@claude-skills
/plugin uninstall picasso@claude-skills
/plugin uninstall rails-pbt@claude-skills
/plugin uninstall lplan@claude-skills
/plugin uninstall four-bounds@claude-skills
/plugin uninstall constraint-loop@claude-skills
/plugin uninstall leverage-points@claude-skills
/plugin uninstall chief-of-staff@claude-skills

# Remove the marketplace (optional)
/plugin marketplace remove otrofimo/claude-skills
```

### Manual Installation

Clone and copy the skill you want:

```bash
git clone https://github.com/otrofimo/claude-skills.git
cp -r claude-skills/skills/council ~/.claude/skills/
cp -r claude-skills/skills/council-grill ~/.claude/skills/
cp -r claude-skills/skills/interrogation-protocol ~/.claude/skills/
cp -r claude-skills/skills/auto-archive ~/.claude/skills/
cp -r claude-skills/skills/cognitive-mesh ~/.claude/skills/
cp -r claude-skills/skills/picasso ~/.claude/skills/
cp -r claude-skills/skills/rails-pbt ~/.claude/skills/
cp -r claude-skills/skills/lplan ~/.claude/skills/
cp -r claude-skills/skills/four-bounds ~/.claude/skills/
cp -r claude-skills/skills/constraint-loop ~/.claude/skills/
cp -r claude-skills/skills/leverage-points ~/.claude/skills/
cp -r claude-skills/skills/chief-of-staff ~/.claude/skills/
```

## License

MIT
