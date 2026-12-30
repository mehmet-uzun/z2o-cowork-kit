---
name: sistem-denetimi
description: "Monthly Cowork setup audit: plugins, listing budget, connectors, scheduled tasks, kit drift. TR: sistem denetimi, kurulum kontrolü."
metadata:
  kit: z2o-cowork-kit
  owner: the maintainer
---

# Sistem denetimi (monthly setup audit)

Compares the live Cowork setup with the expected state in [references/beklenen-durum.md](references/beklenen-durum.md) and reports drift. The scheduled task "Aylık sistem denetimi" runs it on the first business day of each month. Read only: it never changes settings, plugins, connectors or files other than its own report.

## Checks

| # | Area | How | Pass when |
|---|---|---|---|
| 1 | Plugins | `ListPlugins` | Enabled set matches "Açık" in the expected state; nothing from "Kapalı" or "Kaldırılacak" is enabled |
| 2 | Kit versions | `ListPlugins` descriptions, `z2o-cowork-kit/.claude-plugin/marketplace.json` | Installed z2o-* plugins match the kit versions |
| 3 | Skill listing | Your own available-skills list in this session; `python3 tools/build.py` in the kit prints the kit description total | Every z2o-* skill appears with its description, not name only; count entries without descriptions; the build's "Listeleme toplamı" (skill and command descriptions) under 9,000 characters (the listing budget is about 10,000) |
| 4 | Connectors | `ListConnectors` | Expected connectors are connected; note any not enabled in chat |
| 5 | Scheduled tasks | `list_triggers`; device shell `ls` of each Mac task's output folder | Every expected task exists, is enabled, and its last run is SUCCEEDED; for each task marked Mac, the last SUCCEEDED run left its output file. A run without its file is Sapma: "Require this computer" is probably off for that task, which the user checks in the desktop app (list_triggers does not show the device link) |
| 6 | Context files | device shell: `ls -la` and dates in `.z2o-cowork` | about-me, working-style, project-routing, brand-voice, _MANIFEST present; v5 text present in _MANIFEST |
| 7 | memory-graph | latest report in `.z2o-cowork/bakim/lint/` | A lint report exists from the last 8 days; error count trend |
| 8 | Voice cards | SHA-256 of live cards vs `z2o-core/skills/marka-sesi/references/kartlar/SNAPSHOT.md` | Hashes match; if not, propose a snapshot refresh in the next kit release |
| 9 | Kit repo | device shell in `<z2o-cowork-kit-root>`: `git --no-optional-locks status --short`, `git log -1 --oneline`. Never plain `git status` or another command that writes the index: the device shell cannot delete files, so git leaves `.git/index.lock` behind and blocks the user's next git command. | Clean tree; last commit and tag noted |
| 10 | Security | `ListConnectors`, device info | Write tools set to ask for approval (ask the user to confirm in Settings); no unexpected local MCP servers |

Repeated corrections from the week's sessions and the rule patches they call for belong to `/z2o-core:haftalik-retro` (Fridays); this audit only checks that its reports exist.

To judge a skill description or a scheduled task prompt that drifted, use [references/writing-for-agents.md](references/writing-for-agents.md) and [references/loop-design.md](references/loop-design.md).

Run the device shell steps on the user's computer (`<workspace>/...` paths). If the Mac is not reachable, skip those rows and mark them "erişilemedi".

## Report

Write `.z2o-cowork/bakim/denetim/YYYY-MM.md`:

1. One-line verdict: "Sorunsuz" or the number of drift items.
2. The table above with a Durum column (Tamam, Sapma, Erişilemedi) and the evidence in one line.
3. Proposed actions, each marked "the user yapar" (UI changes such as enabling a plugin) or "Claude yapar, onayla" (file or kit changes).
4. Changes since last month's report.

In a scheduled run do not ask questions; state assumptions at the top of the report.
