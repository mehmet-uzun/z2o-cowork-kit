---
name: operasyon
description: "Operations: vendor/BOM/field ops, SOPs, runbooks, incidents, status reports, support replies. TR: tedarikçi, süreç, olay, durum raporu."
metadata:
  kit: z2o-cowork-kit
  owner: the maintainer
---

# Operasyon (operations hub)

One entry point for running the companies day to day. Pick the reference that matches the request, load only that file and follow it.

**Context first:** identify the company and product with `.z2o-cowork/project-routing.md`, then read the entity file in `.z2o-cowork/memory/entities/`. RetailAI hardware procurement, VentureCo product operations and consulting projects have different customers and suppliers; do not mix their facts.

## Which file to read

| Request | Reference |
|---|---|
| Evaluating a supplier or vendor: total cost, risk, comparison matrix, negotiation points (hardware RFQs, SaaS tools) | [references/vendor-review.md](references/vendor-review.md) |
| Qualifying suppliers in China: factory audits, AQL sampling, third-party inspection, landed cost | [references/supply-chain.md](references/supply-chain.md) |
| Hardware and Edge-AI BOM unit cost, MOQ/lead-time risk, site survey, field acceptance and RMA loop | [references/donanim-bom-saha.md](references/donanim-bom-saha.md) |
| An SOP or process document with RACI, exceptions and metrics | [references/process-doc.md](references/process-doc.md) |
| Mapping a process: cycle times and bottlenecks (for example a site installation roll-out) | [references/process-mapper.md](references/process-mapper.md) |
| A runbook for a recurring task: steps, expected results, failures, rollback, escalation | [references/runbook.md](references/runbook.md) |
| A weekly or monthly status report: RAG, KPIs, risks, decisions needed | [references/status-report.md](references/status-report.md) |
| A stakeholder update tuned to its audience (customer, investor, team) | [references/stakeholder-update.md](references/stakeholder-update.md) |
| Project and portfolio management: charter, RACI, risk register, health score | [references/project-risk.md](references/project-risk.md) |
| Team capacity and utilization, hire or defer scenarios | [references/capacity-plan.md](references/capacity-plan.md) |
| A change to a system or process: impact, communication, rollback plan | [references/change-request.md](references/change-request.md) |
| Internal communication: progress updates, newsletters, FAQs | [references/team-communications.md](references/team-communications.md) |
| Deciding whether a workflow should be automated (value, risk, maintenance) | [references/automation-governance.md](references/automation-governance.md) |
| An incident: outage, failed update, hacked site, device fleet down; first hour, customer messages, closing report | [references/olay-akisi.md](references/olay-akisi.md) |
| Replying to a customer: delay, refusal, outage, billing (B2B customers or app users) | [references/customer-reply.md](references/customer-reply.md) |
| Triage of support requests (P1 to P4), duplicates, routing | [references/ticket-triage.md](references/ticket-triage.md) |
| Escalating an enterprise customer issue to the technical team | [references/customer-escalation.md](references/customer-escalation.md) |
| A help-center article from a solved issue (EventFlow, DermSense, FlowYoga FAQ) | [references/kb-article.md](references/kb-article.md) |

If two rows fit, start with the first and mention the second.

## the user's rules for this hub

- Supplier and customer names, prices and quantities come from the project folder or the memory-graph; never estimate them silently. Mark every assumption.
- Procurement and quote work follows the user's pricing rules in the memory-graph and `z2o-pazarlama:pricing`; customer-facing text follows the naming rules in project-routing.
- Replies to customers and suppliers are drafts; nothing is sent without approval.
- Documents go out as .docx and .pdf into the project folder; run `z2o-core:teslim-kontrolu` first.
- Connector placeholders written as `~~category` in the references map to the user's tools: ~~chat is Slack, ~~email is Gmail or Outlook, ~~calendar is Google Calendar, ~~cloud storage and ~~knowledge base are Google Drive, SharePoint or .z2o-cowork, ~~project tracker is Asana. Other categories are not connected.
- A supplier or customer decision that changes plans is recorded with `z2o-core:memory-graph-kayit`.

**Related kit skills:** `z2o-satis:proposal`, `z2o-pazarlama:pricing`, `z2o-operasyon:verimlilik`, `z2o-uyum:sozlesme-hukuk`
