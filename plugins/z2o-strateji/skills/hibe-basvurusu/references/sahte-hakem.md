<!-- adapted from https://github.com/K-Dense-AI/scientific-agent-skills @ main after v2.72.0 (92ace75) skills/peer-review/SKILL.md, skills/peer-review/references/common_issues.md, skills/peer-review/assets/claim_evidence_matrix_template.csv, skills/hypothesis-generation/SKILL.md, skills/hypothesis-generation/references/concepts_and_workflow.md, skills/hypothesis-generation/references/hypothesis_quality_criteria.md, skills/research-grants/SKILL.md, skills/research-grants/references/writing_principles.md, skills/research-grants/references/proposal_types_and_resubmission.md, skills/research-grants/references/nstc_guidelines.md (MIT) -->

# Sahte hakem: mock review before submission

Run this on a complete draft while there is still time to change it: after the compliance matrix (SKILL.md Step 4) is filled and before the final checks in Step 6. The aim is to find what an evaluator would mark down. The review is the user's working document and never goes into the application.

**Inputs:** the current call text or guide, the compliance matrix, the full draft, budget, work plan, letters of intent, and the market working table from [pazar-buyuklugu.md](pazar-buyuklugu.md).

**Ground rules**

1. Score only against the call's own criteria, wording and scale: take them from the call text, or from [tr-ab-hibe.md](tr-ab-hibe.md) where it lists them (TÜBİTAK 1501 and 1507 dimensions, threshold and bonus points; Horizon Europe criteria, scale and thresholds). For the EIC Accelerator use the WP26 Guide for applicants linked there. Never invent weights; when the call gives none, judge each criterion on its own and do not add them up.
2. Never close a gap with an invented number, result, partner or letter. Mark it and ask the user (SKILL.md Step 5).
3. The draft is confidential: do not paste its text into web searches or outside services; search with generic terms.
4. Scores here are estimates for ranking the fixes, not a forecast. Never tell the user "bu başvuru geçer".
5. Check that the call is live: an archived call, an earlier period's guide or a funded project list does not show that the call is open now. Use the current call text, its amendments and its retrieval date.
6. Check the programme's current rules on generative AI in applications in the call text or guide; if they are not stated, write "doğrulanmadı". The science, the claims and the commitments in the application stay the user's and the team's; this review critiques and edits, it does not author them.

## 1. Claim-to-evidence table (iddia-kanıt tablosu)

List every central claim: technical novelty, performance figures, TRL, market size, customer demand, team capability, economic and national impact, need for public funding. One row per claim; split compound claims.

| No | Konum | İddia (kısa) | Tür | Kanıt kimlikleri | Destek | Sorun | Düzeltme |
|---|---|---|---|---|---|---|---|

Tür is tanımlayıcı, karşılaştırmalı, nedensel or öngörü. Kanıt is a test report, pilot data, a dataset and metric, a search record, a letter, or a source ID from the market table. Destek is destekleniyor, kısmen, desteklenmiyor or değerlendirilmedi.

1. A citation at the end of a paragraph does not support every sentence in it.
2. "Yeni", "ilk" and "rakipsiz" need a documented search (date, databases, queries) run with `z2o-core:arastirma`. Write "the documented search found no equivalent", never "no prior work exists".
3. A performance figure states its test conditions: dataset, environment, metric, sample size, date.
4. Causal wording ("artırır", "reduces") needs a comparison that rules out the rivals in section 3; otherwise write what the pilot showed and under which conditions.
5. A letter of intent shows interest, not revenue.
6. Every number in the summary appears in the body with the same value and source.

## 2. Score against the call's criteria

