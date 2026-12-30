---
name: marka-sesi
description: "Applies portable brand voice cards (core, product, overlay) to copy and drafts new cards. TR: marka sesi, ses tonu, marka dili."
license: Apache-2.0
metadata:
  kit: z2o-cowork-kit
---

# Marka sesi (portable brand voice cards)

The voice system uses three layers. Load them in order before drafting customer, investor, or marketing copy.

1. **Core card** (`.z2o-cowork/brand-voices/core.md`): company identity, sentence patterns, banned words, red lines, default dials, and audience axis table.
2. **Product card** (`.z2o-cowork/brand-voices/<product>.md`): overrides dials and adds product tone, examples, and tagline.
3. **Audience overlay** (`.z2o-cowork/brand-voices/investor-overlay.md`): applied on top of the product card for investor decks, grants, and board memos.

## Where the cards live

- Workspace source of truth: `.z2o-cowork/brand-voices/` (initialized by `python3 tools/z2o_cowork_setup.py tailor` or `memory init`).
- Open-source starter templates live in [references/sablonlar/core-template.md](references/sablonlar/core-template.md), [references/sablonlar/product-template.md](references/sablonlar/product-template.md), and [references/sablonlar/investor-grant-overlay.md](references/sablonlar/investor-grant-overlay.md).
- If the workspace has no custom cards yet, say so in one line and use the starter templates or draft custom cards with the workflow below.

## Facts come from workspace memory, not from voice cards

Voice card examples illustrate tone and rhythm only. Every factual claim, metric, customer name, and status must come from `.z2o-cowork/memory/entities/<entity>.md` (or `.z2o-cowork/memory/PROJECT_MEMORY.md`). On any conflict, the memory entity file wins. Never reuse placeholder example numbers from a template in a deliverable.

## Process

1. Identify the product and audience from `.z2o-cowork/project-routing.md`.
2. Load core card, product card, and audience overlay (if applicable). State the active dials in one line (technical depth, warmth, persuasion, formality).
3. Draft copy checking banned words, red lines, sentence length (8 to 15 words default), short paragraphs (max 3 sentences for product copy, max 5 for proposals), and exact taglines.
4. For high-stakes assets, run the severity-ranked review in [references/brand-review.md](references/brand-review.md).
5. If text reads mechanical, run `z2o-core:humanizer`; before delivering files, run `z2o-core:teslim-kontrolu`.

## Drafting a card for a new product

1. Gather existing public material (site copy, decks, posts) with [references/discover-brand.md](references/discover-brand.md).
2. Draft the card using [references/guideline-generation.md](references/guideline-generation.md) and the starter templates under `references/sablonlar/`, marking confidence per section.
3. Save the approved card into `.z2o-cowork/brand-voices/<product>.md`.

**Related kit skills:** `z2o-core:humanizer`, `z2o-pazarlama:copywriting`, `z2o-uyum:reklam-iddialari`, `z2o-core:teslim-kontrolu`
