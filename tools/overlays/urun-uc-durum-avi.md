# Uç durum avı (edge case hunt)

Use this on a written spec, PRD, user story or flow before development or a quote: find what an engineer, a tester or a real user will run into, and propose a decision for each. For attacking the idea or strategy itself use `z2o-strateji:yonetim-danismani`, red team.

## Sweep

Go through the spec once per row. Skip a row only by writing "geçerli değil".

| Alan | Ask |
|---|---|
| Girdi | Empty, very long, wrong type, duplicate, Turkish characters (ı, İ, ş), pasted text, zero, negative |
| Durum | First use, no data yet, half finished, already done, cancelled, expired |
| Zaman | Two people at once, double tap, late arrival, midnight, time zone, daylight saving in other countries |
| Yetki | No permission, permission removed midway, shared device, child account, former employee |
| Bağlantı | Offline, slow, drops in the middle, comes back after a day |
| Dış sistem | Supplier down, changed answer, limit reached, payment approved but no reply |
| Para | Refund, partial refund, currency, tax, price changed during purchase |
| Veri | Deletion request, export, old records after a change, migration |
| Donanım | Power cut, blocked or dirty camera, heat, no light, full disk, wrong clock |
| Yapay zekâ | Low confidence, wrong but confident, unseen case, harmful input, no answer |
| İnsan | Misreads the text, presses back, does steps in another order, tries to cheat |

Also mark every sentence in the spec that two developers could build differently ("hızlı", "gerekirse", "uygun kullanıcı"), and every rule that conflicts with another.

## Output

| No | Durum | Bugünkü spec ne diyor | Olasılık | Zarar | Önerilen karar | Kim karar verir |
|---|---|---|---|---|---|---|

- Order by harm times likelihood; money, data loss, safety and children come first.
- The proposed decision is concrete: what the user sees, what the system stores. "Hata gösterilir" is not a decision.
- "Bu sürümde desteklenmez" is a valid decision if the user is told.
- At most 15 rows in the main table; the rest in a short list. A list nobody reads protects nothing.
- Do not invent product behavior. If the spec is silent, write "belirtilmemiş".

Then move accepted decisions into the spec as testable acceptance criteria ([write-spec.md](write-spec.md)), and tell the user which ones change the effort (`z2o-satis:efor-kapsam`).
