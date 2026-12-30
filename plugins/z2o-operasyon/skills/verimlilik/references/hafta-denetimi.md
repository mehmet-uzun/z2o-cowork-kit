# Hafta denetimi: ne otomatikleşir, ne devredilir, ne bırakılır

Use this when the user asks where his time goes, what AI or automation could take over, or how to clear an overloaded list. Daily blocks are in [deep-work.md](deep-work.md), the weekly review in [weekly-review.md](weekly-review.md).

## 1. Listeyi çıkar

Build it from Calendar, Asana and sent mail when connected, otherwise from what the user tells you. One row per recurring task, not per event.

| İş | Haftada saat | Sıklık | Kaynak | Yalnız the user mi yapabilir | Yanlış giderse ne olur |
|---|---|---|---|---|---|

Mark each hour as ölçüldü (calendar) or tahmin. Show the total; if it is far from the real week, ask for what is missing before ranking.

## 2. Her işe bir karar

| Karar | Ne zaman |
|---|---|
| Bırak | Nobody would notice within a month |
| Azalt | Useful, but less often or shorter |
| Devret | Someone else can do it with a written standard |
| Otomatikleştir | Same input, same steps, a wrong result is seen before it does harm |
| Yarı otomatik | AI prepares, the user approves; default for anything sent outside |
| Kendin yap | Judgment, relationship, signature or irreversible |

Ask in this order. Automating a task that should be dropped only makes waste faster.

## 3. Sırala

```
Aylık kazanç (saat) = haftalık saat x 4,3 x devredilebilir pay - aylık kontrol süresi
Geri ödeme (ay)     = kurulum saati / aylık kazanç
```

Example: 3 hours a week, 70% transferable, 1 hour of checking a month: 3 x 4.3 x 0.7 - 1 = 8.0 hours a month. With 12 hours of set-up it pays back in 1.5 months. Show the arithmetic for each row. A row with zero or negative gain is out. Sort by payback, then move down anything where an error would reach a customer.

## 4. Yalnız birincisini tasarla

One automation at a time: trigger, steps, which steps are plain rules and which need AI judgment, approval point, what happens when a step fails, how we will see in two weeks that it works. Check first whether an existing kit command already does it (`/z2o-operasyon:toplanti-pilotu`, `/z2o-operasyon:ajan-masasi`, `/z2o-pazarlama:icerik-motoru`, `/z2o-strateji:hibe-radari`, `/z2o-strateji:pazar-nobeti`). A full spec: [automation-spec.md](automation-spec.md); risk verdict: `z2o-operasyon:operasyon`; an agent with tools: `z2o-strateji:ajan-tasarimi`. Nothing is scheduled or connected without approval.

## 5. Devir ve hayır mesajları

- **Devir:** the result wanted, by when, what good looks like, what they may decide alone, when to ask, where the material is. Do not describe every step to someone who knows the work.
- **Hayır:** the answer in the first sentence, one true reason, an alternative only if it is real. No "şu an yoğunuz" if the answer is never.
- **Erteleme:** a date and what must be true by then; otherwise it is a no.

Messages are drafts in the user's voice; he sends them.
