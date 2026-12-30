<!-- adapted from https://github.com/anthropics/claude-for-legal @ main (4a6c651) ai-governance-legal/skills/use-case-triage/SKILL.md, ai-governance-legal/skills/aia-generation/SKILL.md, ai-governance-legal/skills/vendor-ai-review/SKILL.md, ai-governance-legal/CLAUDE.md (Apache-2.0) -->

# Yapay zeka kullanım triyajı ve tedarikçi incelemesi

For "can we use AI for X", "is this feature allowed in the EU" and "review this AI vendor's terms". This file classifies and routes; article detail stays in [eu_ai_act_titles.md](eu_ai_act_titles.md), [high_risk_systems_annex_iii.md](high_risk_systems_annex_iii.md), [gpai_obligations.md](gpai_obligations.md) and [cross_framework_mapping_ai_act.md](cross_framework_mapping_ai_act.md); application dates are in the omnibus note in SKILL.md. Articles below were read on EUR-Lex on 2026-10-01 in the consolidated Regulation (EU) 2024/1689 of 27.07.2026, as amended by Regulation (EU) 2026/1744 (OJ 24.7.2026); Articles 50 and 53 were read on the Commission's AI Act Service Desk, which still shows the 2024 text. Not legal advice.

## 1. Intake

Ask only what the request and the product's memory-graph entity do not already answer.

1. What does the AI do: generate content, score, classify, recommend, decide, act?
2. Who is affected: customers, staff, children, people on premises or in public places?
3. Does a person check the output before anything happens, and how often do they change it? ("Rarely" means no real oversight.)
4. What goes in: personal data, faces or bodies, health information, children's data, camera footage?
5. Which model and vendor, through which layer (direct API, cloud AI service, SaaS); fine-tuned or trained on the user's or a customer's data?
6. Where is it sold and used; is any output used in the EU?
7. Under whose name or trademark does it reach users?
8. Stage: idea, pilot, live, scaled?
9. What does a wrong output cost, and who bears it?
10. What evidence of accuracy exists (dataset, conditions, date)?

## 2. Classification path (stop at the first hit)

| Step | Question | Result | Basis |
|---|---|---|---|
| 0 | EU nexus: placed on the market or put into service in the EU, a deployer in the EU, or output used in the EU? | No: the AI Act does not apply; KVKK, contracts and ad rules still do | Art. 2(1)(a)-(c) |
| 0b | Used exclusively for military, defence or national security; or research and development before market without real-world testing? | Out of scope for that use only; civilian or dual-use versions are in scope, real-world testing is not excluded | Art. 2(3), 2(8) |
| 1 | Role per system: provider (develops it, or has it developed, and places it on the market or puts it into service under its own name or trademark) or deployer (uses it under its authority) | the user's own products: provider. A deployer or distributor becomes provider of a high-risk system by putting its name on it, substantially modifying it, or changing its purpose into a high-risk one | Art. 3(3), 3(4), 25(1) |
| 2 | Prohibited: manipulative or deceptive techniques causing significant harm; exploiting vulnerabilities of age, disability or a social or economic situation; realistic intimate images of an identifiable person without explicit consent; child sexual abuse material; facial recognition databases built by untargeted scraping of internet or CCTV images; inferring emotions at the workplace or in education institutions (medical or safety reasons excepted); biometric categorisation inferring race, political opinions, union membership, religious or philosophical beliefs, sex life or sexual orientation | DUR | Art. 5(1)(a), (b), (ba), (bb), (e), (f), (g) |
| 3 | High-risk: an Annex III area (biometrics, education, employment and the others in the annex file) | KOŞULLU and a full assessment ([high_risk_systems_annex_iii.md](high_risk_systems_annex_iii.md)); Art. 6(3) can exempt a narrow procedural, improving, pattern-detecting or preparatory system, never one that profiles natural persons | Art. 6(2)-(3) |
| 4 | Transparency: interacts with people; generates synthetic audio, image, video or text; emotion recognition or biometric categorisation; deepfakes | ONAY once the notice or the machine-readable marking is built | Art. 50(1)-(4) |
| 5 | None of the above | ONAY; AI literacy measures for staff and others operating it for the company | Art. 4 (amended 2026) |
| GPAI | Built on a third-party general-purpose model | Ask the model provider for the information and documentation it must give downstream providers; the user is not a GPAI provider unless he places a general-purpose model on the market ([gpai_obligations.md](gpai_obligations.md)) | Art. 53(1)(b) |

Unclear facts mean KOŞULLU until answered, never ONAY. A use that crosses markets gets the strictest result.

## 3. Portfolio hot spots (in addition to the list in SKILL.md)

