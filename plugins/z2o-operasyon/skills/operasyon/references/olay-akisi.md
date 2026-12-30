# Olay akışı (incident: first hour to closing report)

Use this when something that worked for users or customers stops working, leaks or misbehaves: an app or site outage, a failed update, a device fleet or camera system down at a customer, a hacked site, a wrong AI output with consequences. It connects pieces the kit already has; it does not replace them. Live code, server and log work happens in Claude Code (`/am-commands:incident-response`) or with the developer. Here: decisions, communication, record.

## 0. First question: is data involved?

If personal data may have been seen, copied, lost or changed, open `z2o-uyum:kvkk-gdpr` now (its `references/kvkk.md` holds the notification period): the clock runs from the moment the breach is learned. Write down that moment. Do not wait for the root cause to start this track, and involve a lawyer. For a security event also use `z2o-uyum:iso27001`, incident response.

## 1. First hour

1. **Kayıt aç.** One file: `olay-YYYY-MM-DD-kisa-ad.md`. Every line: time, what was seen or done, by whom. Facts and guesses are marked separately.
2. **Etki.** Who is affected, how many, since when, what can they not do, is it growing?
3. **Seviye.**

   | Seviye | Meaning | Update rhythm |
   |---|---|---|
   | 1 | Service down for all, data or safety at risk | Every 30 to 60 min |
   | 2 | A main function or a key customer is down | Every 2 to 4 hours |
   | 3 | Partial, a workaround exists | Daily |

4. **Roller.** One person decides, one fixes, one writes to customers. In a small team one person can hold two roles, but fixing and writing should be separate.
5. **Önce durdur.** Undo the last change, switch off the feature, isolate the device. Root cause comes later. Keep evidence: copy logs and screenshots before wiping or restoring anything.
6. **Ne değişti?** Last release, configuration, certificate or domain expiry, supplier, password, traffic.

Any step that changes production, deletes data or contacts a customer needs the user's yes.

## 2. Communication

Say it before the customer does. Each message has: what happened in the customer's terms, who is affected, what they should do now, what we are doing, when the next update comes. Never a cause that is not confirmed, a promised time that is not certain, or another customer's name.

- First: "Şu saatten beri ... çalışmıyor. ... etkilenmiyor. Şimdilik ... kullanabilirsiniz. Bir sonraki bilgiyi saat ...'de vereceğiz."
- Update at the promised time even if nothing changed.
- Resolved: what works again, what the customer should check, whether anything was lost, when the report comes.

Drafts go through [customer-reply.md](customer-reply.md) tone rules; the user sends. Check the contract for service levels and notice duties before writing about compensation.

## 3. Closing

Closed only when: the function was checked from the customer's side, it stayed healthy for an agreed period, temporary fixes are listed with an owner, and customers were told.

## 4. Report, within a week

| Bölüm | İçerik |
|---|---|
| Özet | Three sentences a non-technical reader understands |
| Etki | Who, how long, what was lost; measured, not estimated |
| Zaman çizelgesi | From the log: start, noticed, decided, stopped, fixed |
| Neden | Chain of causes down to something that can be changed; no person's name as a cause |
| Ne iyi gitti, ne gitmedi | Detection, decision, communication |
| Aksiyonlar | Action, owner, date, how we will know it works. At most five |

Use `z2o-strateji:yonetim-danismani`, postmortem, for the cause analysis. Two versions: internal full, customer short (cause, effect, what changes). The customer version never blames a supplier or a person and is checked with `z2o-core:teslim-kontrolu --musteri`.

Put actions into Asana, a new or corrected [runbook.md](runbook.md) into the project folder, and a record into the memory-graph (`z2o-core:memory-graph-kayit`). Look at the actions again after 30 days: an incident that repeats means the actions were not done or were the wrong ones.
