---
name: memory-graph-kayit
description: "Records decisions, deliveries, and rules into .z2o-cowork/memory (session, log, entities). TR: memory-graph yaz, oturumu kaydet."
metadata:
  kit: z2o-cowork-kit
  owner: the maintainer
---

# memory-graph kaydı

The memory-graph at `.z2o-cowork/memory/` is the user's canonical memory. Unified instructions v5 (Cowork item 5) say: after a significant event (decision, delivery, new rule) write it without waiting for approval. This skill is the procedure. The rules live in `memory-graph/SCHEMA.md`; a fallback copy is in [references/SCHEMA.md](references/SCHEMA.md).

## Before writing

1. Confirm access: the `.z2o-cowork` folder must be connected (device tools, path `.z2o-cowork`). If it is not, say so once and do not write anywhere else. Never write to another .z2o-cowork copy.
2. Read `SCHEMA.md` if you have not in this session, then the top of `log.md` and any session file already written in this session.
3. Decide what changed: a new session note, an update to this session's note, and which entity files carry facts that changed permanently.

## Step 1: session note

- Path: `sessions/YYYY-MM-DD_<kisa-ad>.md`, lowercase ASCII slug with hyphens. One file per session; later events in the same session update it.
- Template:

```markdown
# Session: <Başlık>
**Tarih:** YYYY-MM-DD · **Tür:** <iş türü> · **Çıktı:** <dosya yolları ya da bağlantılar>

## Özet
- <ne istendi, ne yapıldı, sonuç>

## Kararlar
- <kullanıcının kararları, tarihli>

## Açık konular
- <bekleyen onaylar, doğrulanacaklar>

## Süreç dersleri
- <isteğe bağlı: bir dahaki sefere farklı yapılacaklar>
```

## Step 2: log entry

Add at the top of the dated entries in `log.md` (newest first):

```markdown
### YYYY-MM-DD · <Başlık>
- Oturum: [<kısa ad>](sessions/YYYY-MM-DD_<kisa-ad>.md)
- <3 ila 5 madde: karar, çıktı, açık konu>
```

If `log.md` does not exist yet (graph not migrated), add the entry at the top of the dated entries in `index.md` and mention that the log split is pending.

## Step 3: entity updates

- Update only facts that changed permanently (status, pricing decision, customer status, canonical name). Edit the line; keep history as "(önceden ...)" when it matters.
- If the event does not change a permanent fact, leave entity files alone: write only the session note and the log entry (SCHEMA 1.3).
- Update the entity's "Last updated" line and its row in the `index.md` entity table.
- RetailAI, HardwarePartner and INTERNAL_CODENAME rules from SCHEMA.md apply. Sensitive content stays out.
- Facts from files the user drops into `raw/` (`/z2o-core:wiki-besle`, agent `z2o-core:kaynak-okuyucu`) follow [references/kaynak-isleme.md](references/kaynak-isleme.md).

## How to write safely

- Use the device shell with a short Python read-modify-write or `cat >>` for appends. Never retype an existing file from memory; read it first.
- Before editing `index.md`, `log.md` or an entity file, copy it to `<file>.yedek-YYYY-MM-DD` only when the change restructures the file; line-level updates need no backup.
- After writing, re-read the changed lines and report in the chat: which files, one line each.

## Scheduled runs

Unattended runs write only their own maintenance notes (for example the lint report). They do not edit entities or the log; they list proposed edits in the run summary for the user. One exception: from 2026-10-09 the scheduled `/z2o-core:wiki-besle` writes facts from `raw/` sources as its own page and [references/kaynak-isleme.md](references/kaynak-isleme.md) allow.
