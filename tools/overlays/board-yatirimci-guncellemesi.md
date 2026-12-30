<!-- adapted from https://github.com/Founders-Edge/toolkit @ main (f1b8711) plugins/foundersedge-toolkit/skills/investor-update/SKILL.md (MIT) -->

# Yatırımcı güncellemesi (investor update)

A short, regular e-mail to current investors and angels, and to investors in talks when the user wants. Monthly is the early-stage norm, quarterly the minimum. One update per company: VentureCo and RetailAI never share an update or a metric table. A board meeting deck follows the structure in SKILL.md instead.

## Rules

1. Ask in one grouped prompt only for what is missing: company, period, audience, the previous update, the period's numbers and events, the asks.
2. Same KPI set every period with the same definitions (table below); if a KPI is dropped, say once why. Investors read the trend, and a changed metric set reads as hiding bad news.
3. Never invent a number. Ask the user; if it stays unknown, drop the row and list it in the chat. No placeholders in the update.
4. Lowlights get the same detail as highlights: what happened, why, what is being done.
5. One to three asks, each specific (who or what, by when); the top ask also goes in the Özet.
6. Currency: foreign investors read USD or EUR; TL figures carry the FX rate and date, and TL growth is labelled nominal.
7. No customer names without permission; mark the e-mail Gizli. Voice: `z2o-core:marka-sesi` with the investor overlay. Before sending: `z2o-core:teslim-kontrolu`.
8. Send on the same day each month, bad months included.

## Template (Turkish deliverable)

- **Konu:** şirket adı, "yatırımcı güncellemesi", dönem
- **Özet:** two or three sentences: the most important thing this period, the headline metric, the top ask
- **Temel metrikler:** table Metrik | Bu dönem | Önceki dönem | Değişim | Hedef
- **Öne çıkanlar:** two to four bullets, each with a number
- **Zorluklar:** one to three bullets, each with cause and action
- **Nakit ve runway:** cash at period end, net burn (three-month average), runway in months, expected funding and how certain it is
- **Gelecek dönem öncelikleri:** two or three items
- **Talepler:** one to three specific asks ("Perakende zincirlerinde operasyon direktörlerine iki tanıştırma, Kasım sonuna kadar")
- **Teşekkür:** optional; name who helped this period

## KPI definitions

| KPI | Definition | Note |
|---|---|---|
| Gelir | Invoiced revenue for the period, excluding KDV and grants | Report grants separately as non-dilutive funding |
| MRR | Recurring subscription revenue normalized to one month, at period end | No one-off fees; pilots only if contracted as recurring |
| ARR | MRR × 12 | Only for recurring contracts; never annualize one month of project revenue |
| Aktif kullanıcı (DAU, MAU) | Unique users who did the defined core action in the day or month | Name the action; downloads and registrations are not users |
| Retention | Share of a starting cohort still active in month N | Show cohorts, not one average |
| Logo churn | Customers lost in the period divided by customers at period start | Show revenue churn next to it |
| NRR | (Start MRR + expansion - contraction - churn) / start MRR, same customers | Formulas in `z2o-strateji:saas-metrics` |
| Pipeline | Open opportunities by stage; weighted value = value × stage probability | State the probabilities; LOIs and unpaid pilots are not signed deals |
| Pilot | Time-boxed deployment with written success criteria | Mark paid or unpaid and the conversion decision date |
| Brüt marj | (Revenue - direct costs: cloud and inference, hardware, installation, support) / revenue | Hardware and software margins separately |
| Net burn | Operating cash out minus operating cash in, per month, three-month average | Financing and grant inflows shown separately, not netted |
| Runway | Cash / net burn, in months | Say whether expected grants or revenue are included |
| CAC, payback | Sales and marketing cost / new customers; months to earn CAC back from gross margin | `z2o-strateji:saas-metrics` |
