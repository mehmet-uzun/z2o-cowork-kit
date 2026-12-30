---
name: z2o-setup
description: "Dynamic Cowork OS setup: tailor plugins, evolve scope, workspace memory, must-haves, CLAUDE.md, models. TR: kurulum, kişiselleştir, evrim."
license: Apache-2.0
metadata:
  kit: z2o-cowork-kit
---

# Zero-to-One Cowork Setup (living onboarding & transitions)

Guides the user from a fresh clone of `z2o-cowork-kit` to a lean, personalized Claude Cowork setup without blowing Cowork's ~10,000-character skill listing budget. Unlike static kits, the configuration evolves as the business adds products, channels, compliance duties, or team members.

## When to use

- First-time setup in Claude Cowork or Claude Desktop ("bu repoyu işime göre kur", "tailor z2o-cowork-kit").
- Business scope changed ("yeni ürün ekledim", "Instagram ve TikTok'a çıkıyoruz", "AB pazarına açılıyoruz").
- Checking non-negotiable must-haves, workspace memory health, cross-skill next steps, `CLAUDE.md` / Cowork instructions, or updating Claude model tiers.

## Interactive flow (when working inside Claude Cowork)

1. **Discover the business in 4 short questions** (skip anything the user already stated):
   - What are you building or selling? (B2B SaaS, mobile subscription app, agency/consulting, AI agent, MedTech/cosmetics, EdTech/kids, e-commerce/DTC, hardware/edge-AI, creator/content, deep-tech grants)
   - Current stage (`idea`, `mvp`, `growth`, `scale`) and main channels?
   - Any regulated boundaries (health/medical claims, children under 16, EU/TR consumer law, AI Act, SOC 2/ISO 27001)?
   - Optional: do you keep an existing Obsidian vault you want read in one-way read-only mode?
2. **Run or guide `tailor`:**
   ```bash
   python3 tools/z2o_cowork_setup.py tailor \
     --work "<business summary>" \
     --stage <idea|mvp|growth|scale> \
     --channels "<comma-separated>" \
     --with-instructions --package
   ```
   This initializes `.z2o-cowork/` (`profile.json`, `project-routing.md`, `PLAYBOOK.md`, `memory/`, `brand-voices/`, `canonical-names.json`, `yasak-terimler.txt`), updates `CLAUDE.md` non-destructively, prints the exact Cowork listing character budget, and builds only the needed `.plugin` zips in `dist/tailored/`.
3. **Verify must-haves:**
   ```bash
   python3 tools/z2o_cowork_setup.py must-haves
   ```
   Surface every `MISSING_CRITICAL` item with its 1-line fix command.
4. **Navigate cross-skill transitions:**
   ```bash
   python3 tools/z2o_cowork_setup.py journey
   python3 tools/z2o_cowork_setup.py transition --from z2o-pazarlama:sosyal-medya
   ```
5. **Evolve continuously (never freeze after day 1):**
   ```bash
   python3 tools/z2o_cowork_setup.py evolve \
     --add-work "<new initiative>" \
     --add-channel "<new channel>" \
     --add-rule "<new operating rule>" --package
   ```
6. **Keep Claude model routing current without editing code:**
   ```bash
   python3 tools/z2o_cowork_setup.py models status
   python3 tools/z2o_cowork_setup.py models preset claude-max-quality
   ```

## Safety rules

- Never overwrite existing user prose in `CLAUDE.md`: only touch the managed `<!-- Z2O-COWORK-INSTRUCTIONS:START/END -->` block (`instructions --remove` reverses it cleanly).
- An Obsidian vault configured via `--obsidian-vault` is strictly one-way read-only; all new notes write to `.z2o-cowork/memory/`.
- Always keep `z2o-core` enabled and keep active Cowork listing characters under `9,000`.

**Related kit skills:** `z2o-core:sistem-denetimi`, `z2o-core:marka-sesi`, `z2o-core:memory-graph-kayit`, `z2o-strateji:yonetim-danismani`