- RetailAI camera analytics: inferring emotions of kitchen or counter staff is a workplace use (Art. 5(1)(f)). For emotion recognition or biometric categorisation of customers, the restaurant as deployer must inform them (Art. 50(3)), so RetailAI supplies the notice and signage text; it is biometric data under the GDPR when it identifies people (GDPR Art. 4(14), 9(1)) and needs the Annex III check. Never build a face database from CCTV (Art. 5(1)(e)).
- EdgeGuard: only an exclusively military, defence or national security use is outside the Act; a civilian or dual-use version is in scope.
- KidMove and MathHop: no design that exploits children's age-related vulnerabilities (Art. 5(1)(b)); a classroom version must not infer emotions (Art. 5(1)(f)); scoring learning outcomes points to Annex III education.
- DermSense and LumenCare: disclose the AI in chat (Art. 50(1)); AI-generated before and after images need machine-readable marking (Art. 50(2)) and a claims check in `z2o-uyum:reklam-iddialari`.
- White label: when a customer sells the user's high-risk system under its own brand, Art. 25(1)(a) makes the customer the provider unless the contract allocates the obligations otherwise; write the allocation into the contract.

## 4. Decision

| Result | Meaning | Next |
|---|---|---|
| ONAY | Minimal risk, or the transparency duties are built | Record (Section 6) and a review date |
| KOŞULLU | High-risk, unclear facts, or conditions needed | Conditions table: requirement, owner, date. Personal data involved: PIA in `z2o-uyum:kvkk-gdpr` (file pia-kisayol.md) in parallel; one does not replace the other |
| DUR | Prohibited practice or no lawful way to run it | Say so plainly; offer a narrower version only if one truly works |

Edge cases: a pilot on real people is triaged like a launch (real-world testing is not excluded, Art. 2(8)); "internal only" use on staff is often the higher risk; a vendor's assurance does not replace this triage; a system already live gets the same triage plus a note that it ran without one.

## 5. AI vendor review

Read the main agreement, the AI addendum, the DPA and the usage policy together; a usage policy alone only says what the user may not do. Data terms (training on customer data, retention, sub-processors, flow-down) are in `z2o-uyum:kvkk-gdpr`, file dpa-inceleme.md.

| Term | Look for | KIRMIZI if |
|---|---|---|
| Model changes | Notice before material changes, version pinning, a deprecation period | Silent model swaps under a live customer product |
| Outputs and IP | Outputs belong to the user's company or its customer; no licence back to the vendor; IP indemnity for outputs | The vendor claims rights in outputs |
| Liability | A cap that covers AI errors in a customer-facing use | All output liability disclaimed while the user's own contract promises results |
| Incident notice | Notice of outages, security incidents and systematic errors | None |
| Use restrictions | Usage policy against the user's use and roadmap (biometrics, children, health, automated decisions, resale) | The product's core use is restricted |
| Accuracy claims | Evaluation on data like the user's: metric, dataset, conditions, date, known failure modes | Only marketing benchmarks that the user would repeat to customers |
| Oversight support | Logs, confidence scores, ways to review and override outputs | No logs for a high-risk use |
| GPAI documentation | Model documentation for downstream providers | Refused |
| Exit | Export and deletion at termination; time to switch models | Lock-in with no deletion |

## 6. One-page record (Kayıt)

| Alan | İçerik |
|---|---|
| Kullanım ve ürün | What the AI does, in plain words; company and product |
| Rol (AB) | Provider, deployer, or out of scope, with the reason |
| AB bağlantısı | Art. 2(1)(a), (b), (c), or none |
| Sınıf ve dayanak | Prohibited, high-risk, transparency or minimal; article and annex |
| Kişisel veri | Yes or no; PIA reference |
| Model ve tedarikçi | Each layer of the stack and its region |
| Tedarikçi bulguları | KIRMIZI and SARI terms with the requested change |
| Karar | ONAY, KOŞULLU or DUR |
| Koşullar | Requirement, owner, date |
| Gözden geçirme | Date or trigger: new market, new model, new data, new customer group |
| Doğrulanmadı | Open legal points |

Keep it to one page and log the decision with `z2o-core:memory-graph-kayit`.

## Doğrulanmadı

- Türkiye: no AI-specific statute or binding KVKK rule on AI was opened; check current Turkish rules before a Turkish launch.
- The application date of the new prohibitions in Art. 5(1)(ba) and (bb), and the omnibus changes to Articles 50 and 53 (the Commission pages still show the 2024 text).
- Annex III point numbers and the high-risk dates: use the annex file and the omnibus note in SKILL.md.
