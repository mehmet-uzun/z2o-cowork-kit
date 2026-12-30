<!-- adapted from https://github.com/Founders-Edge/toolkit @ main (f1b8711) plugins/foundersedge-toolkit/skills/deck-review/SKILL.md (MIT) -->

# Sunum incelemesi (pitch deck review)

Reviews a pitch deck before it goes to an investor: read the actual file (.pptx or .pdf), never a description of it; run two gates, score the rubric, and return a verdict with a numbered fix list. Board and update decks follow the structure in SKILL.md instead.

## Inputs

Ask in one grouped single-select prompt only for what is missing:

- Company and product (VentureCo Wellness Teknoloji Ticaret A.Ş. or RetailAI Teknoloji San. Tic. A.Ş.; never mix their numbers)
- Stage, round size and instrument
- Investor type: Turkish angel or VC, foreign VC, corporate or strategic investor
- Deck language, and the financial model file (needed for section 10)

## Gates

| Kapı | Check | Result |
|---|---|---|
| Yapı | Can this investor invest directly in a Turkish A.Ş., or does it expect a holding or flip structure? Ask the investor early; structure questions go to the avukat (`z2o-uyum:sozlesme-hukuk` for documents). | Geçti / Sorulacak / Engel |
| Ölçek | Venture scale: name 1 to 3 comparable companies that reached roughly 100M USD revenue or a 1B USD valuation; price × reachable customers gives a credible path there; margins compound like software rather than growing linearly with people or hardware. | Geçti / Zayıf / Engel |

State the scale verdict plainly: a good business that is not venture scale should hear that before the meeting, not in it.

## Rubric

Score each section 0 (yok), 1 (zayıf) or 2 (güçlü) and cite the slide.

| No | Bölüm | What a 2 looks like |
|---|---|---|
| 1 | Hikâye | One-sentence purpose; problem, solution, why now, traction, ask in that order; the key message is clear by slide 3; one message per slide |
| 2 | Problem | Who hurts, how much, with evidence (interviews, data); not "they lack our product" |
| 3 | Çözüm | What it does in one sentence a non-expert gets; demo or screenshots; no stacked adjectives ("AI-powered, next-gen") |
| 4 | Pazar | Bottom-up size (price × reachable units) with dated sources and a top-down cross-check; method in `z2o-strateji:hibe-basvurusu` references/pazar-buyuklugu.md |
| 5 | Çekiş | Time series, not snapshots; every metric defined as in [yatirimci-guncellemesi.md](yatirimci-guncellemesi.md); paid and unpaid pilots, contracts and LOIs kept apart |
| 6 | İş modeli | Who pays, price, gross margin, CAC and payback (`z2o-strateji:saas-metrics`); hardware and software margins shown separately |
| 7 | Rekabet | Named competitors and the status quo, compared on criteria customers use; never "rakibimiz yok" |
| 8 | Ekip | Names, roles, one credibility marker each, why this team; key hires; with a single founder, the build, sell and scale doubts answered |
| 9 | Talep ve fon kullanımı | Amount, instrument, use of funds in % by bucket, the milestones the money buys, months of runway |
| 10 | Finansal tutarlılık | Every number matches the model (`z2o-strateji:financial-model`): same period, same currency, FX rate and date for TL figures |
| 11 | Temel bilgiler | Contact name and e-mail, date and version on the deck, Gizli marking when needed |
| 12 | Biçim | About 12 to 20 slides at seed; readable at a glance; detail in the appendix |

Verdict from the total (out of 24), checked in this order:

- Hazır değil: total below 14, or a gate marked Engel
- Düzeltme gerekli: total 14 to 19, any section at 0, or a gate marked Sorulacak or Zayıf
- Gönderilebilir: everything else (20 or more, no section at 0, both gates Geçti)

## Misses to check (Turkish decks)

1. TL growth with no FX rate or inflation context; foreign investors think in USD or EUR.
2. Grants (TÜBİTAK, KOSGEB, EU) shown as revenue or traction instead of non-dilutive funding.
3. A patent application written as a patent; say pending and give the TÜRKPATENT status.
4. Downloads or registrations shown as users; define active.
5. Customer or pilot logos used without permission, or a customer's name shown to its competitor.
6. Teknokent incentives shown as permanent margin instead of a separate line with their conditions.
7. VentureCo and RetailAI numbers mixed on one slide.
8. A number that differs between slides, or between the deck and the model.

## Output

Write the review in Turkish unless the user asks otherwise:

1. Header: company, date, deck version; Karar (Gönderilebilir, Düzeltme gerekli or Hazır değil) with one paragraph on why.
2. Kapılar: one sentence per gate; the scale gate names its comparables.
3. Puan tablosu: Bölüm | Puan | Slayt | Gerekçe, and the total out of 24.
4. Düzeltme listesi, numbered and ordered by impact, each item "Slayt N: sorun. Düzeltme: ne yapılacak." Gate failures come first.

## High-stakes decks

For a lead investor meeting, the final deck of a round or a foreign VC partner meeting: after the fixes, run the Çapraz Göz protocol (`z2o-core:teslim-kontrolu`, references/capraz-goz.md) and ask the reviewer agent `z2o-core:hakem-yatirimci` for an independent investor read; merge its findings into the fix list, then run `z2o-core:teslim-kontrolu` before the deck is sent.

Not legal or investment advice: structure and entity notes are questions for the avukat.
