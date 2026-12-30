---
name: buyume-raporu
description: "Weekly/monthly growth reports from ads, SEO, traffic, social, and app exports with next actions. TR: büyüme raporu, haftalık rapor."
metadata:
  kit: z2o-cowork-kit
  owner: the maintainer
---

# Büyüme raporu (weekly growth report)

One report across the user's products, built from connectors first and exports second. The scheduled task "Haftalık büyüme raporu" runs it every Monday for the previous ISO week (Monday to Sunday, Europe/Istanbul).

## Files (on the user's computer, Downloads folder)

| Path | Role |
|---|---|
| `Raporlar/Buyume/kapsam.md` | Scope: products, ad accounts, domains, social channels, target KPIs. Create it on the first run from the entity files; the user edits it. |
| `Raporlar/Buyume/girdi/` | Optional exports the user drops in (App Store Connect, RevenueCat, Firebase, Superwall CSV). |
| `Raporlar/Buyume/veri/YYYY-Www.json` | KPI values of each run; the next run reads the previous file for week-over-week change. |
| `Raporlar/Buyume/YYYY-Www_Buyume_Raporu.docx` and `.pdf` | The report. |

## Which file to read

Load only what the run needs:

- Metric definitions, benchmarks and weekly, monthly or QBR templates: [references/performance-report.md](references/performance-report.md)
- Attribution models, funnel bottlenecks and ROI calculators with scripts: [references/campaign-analytics.md](references/campaign-analytics.md)
- Engagement, CTR and CPC benchmarks per social platform: [references/social-analytics.md](references/social-analytics.md)
- Designing recurring marketing loops with human approval steps (scheduled tasks): [references/marketing-loops.md](references/marketing-loops.md)
- Deeper statistics on a result (significance, trends): `z2o-strateji:veri-analizi`

## Step 1: collect

| Source | Connector | What to pull |
|---|---|---|
| Paid ads | Windsor.ai | Spend, impressions, clicks, installs or conversions, CPI or CPA, ROAS by product, platform and campaign |
| SEO | OpenRush (or Semrush, Ahrefs) | Positions for the tracked keywords in kapsam.md, AI visibility for the main domain (costs 20 credits; monthly, not weekly) |
| Traffic | Similarweb | Visits, channel mix and top competitors per domain (estimates) |
| Social | Postiz | Posts published, reach and engagement per channel |
| App and revenue | Exports in `girdi/` | Installs, trial starts, trial to paid, revenue, churn (RevenueCat, App Store Connect) |

Rules: check which connectors are enabled before planning; never estimate a missing number; a source without data gets "veri yok" and the reason (not connected, no export, API error).

## Step 2: compute

- Per product: this week, previous week, change in percent. Show the calculation for every derived metric (CPI = spend / installs).
- Flag anomalies: change above 30 percent, spend without conversions, ROAS under the target in kapsam.md.
- KPI definitions and funnel logic: `z2o-pazarlama:marketing-strategy` references (measurement-framework.md, aarrr-framework.md); subscription metrics: `z2o-strateji:saas-metrics`.

## Step 3: write

Structure (Turkish, table first):

1. **Özet:** three to five lines: what moved, why (evidence), what to do.
2. **Ürün tablosu:** one row per product: key KPIs with change.
3. **Kanal bölümleri:** paid, SEO, traffic, social; each a small table and at most three notes.
4. **Önerilen aksiyonlar:** numbered, each with owner (the user or Claude), effort, expected effect.
5. **Veri notları:** sources, dates, missing data, estimates labeled as estimates.

Build the .docx with the docx skill and export a PDF; run `z2o-core:teslim-kontrolu` on both. Save the KPI JSON for next week.

## Step 4: share

Create a Slack draft (not a sent message) with the summary and the file name; the user sends it. In scheduled runs this is always a draft.

## Guardrails

- Read only on ad platforms: no budget, bid or status change from this skill.
- Similarweb and OpenRush values are estimates or samples; say so in the data notes.
- RetailAI and HardwarePartner are outside this report unless kapsam.md adds them.

## Kit notes (z2o-cowork-kit)

- Write to the user in Turkish. No em dashes. Documents go out as .docx and .pdf.

**Related kit skills:** `z2o-pazarlama:paid-ads`, `z2o-pazarlama:seo`, `z2o-pazarlama:sosyal-medya`, `z2o-strateji:saas-metrics`
