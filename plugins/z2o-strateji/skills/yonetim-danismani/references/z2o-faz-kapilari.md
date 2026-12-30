# Zero-to-One Survival Phases & Human Gates (F0-F9 / K0-K9)

Adapted from the Zero-to-One OS operating backbone for founders running strategy, discovery, launch, and board cycles inside Claude Cowork.

## Core Discipline

- **Kill before building:** every new venture or major initiative defines measurable kill criteria at `F0` before writing specs, signing suppliers, or buying ads.
- **Human gates (`K0-K9`):** AI drafts, challenges, calculates, and checks; only the human founder approves moving across a phase gate.
- **WIP limit:** at most 2 active builds per founder/small team at once; extra ideas wait in `.z2o-cowork/memory/NEXT_ACTIONS.md`.

## Phase & Gate Matrix

| Phase | Gate | Objective | Required Deliverable | Primary Cowork Skill |
|---|---|---|---|---|
| F0 | K0 (Kill / Go) | Pressure-test problem, wedge, and kill criteria | 1-page Strategy Brief + Idea Roast | `z2o-strateji:yonetim-danismani` |
| F1 | K1 (Discovery) | Validate ICP pain, market size, and alternatives | Cited Research + Assumption Map | `z2o-core:arastirma`, `z2o-strateji:urun-yonetimi` |
| F2 | K2 (Economics) | Verify pricing, unit economics, and effort/BOM | Pricing Table + 3-Point Effort / Model | `z2o-pazarlama:pricing`, `z2o-strateji:financial-model` |
| F3 | K3 (Voice & Brand) | Lock brand voice, naming, and visual identity | Core & Product Voice Cards | `z2o-core:marka-sesi`, `z2o-tasarim:gorsel-kimlik` |
| F4 | K4 (Spec & UX Lock) | Freeze MVP scope, UX flows, and AI guardrails | PRD + Agent Spec + UX Critique | `z2o-strateji:urun-yonetimi`, `z2o-strateji:ajan-tasarimi` |
| F5 | K5 (Build & Pilot) | Run pilot, acceptance tests, and handover docs | Acceptance Plan + Pilot Analysis | `z2o-operasyon:teknik-dokuman`, `z2o-strateji:veri-analizi` |
| F6 | K6 (Compliance) | Clear privacy, AI Act, vertical, and ad-claim gates | PIA + Claims Audit + Legal Review | `z2o-uyum:kvkk-gdpr`, `z2o-uyum:sektorel-regule-uyum`, `z2o-uyum:reklam-iddialari` |
| F7 | K7 (Launch) | Ship store/web assets, launch emails, and PR | Launch Plan + QA-Passed Deliverables | `z2o-pazarlama:marketing-strategy`, `z2o-core:teslim-kontrolu` |
| F8 | K8 (Growth Loop) | Run draft-only content/Reels, SEO/GEO, paid, CRO | Weekly Growth Report + A/B Backlog | `z2o-pazarlama:buyume-raporu`, `z2o-pazarlama:buyume-deneyleri` |
| F9 | K9 (Scale & Board) | Board updates, enterprise deals, grants, hiring | Board Deck + Data Room + SOPs | `z2o-strateji:board-deck`, `z2o-operasyon:operasyon` |

## Gate Review Protocol

Before passing any gate (`K0` through `K9`):
1. Run `z2o-strateji:kirmizi-takim` (red-team) on load-bearing assumptions.
2. Verify every number has a primary source or is explicitly marked unverified.
3. Log the founder's GO / RESHAPE / KILL decision with date and rationale via `z2o-core:memory-graph-kayit`.
