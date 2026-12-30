<!-- adapted from https://github.com/nowork-studio/notfair-plugin @ main (5094263) seo/seo-analysis/SKILL.md, seo/seo-analysis/scripts/analyze_gsc.py, analytics/search-console/SKILL.md, analytics/google-analytics/SKILL.md, analytics/shared/operating-contract.md, paid-ads/shared/measurement-framework.md (MIT) -->

# Search Console traffic drop diagnosis and GA4 reading rules

Use when organic traffic falls on one of the user's sites (DermSense OS, EventFlow, app landing pages). Only the source's analysis recipe is kept: its hosted service, account setup and scripts are left out, and nothing from the repo is run. Definitions were checked on 2026-10-01 on the Google pages listed at the end.

**Data:** if the Windsor.ai connector is enabled and exposes Search Console or GA4 for the property, pull through it, read only. Otherwise ask the user for exports for both periods: Search Console Performance by query, page, country, device and search type, plus query and page together for cannibalisation; GA4 Traffic acquisition and Landing page reports. The Search Console table shows at most 1,000 rows; the Search Analytics API returns up to 25,000 rows per request with paging; to keep more than 16 months, pull through the API or the bulk data export and store the data. Similarweb (connected, estimates, costs credits) only answers whether competitors or the category moved at the same time.

## 1. Reading rules

1. Search Console metrics: click, impression, CTR = clicks / impressions, average position = the site's topmost position in results, averaged across queries.
2. The chart is always aggregated by property; the Pages table by page, so page totals can differ from the chart. Anonymized rare queries are missing from the query table but included in chart totals, so query rows fall short of the total.
3. Freshness: Search Console data usually arrives in 2 to 3 days, the newest days are preliminary, and days are labelled in Pacific Time. GA4 processing takes 24 to 48 hours. Leave the last 3 days out of both periods.
4. Never average averaged rates: CTR = sum of clicks / sum of impressions; position = impression-weighted mean; engagement rate = engaged sessions / sessions. Never the mean of daily, per-page or per-query rates.
5. Keep sources apart: a Search Console click is not a GA4 session; GA4 key-event credit depends on its reporting attribution model; ad platforms count their own conversions with their own windows. Show them side by side with definitions; never add or blend them (reconciling channels: `z2o-pazarlama:paid-ads`, attribution.md).
6. Every number carries property, period, comparison period, filters and time zone. Separate observed facts, inferences and recommendations; a ranking change is evidence, not proof of a cause.

## 2. Frame the drop

1. Name the metric (Search Console clicks, GA4 organic sessions or key events) and the day it started.
2. Compare full, equal periods with the same weekdays: the last 28 complete days against the 28 before, and against the same days a year earlier. Open the 16-month view for yearly patterns.
3. Rule out data problems: Search Console's data anomalies page, GA4 tag or consent changes, release dates.
4. Check outside events: Google Search Status Dashboard (Ranking incidents such as core and spam updates, with dates), migrations and redesigns, CMS deploys, demand in Google Trends.

| Pattern | Likely cause | Check |
|---|---|---|
| Sudden, site-wide | Technical, security or manual action | Page indexing, Security issues and Manual actions reports; robots.txt; noindex |
| Gradual, site-wide, starting with an update | Algorithmic | Which page types lost; content quality |
| One section | Template, intent or internal links | Step 7 below |
| A set of queries | SERP change, competitor, seasonality | Steps 4 and 5 below |

## 3. Split the drop

| Adım | Kesit | How | Reads as |
|---|---|---|---|
| 1 | Search type | Web, image, video and news separately; Discover and Google News have their own reports | Drop outside web search |
| 2 | Brand | Query contains a brand term, case-insensitive: DermSense, DermSense, EventFlow, EventFlow, misspellings and product names from the entity file; recompute sums per segment | Branded drop = demand or reputation; non-branded = SEO; size opportunities on non-branded only |
| 3 | Position band | 1-3, 4-10, 11-20, 21+; clicks and impressions per band in both periods | Where the loss sits |
| 4 | Losing queries | Queries in both periods with more than 5 clicks before; flag a click loss above 30%; sort by absolute clicks lost | The short list to explain |
| 5 | CTR vs position | Table below, per losing query | Ranking loss or SERP change |
| 6 | Losing pages | More than 10 clicks before and a loss above 20%; list each page's losing queries | Which page to fix |
| 7 | Sections | Group URLs by path (/blog/, /pricing/, /tr/), recompute CTR and weighted position | Template or section problems |
| 8 | Device, country | Mobile against desktop; Türkiye against other countries | Mobile UX, local competition, hreflang |

