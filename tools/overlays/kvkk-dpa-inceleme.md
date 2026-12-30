<!-- adapted from https://github.com/anthropics/claude-for-legal @ main (4a6c651) privacy-legal/skills/dpa-review/SKILL.md, privacy-legal/CLAUDE.md, ai-governance-legal/skills/vendor-ai-review/SKILL.md, commercial-legal/skills/vendor-agreement-review/SKILL.md (Apache-2.0) -->

# Veri işleyen sözleşmesi (DPA) incelemesi: KVKK ve GDPR

Use for a veri işleyen sözleşmesi, DPA or data processing addendum, whether a customer sends its own or the user's company reviews a vendor's. GDPR points were checked on EUR-Lex on 2026-10-01 (consolidated Regulation (EU) 2016/679; Commission Decisions (EU) 2021/914 and 2021/915). kvkk.gov.tr could not be opened, so KVKK points are written as practice; the kit's KVKK summary is [kvkk.md](kvkk.md). If `.z2o-cowork/knowledge/hukuk/sozlesme-pozisyonlari.md` has a DPA section, it overrides the defaults here. Not legal advice.

## 1. Direction first

Getting the direction wrong inverts every recommendation; ask when it is not obvious.

| the user's company is | Typical case | Posture |
|---|---|---|
| Veri işleyen (processor) | RetailAI analyses a restaurant chain's camera footage; DermSense processes a brand's customers' skin images; the customer sends its DPA | Defensive: keep room to run the service (sub-processors, audits, breach clock, deletion) |
| Veri sorumlusu (controller) | VentureCo apps using cloud, analytics and AI model APIs | Protective: the vendor must give concrete commitments |
| Both, for different purposes | Customer data also improves the user's general models or benchmarks across customers | A processor that determines purposes and means becomes a controller for that processing (GDPR Art. 28(10)). Name that purpose separately, agree it with the customer and give it its own legal basis, or drop it; avukata |

Labels must match the facts; a counterparty may write "joint controller" or "processor" where the facts say otherwise.

## 2. Which law

- KVKK: Turkish customers, users and staff. In practice the controller stays jointly responsible with its processor for security measures, so Turkish customers ask for a full security annex.
- GDPR: an EU customer, or the user's company offering goods or services to people in the EU or monitoring their behaviour there (Art. 3(2)). In that Art. 3(2) case the user's company must designate an EU representative unless the processing is occasional, involves no large-scale special category data and is unlikely to create risk (Art. 27(1)-(2)).
- Both can apply to one DPA; take the stricter term.

## 3. Sensitive data, before the clause walk

Ask whether the data includes faces or bodies processed to identify people (biometric data: GDPR Art. 4(14), 9(1)), health information (skin conditions, FlowYoga), children's data (KidMove, MathHop; for consent to online services offered directly to a child, GDPR Art. 8(1) sets 16 or a lower national age not below 13), camera monitoring of staff, or customers filmed on premises. If yes: the controller confirms its legal basis for that data in writing, the security annex is specific, onward sharing with AI vendors needs explicit authorisation, and a PIA runs first ([pia-kisayol.md](pia-kisayol.md)). If no, write "özel nitelikli veri yok" so the check is visible.

## 4. Clause checklist (every DPA)

