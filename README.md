# Zero-to-One Cowork Kit (`z2o-cowork-kit`)

Dynamic, Apache-2.0 licensed **Claude Cowork & Claude Desktop** plugin operating system for 0-to-1 founders, product, marketing, design, B2B sales, compliance, and operations teams: **7 plugin, 54 skill, 9 komut, 13 ajan** and 450+ lazy-loaded reference playbooks.

## Why `z2o-cowork-kit`?

- **Built specifically for Claude Cowork's listing budget:** Claude Cowork displays every top-level skill name while budgeting roughly `10,000` characters for all skill and command descriptions combined. `z2o-cowork-kit` keeps the entire 7-plugin catalog under `8,000` characters (even when every plugin is loaded at once) and uses `z2o_cowork_setup.py tailor --package` to package only the 3 to 5 plugins your business actually needs (`3,500 - 6,500` chars).
- **Hub-and-reference lazy loading:** Each top-level hub skill includes a `"Which file to read"` table pointing to deep `references/*.md` playbooks and Python stdlib scripts loaded only on demand.
- **Living setup, never rigid (`tailor` + `evolve`):** Start from your actual business model, stage (`idea`, `mvp`, `growth`, `scale`), and channels; dynamically evolve as you add products, markets, compliance duties, or rules.
- **Portable workspace memory + one-way read-only Obsidian bridge:** Scaffolds `.z2o-cowork/memory/` (`PROJECT_MEMORY.md`, `DECISIONS.md`, `LESSONS.md`, `NEXT_ACTIONS.md`, `entities/`, `sessions/`, `log.md`) and `.z2o-cowork/brand-voices/` with clean open-source templates. Optionally reads an existing Obsidian vault strictly in one-way read-only mode.
- **Cross-skill journeys & quality gates:** Explicit transitions (`catalog/transitions.json`) connect 0-to-1 validation (`F0-F9` / `K0-K9`), content/Reels growth flywheels, mobile paywall loops, B2B RFP-to-handover, grants/board decks, hardware BOM/rollout, and regulated launches (MedTech MDR/ISO 13485, EdTech COPPA/GDPR-K/AADC, e-commerce 6502/Omnibus) through pre-delivery QA (`z2o-core:teslim-kontrolu`).
- **Updatable Claude model routing (`catalog/models.json`):** Switch orchestra tiers (`orchestrator`, `scout`, `executor`, `reviewer`, `red_team`) via presets (`claude-balanced`, `claude-max-quality`, `claude-lean`) or project-local `.z2o-cowork/models.local.json` without editing code.

## Plugins (`7 plugin, 54 skill, 9 komut, 13 ajan`)

| Plugin | Skills | Commands | Agents | Scope |
|---|---|---|---|---|
| `z2o-core` | 10 | 3 | 9 | Living setup (`z2o-setup`, `/z2o-core:kurulum-rehberi`), multi-tier Claude orchestra, portable brand voice, pre-delivery QA & Cross-Eye review (`teslim-kontrolu`), TR/EN humanizer, cited research, portable memory-graph, setup audit, catalog refresh |
| `z2o-pazarlama` | 14 | 1 | 0 | Strategy/PR, copywriting, ASO, mobile onboarding & paywalls, web CRO, pricing, email lifecycles, paid ads, SEO & GEO, social media (Postiz drafts), visuals & 5-role Reels/TikTok video, growth reports & A/B experiments, long-form content |
| `z2o-strateji` | 10 | 3 | 3 | C-suite advisory & `F0-F9` gates, product management, AI agent design, board/investor decks & data room, financial models, SaaS metrics, scenario planning, competitive intel & market watch, R&D grants (TÜBİTAK/EIC/Horizon), data analysis |
| `z2o-tasarim` | 4 | 0 | 0 | UI/UX Pro Max (styles, palettes, typography, iOS HIG, WCAG), design systems & handoff, visual identity, branded document diagrams |
| `z2o-satis` | 5 | 0 | 0 | B2B proposals & RFP/RFQ responses, 3-point PERT P80 effort/scope & hybrid hardware/SaaS pricing guardrails, discovery calls, MEDDPICC deal strategy, cold outreach |
| `z2o-uyum` | 7 | 0 | 0 | KVKK/GDPR, EU AI Act/ISO 42001, ISO 27001, SOC 2, contracts & NDAs, TR/EU ad claims review, regulated verticals (`sektorel-regule-uyum`: MedTech MDR/ISO 13485, EdTech COPPA/GDPR-K/AADC, e-commerce 6502/Omnibus). Compliance readiness, not legal advice |
| `z2o-operasyon` | 4 | 2 | 1 | Operations & hardware BOM/field rollout/RMA, customer technical docs & acceptance tests, small-team HR, productivity, meeting pilot, Asana agent desk |

## Quick Start (Clean Clone, Zero External Dependencies)

```bash
# 1. Validate all 7 plugins, listing budget (< 9,000 chars), notices sync, and README counts
python3 tools/build.py --strict-budget 9000 --check-notices --check-readme

# 2. Tailor to your business, initialize .z2o-cowork/ memory & voice, update CLAUDE.md, and package only needed .plugin files
python3 tools/z2o_cowork_setup.py tailor \
  --work "B2B SaaS + Instagram Reels growth" \
  --stage mvp \
  --channels "instagram,linkedin,seo" \
  --with-instructions --package

# 3. Check non-negotiable must-haves and recommended cross-skill journey
python3 tools/z2o_cowork_setup.py must-haves
python3 tools/z2o_cowork_setup.py journey

# 4. Evolve later as your business adds new products, channels, or compliance needs
python3 tools/z2o_cowork_setup.py evolve \
  --add-work "iOS mobile subscription app and EU launch" \
  --add-rule "All outbound social and email items remain drafts until approved" \
  --package
```

Install the generated `.plugin` bundles (`dist/tailored/*.plugin`, or `dist/*.plugin` via `python3 tools/build.py --package`) in Claude Cowork under **Customize -> Plugins -> Upload from file**. See [docs/QUICKSTART.md](docs/QUICKSTART.md) for full workflows, Obsidian one-way read-only setup, and live Claude model switching.

## Verification, Security & Maintainer Commands

```bash
# Activate local pre-commit, commit-msg, and pre-push freshness + leak hooks
git config core.hooksPath tools/hooks

# Run strict portable leak guard (0 findings required)
python3 tools/leak_guard.py --all --strict-portable

# Run full Python 3.9+ unit test suite
python3 -m unittest discover -s tests -v
```

CI runs two separate workflows on every push and pull request:
- [`.github/workflows/leak-guard.yml`](.github/workflows/leak-guard.yml): runs `tools/leak_guard.py --all --strict-portable` only.
- [`.github/workflows/tests.yml`](.github/workflows/tests.yml): runs `tools/build.py --strict-budget 9000 --check-notices --check-readme --package` and `python -m unittest discover -s tests -v` on Python 3.9.

Maintainer upstream re-assembly (only needed when updating pinned upstream repos in `tools/sources.json`):
```bash
python3 tools/assemble.py --upstream <upstream-clones-dir>
python3 tools/fix_links.py --upstream <upstream-clones-dir>
python3 tools/readmes.py
```

## License

Core operating system, tooling, original `z2o-*` skills, agents, commands, and templates are licensed under the **Apache License, Version 2.0** (see [LICENSE](LICENSE) and [NOTICE](NOTICE)).

Copyright 2026 Mehmet Uzun and Zero to One Contributors. Adapted third-party upstream skills retain their respective MIT and Apache-2.0 licenses as documented in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
