# MVP planı: kapsam, 7 günlük doğrulama, yapım, yayın

Use this to go from an idea to a dated plan. Assumptions and experiment cards come from [kesif-cerceveleri.md](kesif-cerceveleri.md); whether the idea deserves a build at all from `z2o-strateji:yonetim-danismani` (idea roast); effort in man-months from `z2o-satis:efor-kapsam`. Code is written in Claude Code.

## 1. Kapsam kesimi

Write one sentence: who does what with it, and what they do today instead. Then sort every feature:

| Özellik | Bu olmadan tek işi yapabilir mi | Elle yapılabilir mi | Karar |
|---|---|---|---|

- Only "yapamaz" and "elle olmaz" go into the MVP. The rest is written under **Bilinçli olarak yok**, with the signal that would bring it back.
- One success metric with a threshold and a date, fixed now.
- Safety, privacy and payment correctness are not features to cut. For children or cameras the KVKK work comes before the first user.

## 2. Yedi günlük doğrulama

| Gün | İş | Çıktı |
|---|---|---|
| 1 | Riskiest assumption, pass and kill thresholds | One experiment card |
| 2 | One-page message or offer, contact list | Page or letter, 30+ names |
| 3-5 | Conversations and requests for a real commitment | Notes in the customer's words, counts |
| 6 | Second round with the message changed once | Counts, before and after |
| 7 | Decision against the thresholds | Yap, değiştir or bırak, in writing |

Finding 20 people: existing contacts first, then the places where they already discuss the problem, then direct requests. Ask about the last time it happened, what they did, and what it cost; do not ask whether they like the idea. For enterprise or public customers seven days gives access and interest, not a purchase; set the threshold accordingly. Messages are sent by the user or after his approval.

## 3. Yapım planı

| Gün | Hedef | İşler | Nasıl göreceğiz |
|---|---|---|---|

- By day 2 or 3 the whole path works once, badly, with fixed data. Depth comes after.
- The riskiest technical part comes first, not last.
- The last column is something a person can watch, not "tamamlandı".
- Keep one day in five empty. When late, cut from the list; do not move the date silently.
- Data model: only the entities the single path needs. Write what is not modelled yet and which choice would be expensive to change.

## 4. Yayın listesi

| Alan | Yayını durdurur | Sonra olur |
|---|---|---|
| Ürün | Main path on a clean device, data not lost, account deletion if there are accounts | Visual polish |
| Ölçüm | The success metric is recorded and checked once by hand | Dashboards |
| Hata | Errors reach someone | Alert tuning |
| Hukuk | KVKK notice, terms, consents, store rules | Certificates not required by law |
| Ödeme | Purchase, failure and refund tested in test mode | More plans |
| Destek | An address that someone reads | Help center |
| Duyuru | One page and one message ready | Press |

Legal items are checked with `z2o-uyum:kvkk-gdpr` and a lawyer; store rules on the store's current page.

## Output

One page: sentence, MVP list, "bilinçli olarak yok", metric and threshold, dated plan, blocking items. Durations not confirmed by the person doing the work are marked "tahmin".
