---
name: eu-ai-act
description: "EU AI Act & ISO 42001 readiness: risk tiering, prohibited practices, transparency, vendor triage. TR: AB Yapay Zeka Yasası, AI Act."
license: MIT
metadata:
  source: "https://github.com/alirezarezvani/claude-skills @ v2.14.20 (40b19f3) ra-qm-team/skills/eu-ai-act-specialist"
  kit: z2o-cowork-kit
---

# EU AI Act Compliance Specialist

**Context first (the user's portfolio):** identify the product or company, read `.z2o-cowork/project-routing.md`, then the matching `.z2o-cowork/memory/entities/<entity>.md` and, if it exists, `.z2o-cowork/knowledge/urun-pazarlama/<entity>.md` (positioning, ICP, voice; the entity file wins on conflicts). For customer-facing text apply the voice with `z2o-core:marka-sesi`. Use what these files already say and ask only for what is missing. In Cowork the folder lives on the user's computer (`.z2o-cowork`); if it is not connected, say so once and work from what the user provides.

## Which file to read

Load only what the request needs:

- An ISO 42001 AI management system gap analysis and risk register: [references/iso42001.md](references/iso42001.md)
- Triaging an AI use case or an AI vendor's terms, with a one-page record: [references/kullanim-triyaji.md](references/kullanim-triyaji.md)


Article-cited operational skill for Regulation (EU) 2024/1689. **Three decisions, no executive AI strategy:**

1. **What tier is this AI system?**: prohibited (Article 5) / high-risk (Article 6 + Annex III) / limited-risk transparency (Article 50) / minimal-risk
2. **For high-risk systems, what's the conformity assessment route + documentation pack?**: Article 43 Module A vs Module H + Annex IV technical documentation
3. **Per organizational role, what are the obligations?**: provider / deployer / importer / distributor / authorized representative matrix per Article 16, 22, 25, 26

This skill is **NOT chief-ai-officer-advisor**. CAIO decides whether to ship the AI feature at all and accepts business risk. This skill operates the conformity work that turns "we'll ship it" into Article-compliant artefacts.

This skill is **NOT a legal substitute**. The Act is binding regulation. For novel cases (Is this a GPAI model? Does Article 6(2) carve-out apply? Is fine-tuning a foundation model "substantial modification"?), engage qualified outside counsel. The skill cites Articles + Annexes and uses Commission/EDPB published interpretation but does not provide binding legal opinion.

This skill is **NOT GDPR**. Many AI systems also trigger GDPR (training data, output processing). See `ra-qm-team/skills/gdpr-dsgvo-expert/` for DPIA + lawful basis work. The Acts interact (Recital 10, Article 10 for high-risk training data).

## Keywords

EU AI Act, EU AI Regulation, Regulation 2024/1689, AI Act, AI regulation Europe, high-risk AI, prohibited AI, Article 5 AI Act, Article 6 AI Act, Article 9 AI Act, Article 50 AI Act, Annex III, Annex IV, conformity assessment, CE marking AI, notified body AI, Module A, Module H, technical documentation AI, post-market monitoring AI, fundamental rights impact assessment, FRIA, GPAI, general-purpose AI model, systemic risk GPAI, AI Office, ENISA AI, EDPB AI, AI Act timeline, AI Act penalties, EU AI Act provider, EU AI Act deployer, EU AI Act importer, EU AI Act distributor, EU AI Act fines, AI literacy

## Quick Start

```bash
# Decision A: Classify an AI system per the Act
python3 <skill-dir>/scripts/ai_system_risk_classifier.py                       # embedded 5-system sample
python3 <skill-dir>/scripts/ai_system_risk_classifier.py path/to/systems.json

# Decision B: Conformity assessment plan for a high-risk system
python3 <skill-dir>/scripts/conformity_assessment_planner.py                   # embedded high-risk sample
python3 <skill-dir>/scripts/conformity_assessment_planner.py path/to/system.json

# Decision C: Obligation tracker per organizational role
python3 <skill-dir>/scripts/ai_act_obligation_tracker.py                       # embedded sample (provider + deployer)
python3 <skill-dir>/scripts/ai_act_obligation_tracker.py path/to/roles.json
```

## Key Questions (ask these first)

- **Does this AI system fall under Article 5 (prohibited practices)?** Social scoring, emotion recognition in workplace/education, manipulative subliminal techniques, real-time remote biometric identification in public: any of these are flat-out prohibited.
- **Does it fall under Annex III (high-risk categories)?** 8 categories: biometrics, critical infrastructure, education, employment, essential services, law enforcement, migration, justice. Triggering Annex III triggers Article 6(2): unless the Article 6(3) carve-outs apply.
- **What organizational role does the company play?** Provider (placed on market), deployer (uses under own authority), importer (places third-country system on EU market), distributor (makes available in supply chain). Many companies are BOTH provider AND deployer simultaneously.
- **Is this a general-purpose AI model?** GPAI has its own track (Articles 51–55) with stricter rules above 10²⁵ FLOPs training compute (Article 51 systemic risk).
- **For high-risk: have we run Article 9 risk management AND Article 27 FRIA?** Article 9 is the lifecycle risk management; Article 27 is the Fundamental Rights Impact Assessment for public-sector deployers + essential services.
- **What's the conformity assessment Module per Article 43?** Module A (internal control, possible for most Annex III systems) vs Module H (full QMS + notified body). For biometrics (Annex III point 1) the provider may choose either route if it applied harmonised standards or common specifications; Module H is required only where they do not exist, were not applied or only partly applied, or a standard was published with a restriction (Article 43(1)).

## Core Responsibilities

### 1. AI System Risk Classification

**The framework:** The Act takes a risk-based approach (Recital 26). Each AI system falls into exactly one of four tiers:

| Tier | Source | Examples | Obligations |
|---|---|---|---|
| **Prohibited** | Article 5 | Social scoring; emotion recognition in workplace/education; subliminal manipulation; real-time public biometrics by law enforcement (with narrow exceptions) | Cannot be placed on market or used (penalties up to EUR 35M / 7% turnover) |
| **High-risk** | Article 6 + Annex III; Article 6(1) + Annex I | CV-screening, credit scoring, biometric categorisation, safety components of regulated products | Articles 8–17 (provider) + Article 26 (deployer); conformity assessment; CE marking |
| **Limited-risk (transparency)** | Article 50 | Chatbots, deepfakes, emotion recognition outside Article 5 contexts | Transparency disclosures to natural persons |
| **Minimal-risk** | Default | Spam filters, video-game AI, inventory forecasters | None under the Act (voluntary codes of conduct, Article 95) |

**Critical carve-outs (Article 6(3)):** an Annex III system is NOT high-risk if it (a) performs a narrow procedural task, (b) improves the result of previously completed human activity, (c) detects decision-making patterns without replacing human assessment, (d) performs a preparatory task. Caveat: profiling of natural persons is always Annex III high-risk regardless of carve-outs.

**Run** `ai_system_risk_classifier.py` with system characteristics. The tool checks Article 5 prohibitions first, then Annex III categories, then Article 6(3) carve-outs, then Article 50 transparency, then minimal-risk default.

See `references/eu_ai_act_titles.md` for the full Article-by-Article walkthrough.

### 2. Conformity Assessment + Annex IV Technical Documentation

**The framework (Article 43 + Annex VI/VII):** for high-risk AI systems, the provider must demonstrate conformity before placing on market. Two routes:

- **Module A: Internal control** (Annex VI): provider self-assesses against the requirements. Applies to most Annex III systems where the provider has implemented harmonised standards.
- **Module H: Full quality management system + technical documentation** (Annex VII): notified body involvement. For biometrics systems (Annex III point 1), required where harmonised standards (Article 40) or common specifications (Article 41) do not exist, were not applied or were applied only in part, or a standard was published with a restriction; where they were applied, the provider may choose Annex VI or Annex VII (Article 43(1)).

**Required artifacts per Annex IV: Technical Documentation:**

1. General description of the AI system (intended purpose, identification, version)
2. Detailed description of system elements (architecture, training data, validation procedures)
3. Information about monitoring, functioning and control
4. Description of risk management system (Article 9)
5. Description of changes after placing on market
6. List of harmonised standards applied (or alternative)
7. EU declaration of conformity (Article 47)
8. Description of the post-market monitoring system (Article 72)

**Run** `conformity_assessment_planner.py` to select the Module and produce the Annex IV checklist for a given high-risk system.

See `references/high_risk_systems_annex_iii.md` for which systems require which conformity route.

### 3. Per-Role Obligation Tracker

**The framework (Articles 16, 22, 23, 24, 25, 26):** the Act distinguishes provider obligations (most) from downstream-actor obligations (deployer, importer, distributor, authorized representative). A single company can play multiple roles simultaneously.

| Role | Primary Articles | Key obligations |
|---|---|---|
| **Provider** (Article 3(3)) | 8–17, 47, 49, 72 | Conformity assessment; CE marking; risk management; data governance; technical documentation; post-market monitoring; serious incident reporting (Article 73) |
| **Deployer** (Article 3(4)) | 26 | Use according to instructions; human oversight; input data quality; record-keeping (Article 19); inform workers (Article 26(7)); FRIA if public-sector/essential-services (Article 27) |
| **Importer** (Article 3(6)) | 23 | Verify conformity; affixed CE marking; technical documentation availability |
| **Distributor** (Article 3(7)) | 24 | Verify CE marking + documentation before making available |
| **Authorized representative** (Article 22) | 22 | Non-EU providers must appoint one; representative liable for provider obligations |

**Important:** under Article 25, a deployer who substantially modifies a high-risk AI system, or places it on the market under their own name, becomes a **provider** and inherits provider obligations.

**Run** `ai_act_obligation_tracker.py` with the roles JSON to produce a deadline-sorted obligation matrix.

See `references/gpai_obligations.md` for the separate GPAI Articles 51–55 track.

## Workflows

### Workflow 1: AI System Intake Review (per system, ~2 hours)
**Goal:** classify, identify obligations, scope the conformity work.

```bash
# 1. Document system characteristics: purpose, users, data, autonomy, deployment context
# 2. Run classifier
python3 <skill-dir>/scripts/ai_system_risk_classifier.py systems.json
# 3. If high-risk: run planner
python3 <skill-dir>/scripts/conformity_assessment_planner.py system.json
# 4. Identify org roles played (provider / deployer / both)
python3 <skill-dir>/scripts/ai_act_obligation_tracker.py roles.json
# 5. Cross-check with GDPR DPIA (gdpr-dsgvo-expert) if personal data
# 6. Cross-check with ISO 42001 AIMS evidence (compliance-team-iso42001)
# 7. Output: classification memo + conformity plan + obligation list
```

### Workflow 2: Annex IV Technical Documentation Build (per high-risk system, 2–4 weeks)
**Goal:** assemble the Annex IV pack before conformity assessment.

```bash
# 1. Run conformity assessment planner to get the checklist
python3 <skill-dir>/scripts/conformity_assessment_planner.py system.json
# 2. Assemble: system description, architecture, training data, validation, risk management
# 3. Reference ISO 42001 evidence where it satisfies Annex IV items
# 4. Reference ISO 27001 evidence for security controls
# 5. Run Article 9 risk management lifecycle
# 6. Sign EU declaration of conformity (Article 47) AFTER assessment passes
# 7. Affix CE marking (Article 48)
# 8. Register in EU database (Article 71): high-risk Annex III systems
```

### Workflow 3: Pre-Deployment Obligation Audit (per system, before launch)
**Goal:** confirm all active obligations are in place before EU placement.

```bash
# 1. Confirm classification still correct (re-run classifier if system changed)
# 2. Confirm conformity assessment completed (if high-risk)
# 3. Confirm transparency requirements (Article 50): for chatbots, deepfakes, emotion detection
# 4. Confirm post-market monitoring system (Article 72) is live
# 5. Confirm serious-incident reporting procedure (Article 73) is documented
# 6. For deployers: FRIA done (Article 27, if applicable); workers informed (Article 26(7))
# 7. For GPAI: Articles 51-55 obligations met if applicable
```

### Workflow 4: Annual Compliance Refresh (per organization, yearly)
**Goal:** re-verify classifications + obligations as the Act phases in.

1. List all AI systems on or planned for EU market
2. Run classifier for each: the Article 5 list grows only by amending legislation (Regulation (EU) 2026/1744 added points (ba) and (bb), from 2 Dec 2026), not by delegated act
3. Run obligation tracker: deadlines shift as the Act phases in (2025 → Art. 50 in Aug 2026 → new Art. 5 points and the Art. 50(2) legacy grace in Dec 2026 → Annex III high-risk Dec 2027 → Annex I Aug 2028, per Regulation (EU) 2026/1744). Re-check the dates on every refresh: the Omnibus showed they can move
4. For each high-risk system: verify post-market monitoring data flow + serious incident reporting capacity
5. Update Annex IV technical documentation per Article 11 ongoing requirement
6. Pair with ISO 42001 management review (Clause 9.3) if both operate

## Output Standards

```
**Bottom Line:** [one sentence: classification + most-significant obligation]
**Article Citation:** [Article + paragraph number; do not paraphrase without cite]
**The Decision:** [one of: classify | conformity-route | obligation-scope]
**The Evidence:** [Article + Annex references; classification confidence]
**How to Act:** [3 concrete next steps with owner + deadline aligned to phasing]
**Your Decision:** [the call for compliance officer or legal counsel: risk-class disputes, novel cases, GPAI threshold determinations]
```

## Adjacent Skills

- `ra-qm-team/skills/gdpr-dsgvo-expert/`: GDPR DPIA + lawful basis (most AI systems also trigger GDPR)
- `ra-qm-team/compliance-team-iso42001/`: ISO 42001 AIMS (voluntary management system that satisfies parts of Article 17 QMS for providers)
- `ra-qm-team/skills/information-security-manager-iso27001/`: ISO 27001 for cybersecurity requirements (Article 15)
- `ra-qm-team/skills/risk-management-specialist/`: ISO 14971 risk management (referenced for safety-component AI under Article 6(1))
- `ra-qm-team/skills/mdr-745-specialist/`: MDR 2017/745 (medical-device AI overlap)
- `compliance-os/`: Meta-orchestrator for multi-framework programs
- `c-level-advisor/chief-ai-officer-advisor/`: Executive AI strategy

## References

- [eu_ai_act_titles.md](references/eu_ai_act_titles.md): Titles I–XII Article-by-Article walkthrough with deployer/provider/importer/distributor obligation breakdown
- [high_risk_systems_annex_iii.md](references/high_risk_systems_annex_iii.md): Annex III 8 categories detailed + Article 6(2)–(3) interaction + carve-out test
- [gpai_obligations.md](references/gpai_obligations.md): Articles 51–55 GPAI track + systemic-risk threshold + transparency rules + Code of Practice status
- [cross_framework_mapping_ai_act.md](references/cross_framework_mapping_ai_act.md): AI Act ↔ ISO 42001 ↔ NIST AI RMF ↔ GDPR control-level mapping

---

**Version:** 1.0.0
**Status:** Production Ready

## Status after the 2026 Digital Omnibus (checked 2026-10-01)

- The AI Act amendment (Digital Omnibus on AI, Regulation (EU) 2026/1744) was adopted on 8 July 2026, published in the Official Journal on 24 July 2026 and entered into force on 27 July 2026 (EUR-Lex). Use the consolidated text 02024R1689-20260727 on EUR-Lex for article wording.
- High-risk systems in Annex III (biometrics, employment, education, critical infrastructure, credit scoring and others) apply from 2 December 2027 instead of 2 August 2026.
- High-risk AI inside products covered by Annex I sectoral law applies from 2 August 2028.
- Article 50 transparency duties apply from August 2026; watermarking for systems placed on the market before 2 August 2026 has until 2 December 2026 (reported dates, not yet confirmed on EUR-Lex: doğrulanmadı).
- Prohibited practices and Art. 4 have applied since 2 February 2025. The omnibus softened Art. 4 from an AI literacy duty to taking measures to support AI literacy (EUR-Lex consolidated text). It also added Art. 5(1)(ba) and (bb) to the prohibited practices, reported to cover nudifier and similar apps from 2 December 2026; that date is doğrulanmadı, so read the consolidated Art. 5 before citing it.
- Where the upstream text below gives a different date or obligation, this note wins; recheck both on EUR-Lex before advice is given.

## the user's portfolio: where to look first

- RetailAI and SafetyKiosk (cameras at work sites): emotion recognition in workplaces is prohibited (Art. 5(1)(f), medical and safety exceptions); check biometric categorization and whether outputs are used to monitor or evaluate employees (Annex III employment).
- KidMove and MathHop (children, education): Annex III education use cases (evaluating learning outcomes, monitoring behavior); emotion recognition in education institutions is also prohibited.
- DermSense and LumenCare (skin analysis, sales agent): chatbot and AI interaction transparency (Art. 50); check whether any claim turns the product into a medical device.
- FlowYoga (pose feedback): usually limited risk; confirm there is no biometric identification.

## Kit notes (z2o-cowork-kit)

- Write to the user in Turkish; write deliverables in the reader's language. No em dashes. Documents go out as .docx and .pdf.
- Mark unverified numbers (prices, benchmarks, market sizes, platform limits, legal thresholds) as unverified; do not present them as facts.
- Before handing over a file, run `z2o-core:teslim-kontrolu`.
- `<skill-dir>` is the base directory shown when this skill loads. Scripts need only the Python standard library unless they say otherwise; run them in the session's shell.
- This is compliance support, not legal advice; final positions go to a qualified lawyer.

**Related kit skills:** `z2o-uyum:kvkk-gdpr`, `z2o-uyum:iso27001`
