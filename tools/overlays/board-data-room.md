<!-- adapted from https://github.com/Founders-Edge/toolkit @ main (f1b8711) plugins/foundersedge-toolkit/skills/dataroom-prep/SKILL.md (MIT) -->
<!-- adapted from https://github.com/anthropics/claude-for-legal @ main (4a6c651) corporate-legal/skills/diligence-issue-extraction/SKILL.md (Apache-2.0) -->
<!-- adapted from https://github.com/anthropics/claude-for-legal @ main (4a6c651) corporate-legal/skills/entity-compliance/SKILL.md (Apache-2.0) -->

# Data room (veri odası) for a Turkish A.Ş.

Builds an investor data room for VentureCo Wellness Teknoloji Ticaret A.Ş. or RetailAI Teknoloji San. Tic. A.Ş.: folder index, what goes in each folder, access levels, redaction and a status tracker. Build it before the first investor meeting, then test it the way an investor would with [due-diligence.md](due-diligence.md). One data room per company: never mix the two companies' documents or numbers.

This is document preparation, not legal advice. Contract questions go to `z2o-uyum:sozlesme-hukuk`, KVKK to `z2o-uyum:kvkk-gdpr`, the cap table and dilution math to `z2o-strateji:financial-model`.

## Workflow

1. Ask the user, in one grouped single-select prompt, only for what is missing: company, round and instrument, investor type (Turkish angel or VC, foreign VC, strategic), language (TR, EN or both), where the room lives (a Google Drive folder or the investor's VDR).
2. Create the folders below and the `00_Oku_Beni` index.
3. Inventory what exists and file it. Never create or reconstruct a document to fill a gap.
4. Fill the tracker: every missing item is a row with Durum `Eksik` and a note on how to get it.
5. Set access levels and redact (sections below).
6. Run [due-diligence.md](due-diligence.md) on the room and fix what it finds before opening Level 2.

## Folder index

| No | Klasör | A Turkish investor expects | A foreign VC also asks for |
|---|---|---|---|
| 00 | `00_Oku_Beni` | Bilingual index (naming rules below), contact person, last update date | Same, in English |
| 01 | `01_Kurumsal_Sicil` | Current registry record (sicil tasdiknamesi or faaliyet belgesi), imza sirküleri, vergi levhası, oda kayıt belgesi, the kuruluş ilanı and every later TTSG ilanı, esas sözleşme with every tadil plus the current consolidated text, a group chart (ortaklık yapısı, iştirakler, the founder's other companies) | English translations of the esas sözleşme and registry record, an ultimate beneficial owner chart, the KYC package their compliance team asks for |
| 02 | `02_Ortaklik_Pay` | Pay defteri (all written pages and the açılış onayı page), cap table as .xlsx (holder, pay grubu, pay adedi, nominal değer, paid-in amount, %, fully diluted %), pay devir sözleşmeleri with the related YK kararları, sermaye artırımı documents (decisions, TTSG ilanı, payment receipts), pay sahipleri sözleşmesi, earlier investment agreements and side letters | A fully diluted table in English with share classes and every right earlier investors hold (preemption, veto, liquidation preference, anti-dilution) |
| 03 | `03_YK_GK` | Yönetim kurulu karar defteri (all pages with the notary certifications for a paper book), genel kurul toplantı ve müzakere defteri, every genel kurul tutanağı with its hazır bulunanlar listesi, iç yönerge and signature authorities | English summary of key resolutions (capital, transfers, options, financing) |
| 04 | `04_Pay_Opsiyonu` | Master template, every signed pay opsiyonu sözleşmesi with its versions, a holder table: oran, type (shares, or an economic share of sale proceeds and dividends), start date, cliff and vesting, leaver terms, payout trigger, any related board decision | English term summary and how payouts work at an exit |
| 05 | `05_Finans` | Annual financial statements for the last 3 years (or since founding), current-year monthly mizan and income statement as .xlsx, bank statements for the last 6 to 12 months, financial model (.xlsx), loans and guarantees (including founders' personal guarantees), budget against actual, use of funds | Figures in USD or EUR with the FX method stated, monthly management accounts, reviewed or audited statements if requested |
| 06 | `06_Vergi_SGK` | KDV, muhtasar ve prim hizmet and kurumlar vergisi beyannameleri with tahakkuk fişleri, current vergi borcu yoktur and SGK borcu yoktur yazıları, SGK işyeri tescil belgesi, monthly headcount and premium totals, any vergi incelemesi or uzlaşma file | English summary of the tax position and incentives |
| 07 | `07_Teknokent_ArGe` | Teknokent (ODTÜ Teknokent) yer tahsis or kira sözleşmesi, acceptance letter, approved project list with approval letters, periodic reports to the yönetici şirket, incentive and exemption calculations from the mali müşavir, staff lists per project | Incentive summary with conditions, end dates and what is lost if a condition fails |
| 08 | `08_Hibe_Destek` | TÜBİTAK (1501, 1507, 1707, 1711 or other) and KOSGEB contracts and commitments, approval letters, budgets, interim and final reports, expense approvals, repayment correspondence; EU grant agreements if any | Summary of duties a new shareholder triggers, repayment exposure, rights to project results |
| 09 | `09_Fikri_Mulkiyet` | TÜRKPATENT files (patent, faydalı model, marka, tasarım) with numbers, owner and status, fee and opposition calendar, domain list, software and model inventory with repositories, open source licence list, dataset sources and licences, IP assignment documents from founders, staff, freelancers and agencies | English IP schedule; proof that every repository, domain and cloud account is held by the company |
| 10 | `10_Sozlesmeler` | Customer contracts (largest first), pilots, LOIs, supplier contracts (cloud, hardware, AI APIs), partner contracts, NDA list, and a summary table: karşı taraf, tür, süre and yenileme, fesih and ihbar, kontrol değişikliği, devir, münhasırlık or rekabet yasağı, MFN, sorumluluk sınırı, cezai şart, uygulanacak hukuk and yetki | The summary table in English |
| 11 | `11_Ekip` | Org chart, personnel list, iş sözleşmeleri, consultant and freelancer contracts, confidentiality and non-compete terms, founder CVs, three references per founder | Key-person list and the time each founder gives to other companies |
| 12 | `12_KVKK_Guvenlik` | VERBİS record or the basis for exemption, personal data inventory, aydınlatma metinleri, açık rıza metinleri, veri işleyen sözleşmeleri, cross-border transfer documents, breach procedure, saklama ve imha politikası, security policies, ISO 27001 or SOC 2 status | GDPR position for EU users and customers, data processing agreement templates |
| 13 | `13_Urun_Teknoloji` | Product overview, demo video, architecture diagram, AI model documentation (model, training data, evaluation method and results), uptime and incident log, roadmap | An EU AI Act classification note per product (`z2o-uyum:eu-ai-act`), any export-control or defense-related exposure |
| 14 | `14_Uyusmazlik` | Davalar, icra takipleri, ihtarnameler, idari para cezaları, or a signed statement that there are none | English summary |
| 15 | `15_Pazar_Traction` | Deck as a PDF file (not a link), KPI table with definitions ([yatirimci-guncellemesi.md](yatirimci-guncellemesi.md)), pipeline as .xlsx, market sizing, customer references, investor updates already sent | English deck and KPI table |

## Format rules

- Cap table, financials, model, pipeline and tracker go in as .xlsx with live formulas, never as prose; a narrative summary may sit next to them.
- Books: scan every written page, notary pages included. Under TTK m.64/4 the pay defteri, yönetim kurulu karar defteri and genel kurul toplantı ve müzakere defteri are ticari defterler. For books kept on paper, m.64/3 requires a notary açılış onayı at founding and before use, and a yearly kapanış onayı of the yönetim kurulu karar defteri by the end of the first month of the following fiscal period; books kept electronically need neither (m.64/3 as amended by Law 7099, 2018). Checked 2026-10-01 on the Ministry of Trade consolidated text: https://ticaret.gov.tr/data/5d40257a13b8762a64e903a0/17d7c7108dae78d14a3f220b519f98f6.pdf
- TTSG ilanları come from https://www.ticaretsicil.gov.tr (announcements since 1957, free membership or e-Devlet login; checked 2026-10-01).
- Searchable PDFs (OCR), one document per file, no zip files, no links in place of files.
- Time-sensitive documents (registry record, borcu yoktur yazıları, bank balances) are refreshed shortly before signing; each carries its issue date.

## Access levels and staged disclosure

| Seviye | When | Who | Content |
|---|---|---|---|
| 0 Tanıtım | First contact, no NDA | Any investor | Teaser and deck PDF; no customer names without consent |
| 1 NDA sonrası | After an NDA, first meetings | Partners and analysts | Corporate summary, cap table in percentages, KPI table with definitions, financial summary, demo, team |
| 2 Due diligence | After a term sheet or a lead's written intent to proceed | The investor team, its counsel and auditors | Folders 01 to 15 in redacted form, full financials, contract summaries |
| 3 Kısıtlı | Shortly before signing | Named individuals only | Unredacted personal data needed for KYC, full contract texts where the counterparty clause allows, individual salaries, supervised code review (screen share, no copies) |

- Have the NDA reviewed before Level 1 (`z2o-uyum:sozlesme-hukuk`).
- Grant access per investor and per level: view-only, downloads off at Level 3, watermark with the investor's name, an expiry date, access log on; revoke the day talks end.
- A strategic investor that is a customer or competitor never sees other customers' names, prices or terms: give aggregates.
- Share a customer contract only if its confidentiality clause allows disclosure to investors and advisers; otherwise share a summary without the counterparty's name, or ask the counterparty.
- Source code, model weights and training datasets stay out of the room.
- Keep a sharing log (Belge, Seviye, kime, tarih) next to the tracker.

## Redaction of personal data

| Document | Redact | Keep |
|---|---|---|
| Personnel list, iş sözleşmeleri, bordro | TCKN, home address, phone, IBAN, health and family data, individual pay until Level 3 | Role, start date, employment type, total payroll cost |
| Pay defteri, cap table | TCKN and home addresses of individual shareholders at Level 2 | Names, share counts, percentages |
| Contracts | Signatories' personal data, bank details | Party names and commercial terms, if confidentiality allows |
| Pay opsiyonu sözleşmeleri | Holder identity and bank details at Level 2 | Template, rates, conditions |
| SGK records | Person-level lines | Headcount and premium totals |
| Product data (end users, camera footage, children's data) | Never in the room | Aggregated metrics; anonymized samples only after a `z2o-uyum:kvkk-gdpr` check |

Redact by removing the text (burned in), not by drawing boxes over selectable text. Strip metadata, comments, tracked changes and hidden sheets; test with search and copy-paste; keep unredacted originals outside the room. Whether sharing personal data with an investor needs a notice or another basis is a `z2o-uyum:kvkk-gdpr` question.

## Status tracker

Keep it as .xlsx next to the index, one row per document, sorted by folder. Rows with Durum `Eksik` are the gather-list: work them in lead-time order, registry and book corrections first (notary, sicil müdürlüğü and TTSG steps take longest), then financials, then the rest.

| Belge | Klasör | Sorumlu | Durum | Not |
|---|---|---|---|---|
| Pay defteri, all written pages | 02 | the user | Hazırlanıyor | Include the açılış onayı page; reconcile with the cap table |
| Current consolidated esas sözleşme | 01 | Mali müşavir | Hazır | Checked against the last TTSG ilanı |
| Customer contract summary table | 10 | the user | Eksik | Confidentiality clauses checked with `z2o-uyum:sozlesme-hukuk` |
| SGK borcu yoktur yazısı | 06 | Mali müşavir | Güncellenecek | Refresh before signing |
| Personal data inventory | 12 | the user | Eksik | Build with `z2o-uyum:kvkk-gdpr` |

Durum values: `Hazır`, `Hazırlanıyor`, `Eksik`, `Güncellenecek`, `Kısıtlı` (Level 3 only). Sorumlu is a named person or role (the user, mali müşavir, avukat, Teknokent yönetici şirket), never "ekip".

## Naming rules

- Folders: a two-digit number and an ASCII name (`02_Ortaklik_Pay`). Keep ç, ğ, ı, ö, ş and ü out of folder and file names so zip exports and other operating systems keep them intact.
- Files: folder number, item number, name, document date: `03.04_YK-karari-sermaye-artirimi_2025-06-12.pdf`. The date is the document's date, not the upload date.
- Living files add a version (`02.02_Cap-table_2026-09-30_v3.xlsx`); translations add `_EN`, redacted copies add `_maskeli`.
- `00_Oku_Beni` (.xlsx or PDF) lists every file with No, Belge (TR), Document (EN), Tarih, Seviye, Durum.
- Numbers are never reused or reordered once the room is open: a withdrawn file keeps its row with a note, and an old version moves to `_arsiv`.
- At signing, freeze the index and archive a copy; investment agreements often refer to what was disclosed in the room.

## Doğrulanmadı

mevzuat.gov.tr, kvkk.gov.tr and sanayi.gov.tr could not be opened on 2026-10-01, so these appear only as documents investors ask for, not as legal requirements: VERBİS duty and thresholds, Teknokent (4691) incentive conditions and end dates, grant contract terms on ownership changes, filings after a foreign investor joins. Reconfirm TTK m.64 on mevzuat.gov.tr before quoting it to an investor.
