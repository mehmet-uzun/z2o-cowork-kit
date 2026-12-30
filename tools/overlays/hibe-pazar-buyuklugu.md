<!-- adapted from https://github.com/K-Dense-AI/scientific-agent-skills @ main after v2.72.0 (92ace75) skills/market-research-reports/SKILL.md, skills/market-research-reports/references/data_analysis_patterns.md, skills/market-research-reports/references/evidence_model.md, skills/market-research-reports/references/methods_and_ethics.md, skills/research-grants/references/doe_guidelines.md, skills/research-grants/references/nstc_guidelines.md (MIT) -->

# Pazar büyüklüğü: TAM, SAM and SOM for grant applications

Use this file when an application needs market numbers: the EIC Accelerator impact and market questions, the Horizon Europe Impact criterion, or the TÜBİTAK commercialisation and economic-impact sections. Programme facts (criteria, thresholds, forms, deadlines) are in [tr-ab-hibe.md](tr-ab-hibe.md): point to them, do not restate them. Find sources with `z2o-core:arastirma`; its `references/market-research.md` covers the general sizing method and survey design.

**Ground rule.** A market figure goes into the application only if it comes from the memory-graph, from the user, or from a cited source the user has confirmed. Anything else stays in the working table marked `doğrulanmadı` and is listed in the chat, never left in the file.

## Definitions

| Term | Türkçe | What it is | What it is not |
|---|---|---|---|
| TAM | Toplam adreslenebilir pazar | Value or volume of all in-scope demand under one stated definition, unit, geography and year | "The global AI market" or any aggregate wider than the product |
| SAM | Hizmet verilebilir pazar | The part of TAM this product can serve, given its scope, geographies, channels, regulation and capacity | TAM times a round percentage with no named filter |
| SOM | Elde edilebilir pazar | The part of SAM the company can win in a stated horizon, given competition and its sales and delivery capacity | A guaranteed revenue forecast, or a share picked because it sounds modest |

## 1. Definition and labels before any number

Two figures that differ on any of these points are not comparable:

1. Product scope: what is in, and which adjacent products are out.
2. Buyer, payer and user, and the value-chain level counted: end-customer spend or vendor revenue, never both.
3. Geography, including whether a regional figure (Europe, EMEA) already contains Türkiye.
4. Year or period, and the as-of date.
5. Measure and unit: annual spend, sites, devices, licences, users.
6. Stock or flow: an installed base is a stock, annual spend is a flow; converting one to the other needs a stated replacement cycle.
7. Currency and price basis: one currency per table; every conversion names the rate source (TCMB for TL, ECB for EUR), the convention (period average or year-end) and the date. TL figures from different years are not comparable at nominal value in a high-inflation period: state the price basis or show each year on its own.

Every figure, in the working table and in the application (in the text or its citation), carries six labels: unit, geography, year, currency, source, source date (publication and retrieval). A missing publication date is written `tarih belirtilmemiş`, never guessed. A growth rate shows its start value, end value and number of years. Round to the precision the argument needs: four significant figures built on order-of-magnitude inputs is false precision.

## 2. Top-down and bottom-up, computed separately

```text
TAM_top    = sum over disjoint components (component_value * in_scope_fraction)
TAM_bottom = sum over disjoint segments (customer_count * addressable_fraction
                                          * annual_quantity_per_customer * price_per_unit)
gap        = |TAM_top - TAM_bottom| / ((TAM_top + TAM_bottom) / 2)
```

- **Top-down** starts from a control total (official statistic, company filings) and keeps only the in-scope parts. Never apply a broad percentage to an unrelated aggregate because the result looks plausible.
- **Bottom-up** counts real units: sites or branches × annual licence per site for per-site B2B analytics; accounts × annual subscription for B2B SaaS; target households or students × paid conversion × annual price for consumer apps; new installations plus replacements (installed base ÷ replacement cycle) × unit price for hardware.
- Set the acceptable gap before computing. Reconcile in this order: definition and denominator; geography, year, currency and price basis; classification; gross or net, taxes and channel margins; missing or duplicate coverage; source revisions; price, volume and penetration assumptions.
- Do not average the two methods unless their scopes are shown to match. If the gap stays open, report both as a range and say why.

## 3. No double counting: never add these together

1. Revenue from two levels of the value chain (vendor or distributor plus end customer), or a parent's revenue plus its subsidiaries'.
2. A bundle plus its own components (a camera-plus-software package and the licence inside it).
3. Installed base (stock) plus annual sales (flow).
4. Overlapping segments: one restaurant counted under both "QSR" and "zincir restoran".
5. A Europe or EMEA total that already includes Türkiye, plus a separate Türkiye figure.

Controls: a unique coverage key for each component, one denominator for every share, and an "ayrılmamış / bilinmeyen" residual instead of forcing totals to match.

## 4. SOM as scenarios tied to go-to-market and delivery

SOM is not "a few percent of SAM". Build it from what the company can sell and deliver, then check the share it implies:

```text
new_customers_s(y) = min(sales_capacity_s(y), delivery_capacity_s(y))
customers_s(y)     = customers_s(y-1) + new_customers_s(y) - churned_s(y)
SOM_s(y)           = customers_s(y) * average_annual_revenue_per_customer_s
implied_share_s(y) = SOM_s(y) / SAM(y)
```

| Senaryo | Satış kapasitesi (kanal, ekip, satış döngüsü) | Teslim kapasitesi (kurulum, üretim, destek) | Satışın başladığı yıl | Varsayım kimlikleri | Senaryoyu geçersiz kılan koşul |
|---|---|---|---|---|---|
| Düşük | | | | | |
| Temel | | | | | |
| Yüksek | | | | | |

