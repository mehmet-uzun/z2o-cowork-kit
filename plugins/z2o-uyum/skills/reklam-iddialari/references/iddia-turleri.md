<!-- adapted from https://github.com/anthropics/claude-for-legal @ main (4a6c651) product-legal/skills/marketing-claims-review/SKILL.md (Apache-2.0) -->
# Claim types, evidence standards and risk scale

These are structural patterns. Whether a phrase is a problem depends on the market rules ([tr-mevzuat.md](tr-mevzuat.md), [ab-mevzuat.md](ab-mevzuat.md)), the evidence on file and the audience. Classify first, then decide. A rule earns a place in the review only when it maps to a quoted claim.

## Base types (one per claim)

| Type | Recognise it (EN / TR) | Evidence needed | Fix pattern |
|---|---|---|---|
| Abartı (puffery, abstract) | "You'll love it", "revolutionary", "yepyeni bir deneyim", "harika" | None, as long as no reader would take it literally ([ab-mevzuat.md](ab-mevzuat.md): UCPD Art. 5(3), Reg. 655/2013) | Keep. Check that it does not hide a factual claim ("en hızlı" is not puffery) |
| Somut (specific factual) | numbers, counts, durations, percentages: "10.000 kullanıcı", "haftada 5 saat kazandırır" | Data that matches the exact wording: who measured, when, sample, method, definition of the metric | State the measured figure with its basis ("pilotta, 12 butikte, Mart 2026") |
| Karşılaştırmalı (comparative) | "X'ten hızlı", "rakiplerden ucuz", "eski yöntemlere göre", a competitor's look-alike product in the visual | Head-to-head data on products for the same need, representative features, same conditions; in Türkiye a report from a university or an accredited or independent lab, and no competitor names ([tr-mevzuat.md](tr-mevzuat.md)) | Compare with a category ("manuel takip", "kağıt form") with data, or show your own feature and let the reader compare |
| İma (implied) | "Finally, a safe alternative" (others are unsafe), "built for clinics" (medical-grade), customer logos under "Trusted by" (endorsement), white coats, lab scenes, before and after photos | The same as if it were stated outright | Say the true thing explicitly; remove or caption the visual that implies more |
| Mutlak (absolute) | "asla", "her zaman", "%100", "hatasız", "garanti", "tek", "ilk", "en", "Doesn't guess" | One counterexample makes it false; "garanti" creates a warranty | A measured figure, "çoğu", "genellikle", or a real guarantee with written terms |

## Special classes (add every one that applies)

| Class | Triggers (EN / TR) | What the evidence must show | Watch for |
|---|---|---|---|
| Sağlık veya tıbbi | treats, cures, heals, diagnoses, prevents; "tedavi eder", "iyileştirir", "ağrıyı geçirir", "teşhis", "hastalık", "uykusuzluğa son" | Usually cannot be fixed with evidence: a non-medical product should not make disease claims at all | Software that diagnoses, monitors or predicts disease can become a medical device through its marketing (MDR flag in [ab-mevzuat.md](ab-mevzuat.md)); a false claim that a product cures illness is always unfair in the EU, and health statements follow sector rules in Türkiye ([tr-mevzuat.md](tr-mevzuat.md)). Escalate, do not rewrite into a softer medical claim |
| Kozmetik etkinlik | "kırışıklıkları azaltır", "24 saat nem", "dermatolojik olarak test edilmiştir", "hipoalerjenik", "... içermez", "%100 doğal" | Studies on the finished product (instrumental, clinical or consumer perception), relevant to the exact benefit; ingredient at an effective concentration; claim wording no stronger than the result | Ingredient studies presented as product results; "approved by" claims; a legal requirement presented as a benefit ([ab-mevzuat.md](ab-mevzuat.md), [tr-mevzuat.md](tr-mevzuat.md)) |
| Çocuk | CTAs addressed to children, "annene aldır", "her bütçeye uygun", "sadece 49 TL", "sınıfın en iyisi ol" | Usually a wording problem, not an evidence problem | Pressure on parents through children, peer superiority, unrealistic expectations, profiling-based targeting of children ([tr-mevzuat.md](tr-mevzuat.md), [ab-mevzuat.md](ab-mevzuat.md)) |
| Bilimsel veya test | "klinik olarak kanıtlanmış", "bilimsel çalışmalarla", "30+ hakemli çalışma", "laboratuvar testli", "dermatolog onaylı" | The studies themselves; that they concern this product and this benefit, or are clearly presented as concerning the method; date, funding, sample, significance | Evidence for the method presented as evidence for the product; distorted quotes; scientific vocabulary without a scientific basis |
| Çevresel | "çevre dostu", "yeşil", "karbon nötr", "sürdürülebilir", "doğa dostu sunucular" | Which lifecycle stage, measured how, certified by whom | Generic terms without specification; whole-company claims based on one activity; offsetting-based neutrality ([tr-mevzuat.md](tr-mevzuat.md), [ab-mevzuat.md](ab-mevzuat.md)) |
| Yapay zeka yeteneği | "doğru", "hatasız", "insan gibi anlar", "kişiselleştirilmiş", "gerçek zamanlı", "Doesn't guess", "AI-powered" | Evaluation on representative data: metric (accuracy, precision, recall), dataset, conditions, date, known failure modes; the feature is live in the shipped product | Accuracy on a lab set sold as accuracy in the field; roadmap features; AI-generated people or voices in the ad itself: labels in Türkiye ([tr-mevzuat.md](tr-mevzuat.md)), AI Act duties through `z2o-uyum:eu-ai-act` |
| Fiyat veya indirim | "%50 indirim", "ücretsiz", "sadece bugün", "son 3 yer", "en ucuz" | Price history for the reference period (10 days in Türkiye, 30 days in the EU: [tr-mevzuat.md](tr-mevzuat.md), [ab-mevzuat.md](ab-mevzuat.md)), the real end date, stock, the full price after a free trial | Inflated reference prices, "free" trials that auto-renew without clear terms, false urgency |
| Tanıklık veya etkileyici | user quotes, star ratings, expert endorsements, influencer posts, customer logos, "as seen on" | The person is real, used the product, said it, gave written consent, and any benefit is disclosed; reviews come from verified purchasers | Health statements shown as coming from doctors, dentists or pharmacists in Türkiye; AI copies of real people; staff posing as customers ([tr-mevzuat.md](tr-mevzuat.md), [ab-mevzuat.md](ab-mevzuat.md)) |

