# KPI kartı (metric definition cards)

Use this to define or clean up the metrics of a company, product or pilot, so that two people compute the same number. Choosing product metrics by stage: `z2o-strateji:urun-yonetimi` (product analytics); SaaS formulas: `z2o-strateji:saas-metrics`; the weekly scorecard: `z2o-strateji:yonetim-danismani` (company OS).

## One card per metric

| Alan | İçerik |
|---|---|
| Ad ve karar | The name, and the decision this number feeds |
| Formül | Numerator and denominator in words, with units |
| Dahil ve hariç | Test accounts, refunds, internal users, partial periods, currency and VAT |
| Kaynak | System, table or report, and who can open it |
| Dönem ve kesim | Calendar week, rolling 28 days, time zone, when the number is final |
| Sahip | One person |
| Sıklık | How often it is looked at |
| Eşik ve eylem | At which value who does what. "İncelenir" is not an action |
| Yanıltma yolu | How it can improve while the business gets worse, and the counter-metric that shows it |

## Steps

1. Start from decisions: list the three to five the user really takes each month. A metric that feeds none stays out.
2. Fill the cards. If formül or kaynak is unknown, the card is "tanımsız" and the number is not reported as a KPI.
3. Compute each once from the source and have a second person or a second method repeat it. Record the value, date and difference.
4. Test for vanity: can it only go up? Does a bad value change nothing? Does it move with spend alone? One yes means it becomes a diagnostic number or is dropped.
5. Keep five to seven on the main list, each with an owner.
6. When a definition changes, note the date and restate the past, or break the line in the chart. Never join two definitions in one series.

For a pilot, agree the cards with the customer before it starts, including the baseline period; otherwise success is argued afterwards.

## Output

A table with one row per metric for reading, full cards below it. Thresholds without historical data are marked "geçici" with a date to review. As .xlsx when it will be filled regularly.
