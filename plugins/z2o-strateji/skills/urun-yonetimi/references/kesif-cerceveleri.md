<!-- adapted from https://github.com/phuryn/pm-skills @ main (8607e3b) pm-product-discovery/skills/opportunity-solution-tree/SKILL.md, pm-product-discovery/skills/identify-assumptions-new/SKILL.md, pm-product-discovery/skills/identify-assumptions-existing/SKILL.md, pm-product-discovery/skills/prioritize-assumptions/SKILL.md, pm-product-discovery/skills/brainstorm-experiments-new/SKILL.md, pm-product-discovery/skills/brainstorm-experiments-existing/SKILL.md, pm-product-discovery/commands/discover.md, pm-execution/skills/prioritization-frameworks/SKILL.md, pm-go-to-market/skills/beachhead-segment/SKILL.md (MIT) -->

# Keşif çerçeveleri: fırsat ağacı, varsayım haritası, deney kartı, köprübaşı segmenti

Fills what [product-discovery.md](product-discovery.md) and [continuous_discovery_canon.md](continuous_discovery_canon.md) leave open: scoring opportunities, rating assumptions by importance and evidence, writing an experiment that can fail, and choosing the first segment. Read the entity file first (Context note in SKILL.md) and prefill what it says. Ask the user only for the rest: one grouped single-select prompt of 2 to 3 questions per stage, each with a "Başka: yaz" option.

## 1. Fırsat-çözüm ağacı: puanlama ve şablon

