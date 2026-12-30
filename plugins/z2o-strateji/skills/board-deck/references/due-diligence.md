<!-- adapted from https://github.com/Founders-Edge/toolkit @ main (f1b8711) plugins/foundersedge-toolkit/skills/diligence-review/SKILL.md (MIT) -->
<!-- adapted from https://github.com/anthropics/claude-for-legal @ main (4a6c651) corporate-legal/skills/diligence-issue-extraction/SKILL.md (Apache-2.0) -->
<!-- adapted from https://github.com/anthropics/claude-for-legal @ main (4a6c651) corporate-legal/skills/tabular-review/SKILL.md (Apache-2.0) -->
<!-- adapted from https://github.com/anthropics/claude-for-legal @ main (4a6c651) corporate-legal/skills/tabular-review/references/ma-diligence-columns.md (Apache-2.0) -->

# Due diligence (durum tespiti)

Two uses: the user's own review of the data room before investors see it (read it the way the investor's counsel will), and logging answers while an investor runs its due diligence. Every gap found here is a question an investor will ask later. This is not legal or tax advice: contracts go to `z2o-uyum:sozlesme-hukuk`, KVKK to `z2o-uyum:kvkk-gdpr`, the AI Act to `z2o-uyum:eu-ai-act`, cap table and dilution math to `z2o-strateji:financial-model`; legal conclusions come from the company's avukat, tax conclusions from the mali müşavir.

## How to run

1. Map the data room ([data-room.md](data-room.md) folder numbers) to the areas below; a question with no document is already a finding.
2. Read each document; capture type, date, parties, amounts and the clause that answers the question, quoted with its article or page.
3. Cross-check claims against documents: deck and KPI table against mali tablolar and invoices, headcount against SGK totals, cap table against pay defteri and TTSG, grant amounts against contracts. A mismatch is at least `İşaretli`.
4. Source priority: signed documents and registry records, then the accounting records, then the user's written answers, then meeting notes.
5. Large rooms: work folder by folder and record coverage (N of M documents read); never conclude from a partial read.
6. Report a numbered list of findings by severity, each missing document phrased as an ask, then the answer log.

## Durum values (question bank and answer log)

| Durum | Meaning |
|---|---|
| Tamam | Evidence present and consistent |
| Eksik | No document, or it does not answer the question; write the ask ("Son 3 ayın mizanını ekleyin") |
| İşaretli | Evidence present but shows a problem or an inconsistency: fix or disclose |
| Belirsiz | Read, but the answer needs the avukat's or the mali müşavir's view |
| Kapsam dışı | Does not apply; one line on why |

## Question bank