| # | Clause | What must be there | GDPR |
|---|---|---|---|
| 1 | Processing details | Subject matter, duration, nature and purpose, data types, data subject categories, in an annex; never "all data" | Art. 28(3) |
| 2 | Instructions | Documented instructions only, transfers abroad included; processor warns the controller if an instruction infringes data protection law | Art. 28(3)(a) and last subparagraph |
| 3 | Staff confidentiality | Written commitment or statutory duty | Art. 28(3)(b) |
| 4 | Security | Annex with concrete measures: pseudonymisation and encryption, confidentiality, integrity and availability, restore after incidents, regular testing; "appropriate measures" alone is empty | Art. 28(3)(c), 32(1) |
| 5 | Sub-processors | Current list; prior specific or general written authorisation; notice of changes with a right to object; same obligations flowed down; first processor fully liable | Art. 28(2), (4), (3)(d) |
| 6 | Data subject requests | Processor helps the controller answer them | Art. 28(3)(e) |
| 7 | Breach notice | Processor notifies the controller without undue delay after becoming aware; define the clock, a fixed hour cap and the content | Art. 33(2); Decision 2021/915 Clause 9.2 |
| 8 | Other assistance | Security, breach notification, DPIA, prior consultation | Art. 28(3)(f) |
| 9 | End of service | Delete or return at the controller's choice and delete copies unless law requires storage; timeline; backups age out | Art. 28(3)(g) |
| 10 | Audit | Information to show compliance; audits and inspections by the controller or its auditor; reports first, on-site with notice | Art. 28(3)(h) |
| 11 | Transfers abroad | One mechanism per data flow (Section 6) | Chapter V |
| 12 | Form and liability | Written, electronic form allowed; DPA liability under the main contract's cap or a stated separate cap | Art. 28(9) |

The Commission's Article 28 clauses (Decision (EU) 2021/915) fulfil Art. 28(3) and (4); an EU customer may send them with the sub-processor notice period left blank: fill it in.

## 5. the user's company as processor (customer's DPA)

| Customer asks | Risk | Default | Fallback |
|---|---|---|---|
| Veto on each new sub-processor | Cannot change cloud or AI vendor | General authorisation, 30 days' notice, right to object, termination as the remedy | 15 days' notice |
| On-site audit at short notice | Unworkable for a small team | Report-based once a year (ISO 27001 certificate, SOC 2 report, questionnaire) | One on-site audit a year, 30 days' notice, at the customer's cost |
| Breach notice within hours of a suspicion | Notice before facts exist | 48 hours from confirmed awareness, then updates | 24 hours for special category data |
| Uncapped liability for data | Existential | Inside the main contract's cap | A separate, higher cap for data breaches |
| Deletion within days, backups included | Not technically possible | 30 days; backups expire on rotation; confirmation by e-mail | Shorter for production systems only |
| Data only in Türkiye | Cloud or model APIs abroad | List the real regions; on-device or edge processing where the product allows | Raw images stay in Türkiye, derived metrics may leave |
| No AI training at all | Blocks the service when training is the work | Training allowed for the customer's own project | Cross-customer use only with explicit agreement (Section 1) |
| Open-ended instructions | Unlimited extra work | "Instructions documented in the Agreement or agreed in writing" | Extra instructions paid as change requests |

## 6. the user's company as controller (vendor's DPA) and transfers

| Gap | Ask |
|---|---|
| No sub-processor list | Current list, notice of changes, right to object |
| "Industry-standard security" | A security annex, or an ISO 27001 certificate or SOC 2 report |
| No breach timeline | A fixed number of hours from awareness (24 to 48) |
| No audit right | At least a recent independent audit report |
| Purposes such as "service improvement", "analytics", "product development" | Strike; processing only to provide the service |
| No deletion commitment | Timeline and written confirmation |
| No transfer mechanism | One per flow (below); a real transfer with no mechanism is KIRMIZI |

Transfers. EU personal data going to Türkiye needs a GDPR Chapter V mechanism; Türkiye is not on the Commission's adequacy list (checked 2026-10-01). The 2021 SCCs (Decision (EU) 2021/914, modules controller to controller, controller to processor, processor to processor, processor to controller) provide appropriate safeguards under Art. 46(1) and (2)(c), but only where the importer's processing is outside the GDPR (recital 7): if the user's company is itself under the GDPR through Art. 3(2), ask counsel which instrument fits. Turkish personal data leaving Türkiye (cloud, AI APIs) needs a KVKK transfer mechanism, in practice the Board's standard contract and its notification to the Authority.

