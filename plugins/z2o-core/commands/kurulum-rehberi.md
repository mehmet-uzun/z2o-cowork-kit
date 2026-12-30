---
description: "Setup wizard: tailor Cowork plugins, memory, transitions, CLAUDE.md, models."
argument-hint: "[tailor | evolve | must-haves | models]"
---

# Kurulum Rehberi (interactive Cowork setup & evolution)

Interactive entry point for `z2o-core:z2o-setup`. Input: `$ARGUMENTS`.

## Modes

| `$ARGUMENTS` | Action |
|---|---|
| empty or `tailor` | Ask up to 4 concise questions about business model, stage, channels, and compliance; run `tools/z2o_cowork_setup.py tailor --with-instructions --package` (or scaffold `.z2o-cowork/` directly) and tell the user which `.plugin` files in `dist/tailored/` to load in Cowork |
| `evolve` | Ask what changed (new product, market, channel, or rule); run `tools/z2o_cowork_setup.py evolve --package`, update `PLAYBOOK.md` and `.z2o-cowork/memory/DECISIONS.md` |
| `must-haves` | Run `tools/z2o_cowork_setup.py must-haves` and present `INSTALLED`, `MISSING_CRITICAL`, and `RECOMMENDED` items in one table |
| `models` | Show `tools/z2o_cowork_setup.py models status` and offer switching presets (`claude-balanced`, `claude-max-quality`, `claude-lean`) or updating individual Claude tiers |

## Output

Return one compact table with: selected `z2o-*` plugins, exact listing character budget vs `9,000` target, starter skill + reference path, active journey, and any `MISSING_CRITICAL` must-haves.