| No | Alan | Soru | Kanıt (klasör) |
|---|---|---|---|
| KUR-1 | Kurumsal | Does the current esas sözleşme match the last TTSG ilanı, and is every tadil registered and announced? | 01 |
| KUR-2 | Kurumsal | Do registry records show the current yönetim kurulu, temsil yetkisi and address, and do contract signatories match the imza sirküleri? | 01, 10 |
| KUR-3 | Kurumsal | Is there a signed YK kararı for each major act: capital increases, share transfers, option grants, loans, large contracts? | 03 |
| KUR-4 | Kurumsal | Was a genel kurul held and minuted for every financial year, with hazır bulunanlar listesi and registration where needed? | 03, 01 |
| KUR-5 | Kurumsal | Are the three corporate books kept, with the notary certifications for paper books (TTK m.64, see data-room.md)? | 02, 03 |
| KUR-6 | Kurumsal | What links the company to the founder's other companies (staff, IP, office, customers, payments), and is each link written and priced? | 01, 10, 11 |
| PAY-1 | Cap table | Does the cap table reconcile share by share with the pay defteri and the TTSG capital announcements? | 02 |
| PAY-2 | Cap table | Is every transfer documented: devir sözleşmesi, board approval where the esas sözleşme requires it, pay defteri entry? | 02, 03 |
| PAY-3 | Cap table | Is there proof that capital was paid in at founding and at each increase? | 02, 05 |
| PAY-4 | Cap table | What can dilute: earlier investment agreements, convertible loans, advisor promises, side letters, share promises made orally or by e-mail? | 02, 04 |
| PAY-5 | Cap table | Which rights do current shareholders hold (pay grupları and imtiyazlar, preemption, veto, tag and drag, liquidation preference), and do they clash with the new round? | 01, 02 |
| FIN-1 | Finansal | Do the monthly mizan and income statements for the last 24 months reconcile with bank statements and with the deck and KPI numbers? | 05, 15 |
| FIN-2 | Finansal | What are the actual net burn over the last 3 to 6 months and the runway before and after the round? | 05 |
| FIN-3 | Finansal | Is revenue split into recurring, one-off, pilot and hardware, with grant income kept outside revenue? | 05, 08 |
| FIN-4 | Finansal | Which debts exist: bank loans, ortaklar cari hesabı, leases, founders' personal guarantees? | 05 |
| FIN-5 | Finansal | Who keeps the books (SMMM or YMM), are the statements audited or reviewed, and do they match the tax returns? | 05, 06 |
| VER-1 | Vergi ve SGK | Are the vergi borcu yoktur and SGK borcu yoktur yazıları current, or is every debt and yapılandırma listed? | 06 |
| VER-2 | Vergi ve SGK | Were all beyannameler filed and paid on time; any penalties, vergi incelemesi or uzlaşma? | 06 |
| VER-3 | Vergi ve SGK | Are Teknokent incentives applied only to approved projects and reported staff, and what is repaid if a condition fails? | 06, 07 |
| VER-4 | Vergi ve SGK | Do long-term freelancers work like employees (fixed hours, one client, company tools)? Reclassification is for the avukat. | 11 |
| VER-5 | Vergi ve SGK | How are pay opsiyonu payouts taxed and reported, and who withholds? Ask the mali müşavir. | 04 |
| HUK-1 | Hukuk ve sözleşmeler | Per material contract: term and renewal, termination and notice, kontrol değişikliği, devir, münhasırlık or rekabet yasağı, MFN, liability cap, cezai şart, governing law and forum? | 10 |
| HUK-2 | Hukuk ve sözleşmeler | Does any contract need consent, give a termination right or require notice when a new shareholder enters or control changes? | 10, 08 |
| HUK-3 | Hukuk ve sözleşmeler | Any davalar, icra takipleri, ihtarnameler, idari para cezaları or threatened claims? | 14 |
| HUK-4 | Hukuk ve sözleşmeler | Which licences, permits or conformity documents do the products need (devices, cameras, children's apps), and are they in place? | 13, 10 |
| FM-1 | Fikri mülkiyet | Does the company own all code, models, datasets, designs and brands: written assignments from founders (pre-incorporation work included), freelancers and agencies, IP clauses in employment contracts? | 09, 11 |
| FM-2 | Fikri mülkiyet | Are TÜRKPATENT files in the company's name with status, fees and oppositions tracked; does the deck call an application a patent? | 09, 15 |
| FM-3 | Fikri mülkiyet | Do open source, third-party model and dataset licences allow commercial use the way the products are sold and shipped? | 09, 13 |
| FM-4 | Fikri mülkiyet | Do grant terms (TÜBİTAK, KOSGEB, EU) or university links (Teknokent, academic advisors) affect ownership or use of results? | 08, 09 |
| FM-5 | Fikri mülkiyet | Are domains, repositories, app store and cloud accounts held by the company, not by individuals? | 09 |
| EKP-1 | Ekip ve pay opsiyonu | Who are the key people, how is each founder's time split with other companies, and does every staff member have a written contract matching SGK records? | 11, 06 |
| EKP-2 | Ekip ve pay opsiyonu | Do the pay opsiyonu sözleşmeleri give shares or an economic share of sale proceeds and dividends; how is the payout computed at exit, who pays it, and where is it in the model? | 04, 05 |
| EKP-3 | Ekip ve pay opsiyonu | Do signed agreements match the template; what are cliff, vesting, leaver terms, survival after departure, confidentiality, non-compete and IP clauses? | 04 |
| EKP-4 | Ekip ve pay opsiyonu | Has anyone been promised equity, options or bonuses outside a signed agreement? | 04, 11 |
| EKP-5 | Ekip ve pay opsiyonu | Any disputes with former staff; are severance liabilities known? | 14, 05 |
| TEK-1 | Teknoloji ve AI | What is the architecture, which third-party services does it depend on (cloud, AI APIs, hardware), and what is the cost per unit served? | 13 |
| TEK-2 | Teknoloji ve AI | Per AI model: own or third-party, training data source and rights, evaluation method and results on a described test set, known failure modes? | 13, 09 |
| TEK-3 | Teknoloji ve AI | Can every product claim in the deck (accuracy, speed, savings) be reproduced in a demo or a test report? | 13, 15 |
| TEK-4 | Teknoloji ve AI | Access control, secrets, backups, incidents; ISO 27001 or SOC 2 status (`z2o-uyum:iso27001`, `z2o-uyum:soc2`)? | 12, 13 |
| VRI-1 | Veri ve KVKK | VERBİS record or exemption basis, personal data inventory, saklama ve imha politikası? | 12 |
| VRI-2 | Veri ve KVKK | Aydınlatma and açık rıza texts per product; parental consent flows for the children's apps (KidMove, MathHop)? | 12 |
| VRI-3 | Veri ve KVKK | Camera deployments (RetailAI, VisionCore): who is controller and who processor, signage, retention, on-device processing, faces or other biometric data? | 12, 10 |
| VRI-4 | Veri ve KVKK | Which personal data leaves Türkiye (cloud, AI APIs), under which transfer mechanism, with what records? Breaches, complaints, Kurul decisions; does GDPR apply to EU users? | 12, 14 |
| REG-1 | Regülasyon | AI Act risk class per product: any emotion recognition at work or in education, worker performance monitoring or learner evaluation? Classify with `z2o-uyum:eu-ai-act`. | 13 |
| REG-2 | Regülasyon | Sector rules per product: workplace monitoring, children's apps and app store policies, cosmetic claims, defense or export-controlled customers? | 13, 10 |
| REG-3 | Regülasyon | If a foreign investor joins: which filings follow (ask the avukat), and is sanctions and KYC screening done both ways? | 01 |
| TIC-1 | Ticari | What share of revenue comes from the largest customer and the top five; contract lengths and renewal history? | 10, 05 |
| TIC-2 | Ticari | Pipeline stage definitions, weighted value and conversion history; signed contracts kept apart from LOIs and unpaid pilots? | 15, 10 |
| TIC-3 | Ticari | Pricing and unit economics per product: gross margin, CAC, payback (`z2o-strateji:saas-metrics`)? | 05, 15 |
| TIC-4 | Ticari | Three customer references per product who will take a call; market size method and sources; named competitors and the status quo? | 15 |

## Red flags

Severity: Engelleyici (blocks a term sheet or closing), Yüksek, Orta.

| No | Kırmızı bayrak | Seviye | First step |
|---|---|---|---|
| 1 | Cap table does not match the pay defteri or TTSG | Engelleyici | Rebuild from the registry; correct the books with the avukat |
| 2 | Code, models, patents, domains or accounts owned by a person, a freelancer or a university | Engelleyici | Written assignment before the term sheet |
| 3 | Missing YK or GK decisions for capital increases or transfers; years without a genel kurul | Yüksek | Ask the avukat for the remedy |
| 4 | Unrecorded dilution: oral promises, side letters, option payouts missing from the model | Yüksek | List every promise and model it (`z2o-strateji:financial-model`) |
| 5 | Tax or SGK debt; Teknokent incentives on unapproved projects or staff | Yüksek | Mali müşavir: amount and correction |
| 6 | The round triggers a grant or customer contract clause (notice, consent, repayment) | Yüksek | Read the clause; give notice or get consent before closing |
| 7 | Deck or KPI figures that do not reconcile with documents | Yüksek | Correct the deck, never the documents |
| 8 | Camera, biometric or children's data without notices, consent or a transfer mechanism | Yüksek | `z2o-uyum:kvkk-gdpr` |
| 9 | A product in an AI Act prohibited or high-risk use with no plan | Yüksek | `z2o-uyum:eu-ai-act` |
| 10 | Disputes or fines not disclosed | Yüksek | Disclose with status and exposure |
| 11 | One customer dominates revenue; related-party deals with the founder's other companies on no written terms | Orta | Show the plan and the contracts |

## Preparation sequence

1. Build the room and tracker ([data-room.md](data-room.md)).
2. Run this bank on it; fix registry, books and cap table first, because notary, sicil and TTSG steps take longest.
3. Reconcile model, mali tablolar, KPI table and deck; run `z2o-core:teslim-kontrolu` on anything that goes out.
4. Finish the contract, KVKK and AI Act reviews (routing above).
5. Write a short disclosure note on known issues and their fixes: a disclosed issue costs less trust than a discovered one.
6. Open Level 1, then Level 2 after the term sheet; log every investor question below and answer from documents only.
7. Send the user a weekly status: open questions, oldest first.
8. Before signing: refresh time-sensitive documents, freeze cap table and index, and turn open items into a closing list (item, owner, due date, blocking or not).

## Answer log

One .xlsx per investor; the columns are fixed:

| Soru | Alan | Cevap | Belge | Durum |
|---|---|---|---|---|
| Opsiyon sahiplerine çıkışta ödeme nasıl hesaplanır? | Ekip ve pay opsiyonu | Sözleşmedeki oran net satış bedeline uygulanır; hesap finansal modelde ayrı satırda | 04.01, 05.03 | Tamam |
| Bulut sağlayıcısına yurt dışı aktarımın dayanağı nedir? | Veri ve KVKK | Avukat görüşü bekleniyor | 12.06 | Belirsiz |

- Soru keeps the investor's wording; Alan is one of the eleven areas above; Cevap is short and factual, with no promises and no number that is not in a document; Belge gives data room numbers; Durum uses the values above.
- The same question from two investors gets the same answer, and the Turkish and English answers say the same thing.
- A "we will check" answer stays `Eksik` until the document is in the room.

## Doğrulanmadı

Primary sources could not be opened on 2026-10-01 (mevzuat.gov.tr, kvkk.gov.tr, sanayi.gov.tr), so these stay questions, not stated rules: genel kurul timing and registration, share transfer formalities, rules on employee works and inventions (FSEK, SMK), Teknokent incentive conditions (4691), VERBİS thresholds, filings after a foreign investor joins (4875).