## 7. AI vendors

Map the stack before reading terms: the app or SaaS, the cloud AI service or gateway, the model provider, any vector store or retrieval service, logging and analytics. Each layer is a sub-processor and usually a transfer.

| Check | Look for | KIRMIZI if |
|---|---|---|
| Training on customer data | Written no-training commitment covering inputs, outputs, files, embeddings and feedback, in the contract, not a blog post | Training on by default, or an opt-out only in a settings page |
| Retention and logs | Retention for prompts, outputs and abuse-monitoring logs; zero-retention option | Unlimited or not stated |
| Vendor staff access | When vendor staff may read inputs (abuse review, quality) | Human quality review of special category or children's data |
| Model providers as sub-processors | Every upstream provider listed with its region | An upstream provider missing from the list |
| Flow-down | Upstream providers bound by terms no less protective | Absent: insert the clause below |
| Restricted data | Usage policy bans on biometric, health or children's data | the user's use case is on the banned list |

- Flow-down, TR: "Sağlayıcı, Hizmetlerin sunumunda kullandığı üçüncü taraf model sağlayıcıları, altyapı sağlayıcıları ve alt işleyenlerin; Müşteri Verileri, yapay zeka eğitimi, veri saklama ve gizlilik bakımından bu Sözleşme'dekinden daha az koruyucu olmayan yükümlülüklerle bağlı olmasını sağlar ve bunların sebep olduğu ihlallerden sorumludur."
- Flow-down, EN: "Provider shall ensure that any third-party model providers, infrastructure providers or sub-processors used to deliver the Services are bound by obligations regarding Customer Data, AI training, data retention and confidentiality no less protective than those in this Agreement, and shall be responsible for any breach caused by them."
- No training, TR: "Sağlayıcı ve alt işleyenleri, Müşteri Verilerini (girdiler, çıktılar, dosyalar ve geri bildirimler dahil) herhangi bir yapay zeka modelini eğitmek, ince ayar yapmak veya iyileştirmek için kullanmaz." EN: "Provider and its sub-processors shall not use Customer Data, including inputs, outputs, files and feedback, to train, fine-tune or otherwise improve any AI model."
- Model changes, output ownership, liability for outputs and accuracy claims: `z2o-uyum:eu-ai-act`, file kullanim-triyaji.md.

## 8. Notice consistency and output

The DPA cannot promise what the aydınlatma metni, gizlilik politikası, açık rıza texts or app store privacy labels do not cover: purposes, recipient groups, transfers abroad, retention (the items GDPR Art. 13(1)(c), (e), (f) and 13(2)(a) require in a notice). Flag every mismatch; one side changes before signing.

1. Bottom line in two sentences: can it be signed, what must change.
2. Direction, law, sensitive data result, earlier reviews with this counterparty.
3. Numbered table: Madde, Durum (var, eksik, sorunlu), Risk (YEŞİL, SARI, KIRMIZI), Öneri (smallest redline), Gerekçe; then "Kabul etmezlerse" with the fallback or "avukata".
4. Always KIRMIZI: a real transfer with no mechanism; a vendor training on the user's customers' data; uncapped data liability for the user's company as processor; no breach notice clock.
5. Counterparty-facing text carries no internal labels; run `z2o-core:teslim-kontrolu`; never send.

## Doğrulanmadı

kvkk.gov.tr and mevzuat.gov.tr could not be opened on 2026-10-01:
- KVKK definitions of veri sorumlusu and veri işleyen, the controller's joint responsibility for security measures and the confidentiality duty that survives (KVKK m.12 as reported).
- Breach notification to the Board and the 72-hour expectation (Board decision 2019/10 as reported).
- Transfer abroad after Law 7499: adequacy, standard contract modules, notification to the Authority within five business days.
- Whether KVKK or Board guidance prescribes minimum content for a processor contract; the kit uses the GDPR Art. 28 list as the floor.