## Evidence quality check

For every claim marked somut, karşılaştırmalı, bilimsel or yapay zeka:

1. Does it measure exactly what the copy says: same product and version, same population, same conditions, same metric?
2. Who produced it (internal team, customer, university, accredited or independent lab), and could it be handed to the Reklam Kurulu or an EU authority on request?
3. Is it current at the time of publication? Has the product, model or price changed since?
4. Sample, method and duration: size, selection, metric definition, statistical significance, coverage of the target market (skin types, age groups, languages, kitchen types).
5. Is the headline figure typical, or the best case? An atypical result needs its context next to it.
6. Can the source be shown next to the claim (footnote, link, "yöntem" page)?

## Visual and format checks

- Before and after photos: same light, angle and processing, the time between shots stated, a typical result. Retouched skin in an DermSense ad is an implied efficacy claim.
- White coats, clinic rooms and lab glassware imply medical or scientific backing: review them as claims.
- Star ratings, review counts and "as seen on" logos: source, date, verified purchasers.
- Customer and partner logos: written permission; "Kullanan markalar" claims less than "Güvenen markalar".
- Footnotes and supers: the main message must be true on its own. A footnote may not take back the main promise in Türkiye, and the EU judges the overall presentation ([tr-mevzuat.md](tr-mevzuat.md), [ab-mevzuat.md](ab-mevzuat.md)).
- AI-generated visuals: label realistic AI people. Türkiye bans an AI copy of a real person shown experiencing or recommending the product ([tr-mevzuat.md](tr-mevzuat.md)); the kit default is to use no AI copy of a real person at all.

## Risk scale

| Risk | Meaning | Typical cases |
|---|---|---|
| Yüksek | Do not publish as written | Disease, cure or diagnosis claims; false or unprovable numbers; a named competitor in a Turkish consumer ad; a direct call on children to buy or to ask parents; a promise to children of superiority over peers; undisclosed paid or gifted influencer content; fake or unverifiable reviews; an AI copy of a real person endorsing |
| Orta | Publish only after rewording or after the evidence is on file | Plausible factual or comparative claims without evidence; implied claims; absolutes; incomplete disclosures; discount reference prices not checked |
| Düşük | Can be published | Puffery; factual claims whose evidence is on file and matches the wording |

The rules behind these cases, with their URLs, are in [tr-mevzuat.md](tr-mevzuat.md) and [ab-mevzuat.md](ab-mevzuat.md). When a call is uncertain, round up and say why in one line. Over-flagging costs a minute; a missed claim costs a decision against the campaign.

## Rewrite patterns

- Absolute to measured: "hatasız analiz" becomes "ölçülen doğruluk: [figure], [dataset], [date]" only when the figure exists; otherwise "ışık ve açıyı kontrol ederek analiz eder" (what the product does).
- Outcome promise to mechanism: "stresi yok eder" becomes "günde 10 dakikalık nefes ve esneme akışları".
- Method evidence kept with the method: "Hareketle öğrenme yaklaşımı 30'dan fazla hakemli çalışmada incelendi (kaynakça)", not "kanıtlanmış uygulama".
- Comparison to category: "rakip X'ten 3 kat hızlı" becomes "kağıt ve Excel takibine göre" with the measurement, or is cut.
- Health topics: wellbeing language without disease words, and "tıbbi tanı ve tedavinin yerini tutmaz" where a reader might expect a medical effect.
- Never invent a figure. Leave the qualitative version in the copy and list the missing evidence in the fix list.
