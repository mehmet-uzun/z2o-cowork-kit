---
name: teknik-dokuman
description: "Customer technical docs: integration guide, API doc, system design, ADR, release notes, UAT. TR: teknik doküman, entegrasyon kılavuzu, kabul testi."
metadata:
  kit: z2o-cowork-kit
  owner: the maintainer
---

# Teknik doküman (technical documentation)

Writes the technical documents that leave the development team: what a customer's engineer needs to integrate, accept and run what was delivered. Software, AI models and hardware alike.

**Context first:** identify the company and product with `.z2o-cowork/project-routing.md` and read the entity file in `.z2o-cowork/memory/entities/`; if the folder is not connected, say so once. Names and naming rules come from there.

## Boundaries

| Need | Use |
|---|---|
| Document for a customer, integrator, partner or handover | This skill |
| README, code comments or docs that live in the repo | Claude Code, next to the code |
| Proposal, compliance matrix, technical proposal section | `z2o-satis:proposal` |
| SOP, internal runbook, incident, help-center article | `z2o-operasyon:operasyon` |
| PRD, user stories | `z2o-strateji:urun-yonetimi` |
| Diagrams inside the document | `z2o-tasarim:diyagram` |

## Pick the type

| Tür | Reader's question | Must contain |
|---|---|---|
| Entegrasyon kılavuzu | How do I connect this? | Prerequisites, shortest working path, one full example, configuration, the 3 most common errors |
| API dokümanı | What do I send, what comes back? | Auth, endpoints by use case, example request and response, errors, limits, versioning |
| API tasarımı | Is this the right contract? | As above plus alternatives and open decisions; marked as design, not as delivered |
| Sistem tasarımı | How does it work and where does it break? | Context, components, data flow, storage, failure behavior, limits at current and 10x scale, what was kept simple on purpose |
| Mimari karar kaydı (ADR) | Why was it done this way? | Context, decision, alternatives, consequences, what would reopen it |
| Sürüm notu | What changed for me? | Breaking changes first with the action needed; then new, improved, fixed |
| Kabul testi | How do we agree it is done? | See below |
| Teslim dokümanı | Can we run this without you? | Inventory, access, operation, backup, known limits, support path |
| Karar vericiye teknik not | What does this mean for us? | Effect, cost now and later, the decision needed; one page, every term explained |
| Uygulamalı eğitim (tutorial) | Can I get a working result myself? | Level and prerequisites, one finished result, numbered steps each with its expected output, fixes for the usual mistakes |
| Doküman denetimi | Where do readers get stuck? | Findings by number of readers blocked; worst section rewritten |

If the request fits two types, write two documents or ask which reader matters more. One document for both a manager and an integrator serves neither.

## Step 1: reader and source of truth

State the reader, what they know, and what they must be able to do afterwards. List the sources: code, API schema, datasheet, test report, e-mail, a person on the team. Build a fact table before writing:

| Bilgi | Değer | Kaynak | Durum |
|---|---|---|---|

Durum is ölçüldü, belgeden, ekipten sözlü or doğrulanmadı. A technical document is read as a commitment: an endpoint, limit, accuracy or temperature range nobody verified becomes a warranty claim later.

## Step 2: write

- Start with the most common task, not the full reference.
- Every step can be checked: the action, the expected result, what to do if it differs.
- One name per thing across the document, using canonical product names.
- Examples are complete and use obviously fake keys and data. Run them when the environment allows; if not, list them in the chat as not run.
- Units, tolerances and test conditions go with every hardware or performance figure.
- State known limits plainly. A limit the customer finds alone costs more than one they were told.
- No marketing adjectives.

## Kabul testi

Tie each test to a requirement the customer already accepted. Do not add a criterion that is not in the contract or proposal; it creates a new obligation. If one seems to be missing, tell the user.

| No | İster | Yöntem | Koşul ve veri | Geçme ölçütü | Sonuç | Kanıt |
|---|---|---|---|---|---|---|

- Sonuç and Kanıt stay empty in the plan and are filled only from a real run. Label them "test sırasında doldurulur" so they do not read as missing content.
- For an AI model fix before the test: the dataset and who holds it, sample count per class, the metric and its definition, the decision threshold, excluded conditions. "Yüzde 90 doğruluk" without these can be neither accepted nor rejected.
- Compute the uncertainty for the sample size (`z2o-strateji:veri-analizi`) and show it to the user. On a small sample a result just above the target may be chance.
- Define failure: fix period, retest scope, number of rounds, conditional or partial acceptance, who signs.

## What must not leak

Customer documents do not contain other customers' names, supplier names and internal cost, source file paths, credentials, internal project names, unreleased plans, or design files whose rights stay with the company. Check the contract or proposal for what is a usage right and what is not handed over. For defense or restricted projects ask the user before any cloud tool touches the source material.

## Release notes

Collect changes from the source the user gives and drop internal refactors. One line per item, starting with what the user can now do or no longer suffers from. Describe a security fix by its effect and the action required, not by how to exploit it.

## Step 3: test the document

Read it as the target reader with nothing else open and note every point where they would have to ask. Check that each step has its expected result, each figure is in the fact table, and version and date are on the first page. Fix, then run `z2o-core:teslim-kontrolu` (`--musteri` when it goes outside).

## Output

Customer documents: .docx and .pdf in the reader's language. API documentation for developers: Markdown, plus an OpenAPI file if a schema exists. "Doğrulanmadı" and "ekipten sözlü" facts are listed in the chat, not in the file; an unverified fact stays out of a customer document until the user confirms it.

**Done when:** the reader can finish the main task with this document alone; every figure has a source; acceptance criteria match the agreed requirements one to one; nothing on the leak list is in the file or its metadata.

**Related kit skills:** `z2o-satis:proposal`, `z2o-satis:efor-kapsam`, `z2o-operasyon:operasyon`, `z2o-tasarim:diyagram`
