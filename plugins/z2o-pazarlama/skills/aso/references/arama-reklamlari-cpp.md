<!-- adapted from https://github.com/Eronred/aso-skills @ main (8de1ee1) skills/apple-search-ads/SKILL.md, skills/custom-product-pages/SKILL.md, skills/in-app-events/SKILL.md, skills/seasonal-aso/SKILL.md (MIT) -->

# Apple Ads, custom product pages, in-app events and seasonal ASO

Use for the user's subscription apps (FlowYoga, SleepSpark) when paid App Store search, custom product pages (CPP), in-app events or seasonal changes are planned. The listing audit and keyword research stay in SKILL.md and [aso-toolkit.md](aso-toolkit.md); cross-channel budgets and attribution in `z2o-pazarlama:paid-ads`. Apple renamed Search Ads to Apple Ads (searchads.apple.com redirects to ads.apple.com). Platform facts were checked on 2026-10-01 on the pages listed at the end; the source's paid keyword API steps and vendor benchmarks are left out. Claude drafts the plan; the user applies changes in Apple Ads and App Store Connect.

Ask in one grouped prompt only for what is missing: app and storefronts (Türkiye, US, others), monthly Apple Ads budget, target cost per trial and per paid subscriber, the current keyword field and default page, and a RevenueCat or App Store Connect export for trials and revenue.

## 1. How the pieces connect to the listing

| Parça | What it changes | New app version? | Feeds |
|---|---|---|---|
| Default product page | Name, subtitle, keywords (search); screenshots, description (conversion) | Yes: subtitle, description and screenshots change only with a new version; keywords sit in the version metadata | Every other piece starts from it |
| Promotional text (170 characters) | Message above the description | No, any time | Seasonal message |
| Custom product page (up to 70) | Screenshots, app previews, promotional text, optional deep link; can take keywords from the latest approved version and then replaces the default page in search for them | No; its metadata is reviewed separately | Apple Ads ad variations, Today and Search tab ads, social and e-mail links |
| In-app event | Card on the product page, in search, in Today, Games and Apps tab selections; users can ask to be notified at start | No; reviewed separately | Seasonal moments, lapsed users |
| Apple Ads | Paid slots: Today tab, Search tab, search results, other apps' product pages | No | Keyword themes, then CPPs |

Rule: one theme = one keyword cluster = one CPP = one Apple Ads ad group. A tap on an ad lands on screenshots that repeat the searched words.

## 2. Apple Ads campaign structure (Advanced)

Apple's recommended split for search results campaigns:

| Kampanya | Keywords | Match | Search Match | Note |
|---|---|---|---|---|
| Marka | App and company name, common misspellings | Exact | Off | Defend the brand |
| Kategori | Non-branded category terms ("yoga uygulaması", "evde yoga") | Exact | Off | Main growth; one ad group per theme and CPP |
| Rakip | Names of similar apps | Exact | Off | Judge on cost per trial, not installs |
| Keşif | Ad group 1: all keywords above in broad match; ad group 2: no keywords | Broad; none | Off in 1, on in 2 | Finds new terms |

1. Add every brand, category and competitor keyword as an exact-match negative in Keşif, as Apple recommends, so campaigns do not bid against each other.
2. Weekly: open Search Terms; move terms that bring trials to exact match in the matching campaign; add terms that never convert as exact negatives (campaign or ad group level).
3. One campaign per storefront when budgets or goals differ (Türkiye and US apart); Turkish and English keywords never share an ad group.
4. Bidding: Manage Bids sets a max CPT per keyword. Maximize Conversions (search results, after launch) bids automatically toward a target CPA per install and uses Search Match; Apple recommends a daily budget for at least five conversions a day and two weeks before judging. It optimizes installs, so check its cost per trial and per paid separately.
5. Exact match still matches close variants (misspellings, word order, translations); read Search Terms before calling a keyword clean.
6. Audience: customer type (all, new, returning, users of my other apps). Leave age and gender refinements off unless required: they exclude everyone with Personalized Ads turned off.
7. Apple Ads Basic (search results only, cost per install, up to 10,000 USD per app per month, no keywords) cannot run this structure.

| Ölçüt | Formula | Source |
|---|---|---|
| TTR | Taps / impressions | Apple Ads |
| CR (tap-through) | Installs / taps; installs are new downloads and redownloads within 30 days of the tap | Apple Ads |
| Deneme başına maliyet | Spend / trial starts | Apple Ads spend; trials joined to campaign and keyword through the Apple Ads Attribution API (AdServices token) in RevenueCat or the attribution tool, if it collects the token |
| Ücretli abone başına maliyet | Spend / first paid conversions of the same install cohort | Same join; read after the trial and grace periods close |

| Signal (against the account average) | Likely cause | Action |
|---|---|---|
| Low TTR on a theme | Default screenshots do not match the query | Ad variation with a theme CPP |
| High TTR, low CR | Product page does not convert | Fix the CPP; check ratings ([red-ve-puan.md](red-ve-puan.md)) |
| Good CR, few trial starts | Onboarding or paywall | `z2o-pazarlama:app-conversion` |
| Good cost per paid, low impression share | Bid too low | Raise max CPT on that exact keyword |
| Taps without installs over a full week | Irrelevant term | Exact negative |

## 3. Custom product pages