| Position | Impressions | CTR | Likely cause | Next step |
|---|---|---|---|---|
| Worse | Down | Similar | Lost ranking | Intent fit, content depth, links; compare with update dates |
| Same | Same | Down | SERP changed: AI Overviews or AI Mode, new features, rewritten title | Generative AI performance report in Search Console; the live SERP; title and description test |
| Same | Down | Same | Less demand | Year over year, Google Trends |
| Better | Up | Down | Mix: new low-position queries | Compare the same query set, not totals |

Compare a query's CTR with the site's own CTR in the same position band, computed from sums, not with generic CTR curves.

## 4. Cannibalisation: several pages for one query

Find it in the query and page rows: queries with two or more pages and at least 100 impressions together. The candidate winner has the best position (tie: more clicks). If every competing page sits in the top 5 within 2 positions of the others, the site holds more of the results: keep both and monitor.

| Durum | Karar |
|---|---|
| Same intent, one page clearly stronger in position, clicks and conversions | Merge useful content into it, 301 the other page to it, update internal links |
| Same intent, but the weaker page holds the conversions or backlinks | Keep the URL with the better intent fit, move the best content there, 301 the other |
| Different intents (a guide against a pricing page) | Keep both; separate titles and H1s; link the guide to the product page with descriptive anchor text |
| Variants of one page (parameters, trailing slash, protocol) | rel=canonical or a 301 |

Redirects and rel=canonical are strong canonical signals; a sitemap entry is weak. the user approves every merge and redirect; re-check the query after the next full 28 days.

## 5. GA4 reading

| Kavram | Definition | Use |
|---|---|---|
| Engaged session | Longer than 10 seconds, or has a key event, or 2 or more page or screen views | Engagement rate = engaged sessions / sessions; bounce rate = share of sessions not engaged |
| Traffic acquisition | Session-scoped dimensions (Session source, Session default channel group) | Organic sessions over time |
| User acquisition | First-user dimensions | Where new users first came from |
| Key events by Source or Medium | Event-scoped; follow the reporting attribution model (data-driven by default) | Conversion credit; changing the model does not change session or first-user dimensions |
| Lookback window | Defaults: 30 days for first_open and first_visit, 90 days for other key events | State model and window next to every conversion number |
| Search Console in GA4 | Google organic search queries and traffic reports; up to 16 months; data arrives 48 hours after Search Console collects it | Landing pages with engagement next to clicks |

Before trusting detail rows, check the report's notices for thresholding or sampling and look for an "(other)" row.

## 6. Output

A Turkish report: Özet (3 to 5 lines: what fell, where, the likely cause and how sure), one table per cut used, numbered actions (owner, effort, expected effect, re-check date), "Şimdilik bırakılanlar" (2 or 3 things seen but not prioritized), "Veri notları" (periods, filters, anonymized share, freshness, estimates). Fixes continue in SKILL.md (technical, on-page), [content-brief.md](content-brief.md) and [site-architecture.md](site-architecture.md).

## Checked on 2026-10-01

- Search Console: https://support.google.com/webmasters/answer/7042828 (metrics, aggregation), https://support.google.com/webmasters/answer/7576553, https://support.google.com/webmasters/answer/17010575 (anonymized queries, 1,000 rows, freshness, Pacific Time)
- Search Console: https://support.google.com/webmasters/answer/17011259 (page aggregation), https://support.google.com/webmasters/answer/17011165 (comparisons), https://support.google.com/webmasters/answer/6211453 (data anomalies), https://support.google.com/webmasters/answer/16984139 (generative AI report)
- Search Console API: https://developers.google.com/webmaster-tools/v1/searchanalytics/query (row limit, search types), https://support.google.com/webmasters/answer/9216516 (Discover report)
- Traffic drops: https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops, https://status.search.google.com/, https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
- GA4: https://support.google.com/analytics/answer/12195621 (engagement), https://support.google.com/analytics/answer/10597962 (attribution settings), https://support.google.com/analytics/answer/11080067 (dimension scopes)
- GA4: https://support.google.com/analytics/answer/11198161 (freshness), https://support.google.com/analytics/answer/10737381 (Search Console in GA4, 16 months)
