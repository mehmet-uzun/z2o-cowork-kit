---
name: memory-graph-lint
description: "Workspace memory health check: broken links, missing logs, stale/conflicting facts, secrets. TR: memory-graph kontrol, hafıza sağlığı."
metadata:
  kit: z2o-cowork-kit
  owner: the maintainer
---

# memory-graph lint

Weekly maintenance for `.z2o-cowork/memory/`, following the "Bakım ölçütleri" table in `SCHEMA.md`. The scheduled task "memory-graph haftalık lint" runs this skill every Monday; the user can also ask for it.

## Step 1: mechanical checks (script, read only)

Run on the user's computer through the device shell, where the folder is mounted:

```bash
python3 <skill-dir>/scripts/lint_memory_graph.py ".z2o-cowork/memory" --today YYYY-MM-DD
```

If the script is not reachable from the device shell, copy it into the device shell's scratch directory first (outside the mounted folders). It never writes files.

| Code | What it catches |
|---|---|
| KIRIK_BAGLANTI | Relative link to a missing page |
| DIS_BAGLANTI | Link that leaves .z2o-cowork into a folder not connected to this session; not verified (uyarı) |
| LOGSUZ_OTURUM | Session file without an entry in log.md (or index.md before the split) |
| GIZLI_BILGI | Key, token, IBAN or card-number pattern |
| INDEX_TARIHLI, INDEX_BOYUT | Dated entries left in index.md; index over 15 KB |
| BOYUT | Entity file over 50 KB, log.md over 100 KB (SCHEMA 1.3) |
| LOG_KISALDI | A log.md entry header in the newest `bakim/lint/memory-graph-yedek-*.tgz` is missing from today's log.md (SCHEMA 1.4); unreadable backup is uyarı |
| ESKI_VARLIK | Active entity whose "Last updated" is older than 90 days |
| ESKI_AD | Deprecated names on canonical pages (entities, index) outside a redirect line |
| TABLODA_YOK | Entity file not linked from index.md |
| OTURUM_BICIM, TARIH_UYUMU | Session file name, header or date problems |

The script skips `raw/` (the inbox of unprocessed sources). Code rules (fact classes, contradiction quotes, dismissal list, size targets) are in SCHEMA.md "Lint kuralları" (1.4). The script does not cover the SCHEMA 1.2 criteria for wikilinks, missing `## İlişkiler` sections and links from the main graph into a bölme; check those by hand (`grep -rn '\[\[' memory-graph`) and with `.z2o-cowork/bakim/bolme-taramasi.py`. Then run the extra checks in [references/wiki-bakimi.md](references/wiki-bakimi.md): `raw/` backlog, orphan entities, missing links, volatile facts older than 90 days, open contradictions, lost sources.

## Step 2: semantic checks (you)

Pick up to five items, prioritizing entities touched in the last 14 days (see log.md):

1. **Contradictions:** compare the entity file with the newest session notes that mention it. Flag a fact that changed in a session but not in the entity (status, prices, customer status, names).
2. **Unconfirmed facts stated as confirmed:** for RetailAI anchors, prices and customer names, check that the "unconfirmed" labels survived.
3. **claude.ai memory drift:** if memory tools are available, compare stored facts about products with the entity files; memory-graph wins; list the drift.

## Step 3: report

Write the report to `.z2o-cowork/bakim/lint/YYYY-MM-DD.md` (create the folder if needed):

- Summary line: date, error and warning counts, change since the previous report in the same folder.
- Table of errors with the proposed fix for each.
- Warnings grouped by code (counts plus the top five items).
- Semantic findings with file and line.
- "Önerilen düzeltmeler": a numbered list the user can approve with one reply.

Do not fix anything in the graph during a scheduled run. In an interactive session, apply fixes only after the user approves them, then log the change with `z2o-core:memory-graph-kayit`.
