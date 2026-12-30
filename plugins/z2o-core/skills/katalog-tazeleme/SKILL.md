---
name: katalog-tazeleme
description: "Monthly refresh of pinned upstream sources: releases, license/price changes, security scan. TR: katalog tazele, repo güncellemesi."
metadata:
  kit: z2o-cowork-kit
  owner: the maintainer
---

# Katalog tazeleme (monthly)

Keeps two things current: the upstream sources pinned in `z2o-cowork-kit/tools/sources.json`, and the items marked Benimse or Dene in `.z2o-cowork/knowledge/ai-repo-katalogu/agentik_yapi_kararlari.json`. The scheduled task "Aylık katalog tazeleme" runs it on the 15th. It proposes; it does not edit the catalog or the kit.

## Step 1: repository check (script, on the user's computer)

The cloud workspace cannot reach the GitHub API; run the script through the device shell:

```bash
python3 <skill-dir>/scripts/check_upstream.py \
  --sources "<z2o-cowork-kit-root>/tools/sources.json" \
  --katalog ".z2o-cowork/knowledge/ai-repo-katalogu/agentik_yapi_kararlari.json" \
  --karar Benimse,Dene
```

If the script path is not reachable from the device shell, copy the script into the device shell's scratch directory first. The public API allows 60 requests per hour; one run uses about two per repository, so without `GITHUB_TOKEN` the kit (`--sources`) and the catalog (`--katalog`) do not fit in one hour: run them as two invocations at least an hour apart, or set `GITHUB_TOKEN` in the environment. When the limit is reached the script stops asking and marks the rest `HATA (API sınırı, sıfırlanma HH:MM UTC)`.

A source with a `hold` field in `sources.json` is pinned on purpose; its row shows `SABİT (bilinçli)`. Report it as "bekle" with the reason from `hold`, not as an update candidate.

Statuses: GÜNCEL, YENİ SÜRÜM, ARŞİVLENDİ, LİSANS DEĞİŞTİ, HATA (network or rate limit; retry later or check the repository page with WebFetch).

## Step 2: what changed, from primary sources

For every YENİ SÜRÜM on a kit source, read the release notes or CHANGELOG and classify: bug fix, new skill, breaking change, license change. Recommend "güncelle" only when the change touches a shipped skill (see `tools/spec.py` in the kit) and is not breaking.

For connectors and paid tools in use (Higgsfield, Postiz, OpenRush, Windsor.ai, Similarweb, and Semrush or Ahrefs if connected) check the official pricing or docs page for plan, price or MCP changes. Quote the page and date; if a page cannot be read, say so.

## Step 2b: security scan before anything ships

Skills steer the model and can run scripts. Before a new source enters `tools/sources.json` or a pin moves, scan the new or changed skill folders with [references/skill-security-auditor.md](references/skill-security-auditor.md) (PASS, WARN, FAIL; its script is under `scripts/skill-security-auditor/`). A FAIL blocks the update; WARN items go into the report with the file and line.

## Step 3: report and proposals

Write `.z2o-cowork/bakim/katalog/YYYY-MM.md`:

1. Summary: counts per status, the three changes that matter most.
2. Kit sources table (pinned vs latest) with a recommendation per row: güncelle, bekle, izle.
3. Catalog items with changes: code, name, what changed, source link, proposed new `guncel_not` text.
4. Connector and pricing changes with source and date.
5. Proposed actions for the user's approval. Updating a kit source means: re-run `tools/assemble.py` at the new pin, review the diff, bump versions, rebuild the .plugin files.

Never mark something verified that you could not open. Scheduled runs only write this report.
