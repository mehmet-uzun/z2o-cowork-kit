# Lansman dizisi (launch e-mail sequence)

Use this when something opens or closes on a real date: a product, a plan, a cohort, a pilot intake, a price change with a start date. For trial, onboarding and win-back use [sequence-templates.md](sequence-templates.md) and [email-types.md](email-types.md); for a price increase [price-change-sequence.md](price-change-sequence.md). The launch plan itself is in `z2o-pazarlama:marketing-strategy`.

## Before writing

Fix these; the sequence is built on them: what opens, for whom, for whom not, exact opening and closing time with time zone, what changes after closing, the main objection, the proof with permission, the page the link goes to. If nothing really changes on the closing date, there is no deadline: write an announcement and a proof e-mail, and stop.

## Sequence

| No | Gönderim | İş | İçerik |
|---|---|---|---|
| 0 | 3 to 7 days before | Hazırlık | The problem and what we learned; says something opens on the date. No link to buy |
| 1 | Opening | Duyuru | What it is, who it is for, what it costs, one link |
| 2 | Day 2 or 3 | Kanıt | One customer's story, chosen because they resemble the reader |
| 3 | Middle | Soru ve itiraz | The 3 to 5 questions people actually asked, answered honestly, including who should not buy |
| 4 | 24 to 48 h before closing | Son tarih | What ends, when, what happens after; main objection in two lines |
| 5 | Closing day | Son çağrı | Short: who should join, who should skip, link, closing time |
| 6 | After closing | Kapanış | To buyers: what happens next. To the others: a useful resource, no guilt |

A small list or a B2B audience usually needs only 1, 2, 4 and personal messages. More e-mails are not better; each needs its own job.

## Rules

- Buyers leave the sequence at once and never receive e-mails 4 and 5. Set the exit condition before the first send.
- The deadline is kept. An extension teaches the list to wait; if one is unavoidable, say why.
- One link target per e-mail. Subject lines say what is inside; no "Re:" tricks.
- Let people opt out of this launch without leaving the list.
- Permission: only people who agreed to receive marketing. In Türkiye, Law 6563 and İYS; check before sending.
- Price, discount and "ilk", "tek" claims go through `z2o-uyum:reklam-iddialari`.
- Drafts only. the user approves the list, the dates and the send.

## Measure

Decide before opening: sales or applications as the goal; clicks per e-mail and replies as diagnosis; unsubscribes as the limit. Open rates are unreliable because mail clients preload images. After closing write three lines: which e-mail produced the decisions, which question kept coming, what to change next time.

## Done when

Every e-mail has one job, one link and a send time; dates agree across e-mails and the page; the exit condition is defined; every claim and quote has a source and permission; `z2o-core:teslim-kontrolu` ran on the file.
