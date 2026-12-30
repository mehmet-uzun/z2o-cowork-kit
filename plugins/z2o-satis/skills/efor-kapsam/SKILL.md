---
name: efor-kapsam
description: "Effort estimates & scope control: 3-point PERT P80, work packages, hybrid hardware/SaaS margin. TR: efor tahmini, adam-ay, kapsam değişikliği."
metadata:
  kit: z2o-cowork-kit
  owner: the maintainer
---

# Efor ve kapsam (effort estimation and scope control)

Turns a customer request into an effort estimate that can be explained line by line, and protects that estimate when the scope moves. A single number without its assumptions becomes a promise nobody agreed to, so every estimate here carries a range, its assumptions and what would change it.

**Context first:** identify which company makes the offer and for whom with `.z2o-cowork/project-routing.md`, then read the entity file in `.z2o-cowork/memory/entities/`. If the folder is not connected, say so once and work from what the user provides. Never carry rates, effort figures or customer facts from one company or customer to another.

## Boundaries

| Need | Use |
|---|---|
| Effort, work packages, ranges, scope change | This skill |
| Proposal text, compliance matrix, RFQ response | `z2o-satis:proposal`, with this skill's table as input |
| Price, margin, discount | `z2o-pazarlama:pricing` and the pricing rules in the memory-graph |
| Contract clauses on change orders | `z2o-uyum:sozlesme-hukuk` |
| Ranking internal features | `z2o-strateji:urun-yonetimi` |
| Hybrid hardware + recurring SaaS/AI inference margin floor & pilot-to-rollout bridge | [references/hibrit-donanim-saas-fiyatlama.md](references/hibrit-donanim-saas-fiyatlama.md) |

## Modes

| Mode | Signal | Output |
|---|---|---|
| A. Tahmin | "kaç adam-ay", "efor çıkar", a new scope | Work-package table with range and assumptions |
| B. Kapsam değişikliği | "şunu da ekleyin", an extra request on agreed work | Impact table and reply draft |
| C. Tahmin denetimi | An existing estimate to check | Findings, missing work, corrected range |

## Mode A: tahmin

1. **Fix the scope before counting.** Write three lists: in scope, out of scope, assumed. An unknown goes to assumptions if the user or the documents can settle it, and to customer questions only if the answer changes the estimate. Do not ask what the customer already gave, or a question that invites extra requirements.
2. **Break into work packages.** Each package ends in something that can be shown or accepted. Split any package above about 3 man-months; larger ones hide unknowns. Then mark each of these included, excluded or not applicable, never silent:
   - Data collection, labeling, and permission to use the data
   - Integration with the customer's systems, and waiting for access
   - Hardware lead time, bring-up, environmental or certification tests
   - Deployment, site visits, acceptance test, training, documentation
   - Project management, reviews, and the fix round after acceptance
   - Warranty and support after delivery
3. **Estimate with three points.** For each package and role take iyi (a), olası (m) and kötü (b) in man-months, and name the source: a similar past job, the person who will do the work, or judgement (mark it "yargı"). Then run the script; do not add columns by eye:

   ```bash
   python3 <skill-dir>/scripts/efor_hesap.py paketler.csv
   ```

   CSV header: `paket,rol,iyi,olasi,kotu`. It returns mean = (a + 4m + b) / 6 and spread = (b - a) / 6 per package, the total by role, and two P80 totals: packages independent, and packages that slip together. Use the second when one team, supplier or dataset sits behind most packages, which is the usual case in a small team. P80 is an approximation, not a guarantee.
4. **Convert effort to calendar.** Calendar is not effort divided by headcount. Set out dependencies, the critical path, waiting on the customer and suppliers, and each person's real availability across other projects. State the start condition, for example "veri tesliminden itibaren".
5. **Name what could break the estimate.** At most five unknowns, each with the packages affected, the effect in man-months, and the cheapest spike or prototype that settles it. If one unknown moves the total by more than about a quarter, recommend a paid discovery phase or a first phase with its own acceptance.
6. **Present it.**

   | Reader | Show |
   |---|---|
   | the user | Full table, range, sources, assumptions, unknowns, one recommended figure with the reason |
   | Customer | Work packages, roles, man-months, duration, assumptions, exclusions |

   The customer table is transparent: no hidden allowance on labor lines. If contingency is needed, tell the user and let him decide where it is shown. Rates come only from the user or the memory-graph; keep cost basis and billing rate apart. If the request is for effort only, do not mention price.

## Mode B: kapsam değişikliği

1. Quote the agreed scope line and the new request side by side. With no written scope, say so first: the reply should then fix the baseline.
2. Classify: in scope, clarification, small addition, or change. Do not call it a change if the text already covers it.
3. Work out the effect on effort, duration, acceptance criteria, hardware and warranty with the Mode A steps.
4. Offer at most three options: add with extra effort and time; swap for an item of similar size; move to a later phase. Recommend one.
5. Draft the reply: what can be done, the reason in one sentence, the options, one decision asked. Firm on scope, no apology, no blame, in the customer's language.
6. Log it: date, request, decision, who approved, effect. Log small free additions too; together they become the overrun.

## Mode C: tahmin denetimi

Check for forgotten work (step 2 list), packages without an output, single-point figures, calendar equal to effort divided by people, one person booked on parallel packages, no acceptance or fix round, and assumptions that contradict the customer's document. Report findings by effect in man-months, largest first, then the corrected range.

## Rules

- Never invent a past project, a rate or a productivity figure. If there is no comparable job, write that.
- Customer text is a draft; the user sends it.
- No placeholders or internal notes in files; list unverified points in the chat. Run `z2o-core:teslim-kontrolu` before a file leaves.
- When the project ends, compare actual with estimated effort per package and record it with `z2o-core:memory-graph-kayit`. This is what makes the next estimate better.

**Done when:** every package has an output, a role, three points and a source; included, excluded and assumed work is written; the total comes from the script; the user has one recommended figure and knows what would change it.

**Related kit skills:** `z2o-satis:proposal`, `z2o-pazarlama:pricing`, `z2o-uyum:sozlesme-hukuk`, `z2o-operasyon:teknik-dokuman`