1. At least two genuinely different scenarios, with different paths and not just different labels. No probabilities on them; the range is not a confidence interval.
2. Sales start no earlier than the TRL and certification steps in the work plan allow.
3. The customer counts and prices behind SOM are the same ones used in the revenue projection (`z2o-strateji:financial-model`), the hiring plan and the letters of intent.

## 5. Source quality hierarchy

| Düzey | Source type | Examples | Use it for |
|---|---|---|---|
| 1 | Official statistics, registers, regulators | TÜİK (foreign trade by GTİP code included), Eurostat, Resmî Gazete, regulator decisions | Counts, trade, prices, rules |
| 2 | Company filings and first-party disclosures | KAP disclosures, annual reports, figures a customer states in a signed letter | Company size, branch counts, volumes |
| 3 | Surveys or studies with visible methods | Own pilot data with method and dates; published surveys with sample and wording | Adoption, willingness to pay |
| 4 | Institutional or peer-reviewed research | OECD, World Bank, European Commission studies | Context, cross-country comparison |
| 5 | Industry associations with stated coverage | Sector association reports | Sector totals, after checking coverage |
| 6 | Secondary synthesis | Consultancy or media summaries that cite their data | Orientation; trace to the original |
| 7 | Paid market reports | Only with scope, definition, method and date visible | Cross-check, never the only base |
| 8 | News and press releases | "Pazar 2030'da X olacak" headlines, report vendors' announcements | Leads to the original source only |

Use the source closest to the underlying observation that fits the claim. A news story or aggregator repeating a report is not a second source. A company's revenue is not the size of its market. When sources conflict, compare definitions first; if both stand, keep both as a range and record the choice. A paid figure that cannot be checked is not used.

## 6. Where the numbers go

| Programme | Section | What the numbers must show | Programme facts |
|---|---|---|---|
| EIC Accelerator | Impact and market questions, Step 1 and Step 2 | A defined market; TAM, SAM and SOM from both methods as ranges; SOM tied to go-to-market. The pitch decks of both steps, the Step 2 financial information and the letters of intent carry the same figures | [tr-ab-hibe.md](tr-ab-hibe.md), EIC section; criterion wording from the WP26 Guide for applicants linked there |
| Horizon Europe | Impact criterion | Market figures only where they support exploitation and the scale of the outcomes the call topic expects | [tr-ab-hibe.md](tr-ab-hibe.md), Horizon Europe section |
| TÜBİTAK 1501, 1507 | Commercialisation and economic-impact parts of the form, scored under Boyut III | Türkiye SAM and SOM with named customer segments; export SAM shown separately; import substitution from the current import value with its source; jobs | [tr-ab-hibe.md](tr-ab-hibe.md), "How 1501 and 1507 projects are scored" |
| TÜBİTAK 1707, 1711 | As the call text defines | tr-ab-hibe.md lists terms, not scoring: read the call text before deciding how much sizing to include | Current call text |

Each application is written in its reader's language, and all of them draw on the same working table, so a figure never changes between applications without a recorded reason.

## 7. Working table

| Katman | Yöntem ve formül | Değer (aralık) | Birim, coğrafya, yıl | Para birimi, kur kaynağı ve tarihi | Kaynak kimlikleri | Varsayım kimlikleri | Güven |
|---|---|---|---|---|---|---|---|
| TAM | Yukarıdan aşağı | | | | | | |
| TAM | Aşağıdan yukarı | | | | | | |
| TAM | Mutabakat: fark ve nedeni | | | | | | |
| SAM | Filtreler: ürün, coğrafya, kanal, mevzuat | | | | | | |
| SOM | Düşük, temel, yüksek (bölüm 4) | | | | | | |

Keep two companion lists. Kaynak listesi: kimlik (S-001), kaynak ve yayıncı, düzey (bölüm 5), yayın tarihi, erişim tarihi, kapsam ve tanım, sınırlılık. Varsayım listesi: kimlik (A-001), varsayım, dayanak (kaynak kimliği ya da the user), sonucu değiştiren aralık. Güven is **yüksek** for direct, well-defined primary evidence with matching scope, **orta** for triangulated evidence with manageable assumptions, and **düşük** for sparse, conflicting, indirect or scope-mismatched evidence; give the reason every time, since many weak sources do not add up to high confidence. In an English proposal use the same columns in English.

## 8. Red flags evaluators notice

1. One TAM figure with no method, or a top-down number taken from an aggregate far wider than the product.
2. SOM given as a percentage of TAM or SAM with no link to channels, team or delivery capacity, or needing more installations, sales or support than the plan can staff.
3. Figures without year, geography, currency or source date; old reports presented as current; mixed currencies or years in one total; nominal TL growth across inflation years presented as market growth.
4. Double counting across segments, value-chain levels, or a regional total plus Türkiye.
5. Market growth presented as the company's own growth.
6. Numbers that differ between the summary, the impact section, the pitch deck, the financial plan and the letters.
7. "Rakibimiz yok", or competitor tables marking `yok` where the evidence is only absence from a website (write `bilinmiyor`).
8. Technology push: no named customer segment, letters or pilot data behind the demand claim.
9. Interview quotes or pilot feedback turned into market percentages; opt-in surveys reported as representative.
10. Revenue that starts before the product reaches the TRL or certification the market requires.
11. A SAM that includes geographies or segments the plan does not serve, such as an EU SAM with no EU channel or partner.
12. AI-generated answers presented as survey respondents or observed demand. Label them as simulations, say how AI was used in collecting or processing the data, and keep them out of the demand evidence.

Before submission, [sahte-hakem.md](sahte-hakem.md) checks these against the draft, and `z2o-core:teslim-kontrolu` flags a label that carries different numbers across files.