The structure and the lint rules (O1 to O5) are in product-discovery.md and SKILL.md. Add these steps:
1. Root: one outcome with today's value, target and date. Two outcomes mean two trees.
2. Opportunities: 3 to 7, from evidence only, in the customer's voice ("... yaparken zorlanıyorum", "Keşke ... yapabilsem"), each with its source (interview no, ticket, metric). A feature name is a solution, never an opportunity.
3. Score: Fırsat skoru = Önem × (1 - Memnuniyet), both 0 to 1 (Dan Olsen). Target the top 2 to 3. The survey-based ODI variant is in [product_operating_model.md](product_operating_model.md).
4. Solutions: at least 3 per target opportunity, one each from the product, design and engineering angle (the linter's floor is 2).
5. Experiments: 1 to 2 per promising solution, each written as the card in section 3.
6. Before the tree drives a roadmap, write it in the shape of `assets/sample_ost.json` and run `python3 <skill-dir>/scripts/ost_linter.py --input ost.json`; exit 2 means fix it first.

```
Sonuç: <metrik> <bugün> → <hedef>, <tarih>
├─ F1 "<müşterinin sözü>" · kaynak: G3, G7 · Önem 0,8 · Memnuniyet 0,3 · Skor 0,56 · HEDEF
│  ├─ Ç1 <çözüm> → Kart 1
│  ├─ Ç2 <çözüm> → Kart 2
│  └─ Ç3 <çözüm>
└─ F2 "<müşterinin sözü>" · kaynak: G5 · Skor 0,21
```

Sorular:
1. "Bu ağaç hangi tek sonuca hizmet ediyor?" (a) Aktivasyon veya elde tutma (b) Gelir veya dönüşüm (c) Pilot başarısı (d) Başka: yaz
2. "Fırsatların kanıtı nereden geliyor?" (a) Görüşme notları (b) Destek kayıtları veya mağaza yorumları (c) Kullanım verisi (d) Henüz yok. If (d), stop and plan interviews with [research-methods.md](research-methods.md).

## 2. Varsayım haritası: önem ve kanıt

1. Sweep from three seats: product (demand, willingness to pay, competition), design (first use, onboarding, cognitive load), engineering (build or buy, integration, scale, unit cost).
2. Sort into the four product risks: Değer (they want it and keep using it), Kullanılabilirlik (they can figure it out), Yaşayabilirlik (we can sell, price, support, finance it and keep it compliant), Yapılabilirlik (we can build and run it). For a new product add: Pazara çıkış (channel, message, timing), Etik (should we at all; camera images and children's data go to `z2o-uyum:kvkk-gdpr` and `z2o-uyum:eu-ai-act`), Strateji (can others copy it), Ekip (right people and tools, will they stay).
3. Write each as a sentence that can be false: who does or pays what, under which condition. "Butikler bunu ister" is untestable; "Ayda 20'den fazla provası olan butiklerin en az yarısı ilk ayın sonunda aylık ücreti öder" is testable.
4. Score Önem 1 to 3 (if false: 3 the plan dies, 2 major rework, 1 small adjustment) and Kanıt 0 to 3:

| Kanıt | Ne sayılır |
|---|---|
| 0 | Opinion: ours, the team's, an investor's, a report about someone else's product |
| 1 | Stated interest: "ilginç", survey answers, waitlist, likes, an LOI without price or volume |
| 2 | Behaviour or a non-cash commitment: an observed workaround, a specific past instance told in an interview, pilot time or data access granted, an LOI with price and volume |
| 3 | Money or real usage: paid pilot, deposit, pre-order, signed contract, retained usage data |

5. Act by quadrant:

| | Kanıt 0-1 | Kanıt 2-3 |
|---|---|---|
| Önem 3 | İnanç sıçraması: test now, before any build | Proceed and watch the metric |
| Önem 1-2 | Defer; test later only if cheap | Write it down |

6. If an assumption matters little and is expensive to test, drop the part of the plan that needs it instead of testing it. Carry at most 3 leap-of-faith assumptions to section 3. To rank a long list with the existing script, write `assumption,category,risk,certainty` rows (risk = Önem/3, certainty = Kanıt/3, category desirability for Değer) and run `python3 <skill-dir>/scripts/product-discovery/assumption_mapper.py <dosya>.csv`.

| No | Varsayım (yanlışlanabilir) | Kategori | Önem 1-3 | Kanıt 0-3 | Mevcut kanıt ve kaynak | Karar |
|---|---|---|---|---|---|---|

Sorular:
1. "Hangisi yanlışsa plan tamamen çöker?" (a) V1 (b) V2 (c) V3 (d) Başka: yaz
2. "Bunun için elimizdeki en güçlü kanıt hangisi?" (a) Para veya imza (b) Gözlenen davranış (c) Söz, anket veya ilgi (d) Yok

## 3. Deney kartı: en riskli varsayımı test et

Pick the method from the risk-to-test map in `z2o-strateji:yonetim-danismani` (idea-roast reference, cheapest test canon). This section adds the card and its rules.
1. Write an XYZ hypothesis (Alberto Savoia): "Y'nin en az %X'i Z yapar." Y is a specific group you can reach; Z is a behaviour you can count. Fix X before the test.
2. Choose by product state:

| Durum | Yöntemler |
|---|---|
| Yeni ürün | Landing page or smoke test, explainer video, e-mail campaign, waitlist with deposit or pre-order, concierge (manual) MVP |
| Mevcut ürün | Prototype task test (first click, task success), fake door or feature stub, technical spike, Wizard of Oz, A/B test in production with risk limits |
| Az müşterili B2B | Paid pilot with written success criteria, LOI with price and volume, design-partner agreement, manual delivery for 1 to 3 accounts |

3. Skin in the game: count the money, time or reputation the other side puts in, not opinions. Prefer your own data to others' data (market reports, analogies): the market for someone else's idea says little about yours.
4. Set the pass threshold, the kill threshold, the time box and the cost cap before starting. No threshold, no test.
5. Few accounts: no significance test; use pre-committed counts ("8 butikten en az 3'ü depozito öder"). With real traffic, sample size and significance come from `z2o-pazarlama:buyume-deneyleri`.
6. Test responsibly: a production test must not put users, customer relationships or personal data at risk; write the safeguard on the card.
7. Afterwards, log the result in `discovery_log.json` (discovery loop in SKILL.md) and decide against the thresholds set in step 4.

| Alan | İçerik |
|---|---|
| Varsayım | No and sentence from section 2 |
| Hipotez | Y'nin en az %X'i Z yapar |
| Yöntem, metrik | |
| Geçme eşiği / öldürme eşiği | |
| Süre, maliyet sınırı, koruma önlemi | |
| Sonuç ve karar | Devam / Değiştir / Bırak |

Sorular:
1. "Bu testte karşı taraf neyi ortaya koyacak?" (a) Para veya depozito (b) Zaman: pilot, kurulum, veri erişimi (c) İtibar: referans, iç sponsor (d) Sadece görüş. Answer (d) means change the method.
2. "Teste ne kadar süre ayırabiliriz?" (a) 1 hafta (b) 2 hafta (c) 4 hafta. If it needs more than 4 weeks, test a bigger lever.

## 4. Köprübaşı segmenti (beachhead)

The smallest segment you can win and use as a reference: it proves fit and opens the next one (Geoffrey Moore). To size or filter candidates first, use `z2o-core:arastirma` (market research reference, segmentation scorer).
1. List 3 to 5 candidates, absurdly specific: sector, size, role, region, use case ("Ankara'da ayda 20'den fazla provası olan gelinlik butikleri", not "butikler").
2. Score each 1 to 5 and cite the evidence:

| Ölçüt | 5 means |
|---|---|
| Yakıcı acı | Daily, costly pain; the current workaround is expensive or fragile; it is getting worse |
| Ödeme isteği | Budget exists, ROI is clear, the buyer controls the budget, no free fix fully satisfies |
| Kazanılabilir pay | Fragmented or complacent rivals, a clear edge, our own access or channel; most of the segment winnable in 3 to 18 months |
| Tavsiye gücü | Buyers talk to each other (associations, groups, events) and to the next segment |

3. Gate: Yakıcı acı or Ödeme isteği at 2 or below drops the segment whatever its total.
4. Pick the highest total that passes; on a tie, take the faster path to first revenue and the better reference for the next segment.
5. Validate the four scores with about 10 interviews in the chosen segment (for B2B, with decision makers) before committing money; mark unvalidated scores "doğrulanmadı".
6. Commit a 90-day acquisition plan for the beachhead and name the adjacent segment it opens. Do not spread to the next segment before the beachhead is clearly won (the source's bar of about 60% share is a heuristic, not a fact).

| Segment | Yakıcı acı | Ödeme isteği | Kazanılabilir pay | Tavsiye gücü | Toplam | Kanıt | Sonraki segment |
|---|---|---|---|---|---|---|---|

Sorular:
1. "Hangi adayda bugün ödeyen ya da bütçe ayırmış biri var?" (a) S1 (b) S2 (c) S3 (d) Hiçbiri
2. "Bu segmente kendi kanalımızla ulaşıyor muyuz?" (a) Evet, doğrudan ilişki var (b) Ortak veya bayi üzerinden (c) Hayır, soğuk satış

## Çıktı

Write in Turkish, bottom line first, then the tree, the assumption table, the experiment cards, the segment table when relevant, and one decision rule per card ("geçerse ..., geçmezse ..."). Mark unverified numbers. Next steps: a PRD with [write-spec.md](write-spec.md); a GO, RESHAPE or KILL verdict on a whole idea with `z2o-strateji:yonetim-danismani` (idea-roast reference).