1. Pick one axis (use case or audience) and start with 2 to 4 pages; several axes split thin traffic.
2. Per page: theme, a unique keyword set, the message of the first three screenshots, promotional text, deep link target, Apple Ads ad group.
3. Search results ad groups use ad variations built from CPPs, one active custom ad per ad group; deep links in ad variations work on iOS and iPadOS 18 and later. Search tab ads can point to a CPP; Today tab ads must point to an approved CPP with iPhone assets; product page ads do not offer CPPs.
4. For organic search, assign keywords from the latest approved version only, a unique set per page; the page becomes searchable once approved and visible.
5. Judge each page against the default page in App Analytics: conversion rate, and also retention and proceeds per paying user, since a page that wins installs can lose subscribers.

| CPP (örnek) | Tema | Anahtar kelimeler | İlk ekran mesajı | Derin bağlantı | Reklam grubu |
|---|---|---|---|---|---|
| baslangic | Yeni başlayanlar | yeni başlayanlar için yoga, kolay yoga | "İlk yoga dersin 10 dakika" | Başlangıç programı | Kategori / Başlangıç |
| uyku | Uyku öncesi | uyku yogası, akşam yogası | "Yatmadan önce 15 dakika" | Akşam serisi | Kategori / Uyku |

## 4. In-app events

| Kural | Değer |
|---|---|
| Published at once; approved in App Store Connect | 10; 15 |
| Duration; promotion before start | Up to 31 days; up to 14 days before |
| Name; short description; long description | 30; 50; 120 characters |
| Card media; details page media | 16:9, at least 1920x1080; 9:16, at least 1080x1920 |
| Badges | Challenge, Competition, Live Event, Major Update, New Season, Premiere, Special Event |
| Not suitable | Repetitive daily tasks, price promotions without new content, general awareness |

1. Set the event purpose (new, active or lapsed users); lapsed-user events pair with win-back offers in `z2o-pazarlama:app-conversion` (abonelik.md).
2. In search, people who have the app see the event card and others see screenshots, so events do not replace CPP work.
3. Deep link (preferably a universal link) to the event content in the app; no URL shorteners.
4. Measure in App Analytics: downloads by event, event impressions, details page views, app opens, notification requests.

Örnek (FlowYoga, 21 Haziran Dünya Yoga Günü): name "21 Günlük Yoga Meydan Okuması" (29), short description "Her gün 15 dakika, 21 günde yeni alışkanlık" (43), badge Challenge, 1 to 21 June, promoted from 18 May, submitted early May.

## 5. Seasonal ASO

| Dönem | Neden | Araç |
|---|---|---|
| Ocak, yeni yıl | Habit and fitness searches rise | CPP, event, promotional text |
| Ramazan ve bayramlar | Routines change; dates move every year, check the calendar | Promotional text, event |
| 21 Haziran, Dünya Yoga Günü | Category moment for FlowYoga | Challenge event |
| Eylül, okula ve işe dönüş | New routines | CPP; keywords in the August release |
| Kasım indirim dönemi | Offer season | Promotional text; the offer itself in `z2o-pazarlama:app-conversion`, not as an event |

1. Keywords, subtitle, default screenshots: ship them in the release before the season; swap only weak evergreen terms, never one that already ranks; put the revert in the next release.
2. CPP and event: submit about two weeks ahead; Apple reviews 90% of submissions in under 24 hours on average, but leave room for a rejection. Point Apple Ads ad variations to the seasonal CPP and keep the default page evergreen.
3. Promotional text: change it a few days before and change it back after.
4. Expedited review is for critical bug fixes or an event-tied app still in review, never for seasonal marketing.
5. Google Play: custom store listings and promotional content, specs in [google-play-specs.md](google-play-specs.md).

## Output

A Turkish plan table: Tema | Anahtar kelime kümesi | CPP | Apple Ads kampanya ve reklam grubu | Etkinlik | Tarih | Ölçüt, then numbered actions with owner (the user or Claude) and date. Costs or benchmarks without a source are marked as unverified.

## Checked on 2026-10-01

- Apple Ads: https://ads.apple.com/app-store, https://ads.apple.com/app-store/best-practices/campaign-structure, https://ads.apple.com/app-store/best-practices/keywords, https://ads.apple.com/app-store/best-practices/maximize-conversions
- Apple Ads help: https://ads.apple.com/app-store/help/ad-placements/0081-ad-placement-options, https://ads.apple.com/app-store/help/ads/0077-create-ad-variations, https://ads.apple.com/app-store/help/ads/0085-manage-today-tab-ads
- Apple Ads help: https://ads.apple.com/app-store/help/keywords/0059-understand-keyword-match-types, https://ads.apple.com/app-store/help/keywords/0060-use-negative-keywords, https://ads.apple.com/app-store/help/ad-groups/0021-modify-audience-settings
- Apple Ads help: https://ads.apple.com/app-store/help/apple-ads-basic/0001-compare-apple-ads-solutions, https://ads.apple.com/app-store/help-glossary, https://ads.apple.com/app-store/countries-and-regions (Türkiye and US listed)
- Attribution: https://developer.apple.com/documentation/adservices
- CPP: https://developer.apple.com/app-store/custom-product-pages/, https://developer.apple.com/help/app-store-connect/create-custom-product-pages/configure-multiple-product-page-versions/
- Events: https://developer.apple.com/app-store/in-app-events/
- Product page: https://developer.apple.com/app-store/product-page/, https://developer.apple.com/help/app-store-connect/manage-app-information/upload-app-previews-and-screenshots/, https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information/
- Review: https://developer.apple.com/distribute/app-review/