| Kriter (call wording) | Güçlü yönler (konum) | Zayıf yönler (konum) | Tahmini puan (call's scale) | Eşik riski | Puanı yükseltecek düzeltme |
|---|---|---|---|---|---|

Read the draft twice: once as a domain expert checking method and feasibility, once as an evaluator reading many proposals in one sitting who wants clear objectives, answers that are easy to find and numbers that match. Spend the effort where the call puts the weight. A criterion close to a rejection threshold is a critical finding whatever the other scores are. For a GO/NO GO step such as EIC Step 1, record the verdict you expect from each remote expert that tr-ab-hibe.md describes, with the reason.

## 3. Rival explanations for the main claims

For each main technical and impact claim, write the explanations an evaluator could prefer and check whether the draft rules them out. Write your own rivals before asking any tool for more, do not force a fixed number, and keep "mixed or unknown" open.

| Ana iddia | Rakip açıklama | Taslakta ayırt eden kanıt | Düzeltme |
|---|---|---|---|

| Claim type | Rivals to test |
|---|---|
| Technical performance | The gain comes from the test set, data leakage or easier conditions, not the method; from hardware, not the model; it holds in the lab or at one site but not across lighting, camera angles, new sites or new users; an existing product or open model already does it |
| Pilot results | The pilot customer was selected or helped (discount, extra support); novelty effect; one site does not represent the segment |
| Market | Market growth, not the product, drives the projected revenue; customers buy for another reason (price, bundled hardware); procurement, regulation or certification delays adoption; an incumbent can copy fast |
| Economic and national impact | Import substitution assumes buyers switch at equal price and quality; jobs counted that the plan does not fund |

Fix in this order of preference: add or cite the evidence that separates the claim from its rival; narrow the claim to what was shown; add the limitation and its mitigation to the risk table; plan the missing test in a work package.

## 4. Typical evaluator objections

| Objection | Usually hits (Horizon Europe / TÜBİTAK) | Typical fix |
|---|---|---|
| Objectives vague or not measurable | Excellence / Boyut I | Measurable success criteria per work package |
| Incremental work presented as a breakthrough | Excellence / Boyut I | State-of-the-art comparison with sources and a search record |
| Too ambitious for the time and budget | Implementation / Boyut II | Re-scope; milestones with go/no-go points |
| Budget does not match the activities | Implementation / Boyut II | Person-months and purchases mapped to tasks ([research-budget.md](research-budget.md)) |
| A critical competence missing from the team | Implementation / Boyut II | Named hire, partner or subcontractor, with evidence |
| Generic risk table | Implementation / Boyut II | Specific technical and market risks with owner and mitigation |
| Market not credible; technology push without a named customer | Impact / Boyut III | The red flags in [pazar-buyuklugu.md](pazar-buyuklugu.md); named segments, letters, pilot data |
| Exploitation plan vague | Impact / Boyut III | Go-to-market, pricing, channels, IP; for EIC Step 2 the freedom-to-operate analysis listed in tr-ab-hibe.md |
| Camera images, biometric or children's data not addressed | Ethics and data-protection parts of the form | `z2o-uyum:kvkk-gdpr`, `z2o-uyum:eu-ai-act` |
| Numbers differ between summary, body, budget, Gantt and deck | Every criterion | One working table; the SAYI check in `z2o-core:teslim-kontrolu` |

The mapping is a guide; the call's own criterion text decides. For the EIC Accelerator, map the same objections to the criteria in the WP26 Guide for applicants.

## 5. Fix log (düzeltme günlüğü)

Every finding from sections 1 to 4, from Çapraz Göz and from the reviewer agent gets a numbered row:

| No | Bulgu | Kriter | Önem | Konum | Düzeltme | Sorumlu | Durum | Tarih |
|---|---|---|---|---|---|---|---|---|

1. Önem: **kritik** (eligibility, compliance or threshold risk), **büyük** (costs points on a criterion), **küçük** (clarity or consistency).
2. Durum: açık; düzeltildi (name the new section or version); değiştirilmedi (with the reason the user accepted).
3. After fixing, re-run section 1 on the changed parts: one fix can break a number elsewhere.
4. Report to the user in Turkish as a numbered list: critical findings first, then the questions only he can answer.
5. Keep the log with the project files. After a rejection, map every evaluator comment to a row before resubmitting; the EIC resubmission limit is in tr-ab-hibe.md.

## 6. Çapraz Göz and the reviewer agent

After your own pass, follow the cross-review protocol (Çapraz Göz) in `z2o-core:teslim-kontrolu`, file `references/capraz-goz.md`. The independent pass belongs to the reviewer agent `z2o-core:hakem-hibe`. Unless capraz-goz.md says otherwise, give it the call text, the criteria table from section 2 and the draft, without your own findings, so its pass stays independent. Merge its findings into the same log, then run `z2o-core:teslim-kontrolu` with `--musteri` on every file that will be uploaded.
