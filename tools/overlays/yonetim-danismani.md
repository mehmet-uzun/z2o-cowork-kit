## How the roles work in Cowork (kit overlay)

- "[INVOKE:role|question]" in the text above means: read that role's reference from the router and answer in that lens. For a board meeting (complexity 4 or 5) run the roles one after another, or as parallel subagents when the user wants depth, then synthesize; label each role's view.
- Company context comes from .z2o-cowork: `about-me.md`, `project-routing.md`, the entity files in `memory-graph/entities/`, and `memory-graph/log.md` for past decisions. There is no separate company-context file.
- Decisions are recorded in the memory-graph with `z2o-core:memory-graph-kayit` (session note and a log line), not in `~/.claude/decisions` or any other folder a reference mentions.
- Expert councils and famous-founder lenses are simulations: label them as such and never attribute a quote to a real person.
- the user runs several companies: keep VentureCo, RetailAI, EdgeGuard and HardwarePartner facts separate, as project-routing says.
- Give the recommendation first, then the reasoning; do not hide a clear view behind questions.
