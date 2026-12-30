---
name: sektorel-regule-uyum
description: "Regulated vertical compliance: MedTech MDR/ISO 13485, EdTech COPPA/GDPR-K/AADC, e-commerce 6502/Omnibus. TR: medtech, edtech, e-ticaret uyum."
license: Apache-2.0
metadata:
  kit: z2o-cowork-kit
---

# Sektörel regüle uyum (regulated vertical readiness)

Covers domain-specific compliance checklists for non-code product, marketing, operations, and leadership teams working in high-stakes verticals. This is operational compliance preparation, not legal advice; high-risk flags must be reviewed by qualified counsel.

**Context first:** read `.z2o-cowork/project-routing.md` and `.z2o-cowork/memory/entities/<entity>.md` to confirm target markets (Türkiye, EU, US, UK), user age bands, and product claims.

## Which file to read

Load only the vertical that matches the request:

- Medical devices, health/skin diagnostics, wellness vs medical claim boundary, EU MDR 2017/745 Annex VIII, ISO 13485 QMS/CAPA: [references/medtech-mdr-iso13485.md](references/medtech-mdr-iso13485.md)
- EdTech, schools, children under 16/13, COPPA, GDPR-K, UK AADC, parental gates, child-asset rules: [references/edtech-cocuk-gizliligi.md](references/edtech-cocuk-gizliligi.md)
- E-commerce, DTC, marketplaces, TR Law 6502 distance sales, EU Omnibus 30-day vs TR 10-day discount pricing, subscription cancellation parity: [references/eticaret-pazaryeri-uyum.md](references/eticaret-pazaryeri-uyum.md)

## Workflow

1. **Classify scope:** identify market(s), audience (consumers, children/parents, clinicians, businesses), and product claims. When operating across multiple markets, apply the stricter rule on each control.
2. **Audit against the vertical reference:** check every mandatory control (`Geçti`, `Eksik`, `Hukuk/Uzman Onayı`).
3. **Separate engineering vs document fixes:** list copy/UX changes (`z2o-uyum:reklam-iddialari`, `z2o-tasarim:ui-ux-pro-max`), data/privacy controls (`z2o-uyum:kvkk-gdpr`), and technical file / SOP evidence (`z2o-operasyon:teknik-dokuman`).
4. **Produce one action table** ordered by regulatory risk (`Yüksek`, `Orta`, `Düşük`) plus at most 3 concrete questions for external legal or QA/RA counsel.

## Kit notes (z2o-cowork-kit)

- Never declare a product "legally certified" or "MDR/COPPA compliant"; use readiness states (`Hazır değil`, `Düzeltmelerle hazır`, `Düşük risk - uzman teyidi gerekir`).
- Mark any unverified regulatory threshold or effective date explicitly in chat.
- Run `z2o-core:teslim-kontrolu` before sharing readiness reports externally.

**Related kit skills:** `z2o-uyum:reklam-iddialari`, `z2o-uyum:kvkk-gdpr`, `z2o-uyum:eu-ai-act`, `z2o-uyum:iso27001`, `z2o-operasyon:teknik-dokuman`
