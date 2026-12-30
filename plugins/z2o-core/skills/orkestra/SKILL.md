---
name: orkestra
description: "Multi-tier Claude orchestra: Haiku scout, Sonnet executor, Opus orchestrator/reviewer via catalog/models.json. TR: orkestra modu."
license: Apache-2.0
metadata:
  kit: z2o-cowork-kit
---

# Orkestra (multi-tier Claude orchestration)

When multi-step work spans several files, sources, or deliverables, run it as a tiered Claude orchestra: the main session plans, delegates, and decides; a Haiku scout gathers exact file/source locations; a Sonnet executor builds drafts and files; an Opus reviewer audits outputs in an independent context. Active model tiers are stored in `catalog/models.json` (and project override `.z2o-cowork/models.local.json`) and can be updated anytime via `python3 tools/z2o_cowork_setup.py models`.

## When to run

- The task spans several files, sources, or steps, or produces a formal deliverable (`.docx`, `.pdf`, `.xlsx`, `.pptx`, `.md`, `.html`).
- The user asks for `"orkestra modunda yap"` or `"orchestra mode"`.
- Skip for a quick answer, a single small edit, or casual Q&A: work directly.
- Approval rules never change. Deleting, modifying existing user files, sending messages, publishing, or spending paid credits always require explicit human approval from the orchestrator.

## Default Roles (configurable in `catalog/models.json`)

| Rol | Ajan | Varsayılan Katman | Yetki |
|---|---|---|---|
| Orkestratör | Ana oturum | `opus` (`orchestrator`) | Plan, karar, onay soruları, son metin |
| Keşifçi | [kesifci](../../agents/kesifci.md) | `haiku` (`scout`) | Salt okuma: çalışma alanı, bellek, web |
| Uygulayıcı | [uygulayici](../../agents/uygulayici.md) | `sonnet` (`executor`) | Yalnız verilen yollara yeni dosya |
| Denetçi | [kalite-denetcisi](../../agents/kalite-denetcisi.md) | `opus` (`reviewer`) | Salt okuma, ayrı bağlam |

Review by output type:

| Çıktı | Denetim |
|---|---|
| File deliverable (`.docx`, `.pdf`, `.xlsx`, `.pptx`, `.md`, `.html`) | [teslim-kontrolu](../teslim-kontrolu/SKILL.md) with `kalite-denetcisi` on `reviewer` tier; `gorsel-denetci`, `iddia-dogrulayici`, and Cross-Eye reviewers (`hakem-*`) as required |
| Plan, decision, or strategy | `z2o-strateji:kirmizi-takim` on `red_team` tier |
| Script or workflow | `kalite-denetcisi` on `reviewer` tier with acceptance criteria and test command |

## Flow

1. **Criteria:** Open `teslim-kontrolu` Step 0 (`kabul defteri`) for deliverables, or write 3 to 7 numbered acceptance criteria. Load `.z2o-cowork/memory/PROJECT_MEMORY.md` and `project-routing.md` first.
2. **Work packages:** Split into independent packages (goal, inputs, output paths, criteria, audience, language). Run independent packages in parallel.
3. **Scout:** Send `kesifci` to locate exact files, line numbers, or web facts. Do not dump raw files into the orchestrator context.
4. **Execute:** Delegate drafting, tables, formatting, and conversions to `uygulayici`. Keep core trade-offs, pricing logic, and executive judgment in the orchestrator.
5. **Review:** Send only criteria and output paths (never the drafting chat) to the independent reviewer.
6. **Fix loop:** Route every `GEÇMEDİ` item back to `uygulayici` (max 2 rounds; escalate remaining items to the user).
7. **Deliver:** Verify final outputs once, list unverified points in chat (never inside the file), and record durable decisions via `z2o-core:memory-graph-kayit`.

## How to call

1. If the Agent tool lists the plugin agent type (`z2o-core:kesifci`, `z2o-core:uygulayici`, `z2o-core:kalite-denetcisi`, `z2o-strateji:kirmizi-takim`), invoke it and pass `model` explicitly (`haiku`, `sonnet`, or `opus` per `catalog/models.json`).
2. Otherwise spawn a general-purpose subagent prompted with the full text of `<skill-dir>/../../agents/<name>.md` plus the package brief, passing `model` explicitly.
3. If the runtime cannot set a requested tier, report `"model: belirlenemedi"` for that role.

## Report

End the delivery message with one line:

`Orkestra: keşifçi N (haiku), uygulayıcı N (sonnet), denetçi N (opus); düzeltme turu N.`
