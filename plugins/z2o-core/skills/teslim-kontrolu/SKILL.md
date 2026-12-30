---
name: teslim-kontrolu
description: "Pre-delivery QA for docx, pdf, xlsx, pptx, md: ledger, script checks, QA agent, cross-review. TR: teslim kontrolü, kabul ölçütü, son kontrol."
metadata:
  kit: z2o-cowork-kit
  owner: the maintainer
---

# Teslim kontrolü (pre-delivery QA)

the user's rule: a delivered file has no placeholders, no internal notes, no invented facts, no unnecessary page breaks, and consistent numbers and names. Unverified points are listed in the chat next to the delivery, not left inside the file. This skill makes that check repeatable.

## When to run

- Before every file you hand over: .docx, .pdf, .xlsx, .pptx, .md, .html.
- Again after each fix, until the script reports no `hata`.
- Other kit skills call this one at the end of their workflow; for a report, proposal, grant section, deck or analysis, open Step 0 before drafting.

## Step 0: kabul defteri

Before drafting, write the acceptance ledger: the standing rows from the user's rules plus one row per outcome he asked for, each with how it will be checked. Report done only when every row is `geçti` or `devir`, and list every devir in the chat. Format, rules and example: [references/kabul-defteri.md](references/kabul-defteri.md).

| Seviye | When | Steps |
|---|---|---|
| hafif | Internal note or working file that stays with the user | 1, 2, 3 (no ledger) |
| normal | Anything that leaves the user | 0 to 4; `--musteri` when the reader is outside the company |
| tam | Investor document, grant application, contract, large proposal | 0 to 5 |

## Step 1: run the script

```bash
python3 <skill-dir>/scripts/teslim_kontrol.py FILE [FILE ...] [--musteri] [--yasak TERMS.txt] [--tirnak]
```

`<skill-dir>` is the base directory shown when this skill loads. The script needs only the Python standard library (PDF text uses `pdftotext` when present).

| Flag | Use when |
|---|---|
| `--musteri` | The file goes to a customer, investor, grant body or partner. Adds checks for internal paths, INTERNAL_CODENAME, tool names, partner names and document metadata, and turns "doğrulanmadı" marks and non-canonical names into errors. |
| `--yasak FILE` | The project has a banned-term list (one term per line, `re:` prefix for a regex). Keep project lists in the project folder, never inside this plugin. |
| `--tirnak` | The customer's style forbids curly quotes. |
| `--json` | You want to post-process the findings. |

Check both the source format and the exported PDF when you deliver both; export can add blank pages.

## Step 2: read the findings

| Code | Meaning | Action |
|---|---|---|
| UZUN_TIRE | Em dash (and spaced en dash as punctuation) | Rewrite with comma, colon or a new sentence |
| YER_TUTUCU | TBD, TODO, {{var}}, [Name], lorem ipsum | Fill from a verified source or ask the user; never ship |
| IC_NOT | "NOT:", AI self-reference, comments, tracked changes, speaker notes | Remove or resolve; accept or reject tracked changes |
| DOGRULANMADI | "doğrulanmadı", UNCONFIRMED inside the file | Move the doubt to the chat list; in customer files state only verified facts |
| AD | Non-canonical or deprecated names | Use the canonical form (see references/kurallar.md) |
| SAYI | One label carries different numbers | Check each against the source; fix or explain |
| SAYFA | Consecutive page breaks, near-empty pages | Remove the extra break; regenerate the PDF |
| FORMUL | #REF!, #DIV/0! and other spreadsheet errors | Fix the formula, recalculate, re-run |
| YASAK | Project banned term | Replace with the approved wording |
| MUSTERI | Customer-facing leaks | Remove paths and tool names; partner names only if the user approved |

The script cannot judge meaning. After it passes, also read the document once for: facts that match the memory-graph entity file, totals that add up, dates and currencies in one format, and the target reader's language throughout.

## Step 3: report in the chat

Report once, after the last step your level needs. Give a short table: file, result (GEÇTİ or GEÇMEDİ), what you fixed, and the list of unverified points the user must confirm. At normal and tam add the ledger, the devir list and the Step 4 and 5 results. Do not claim a pass you did not run.

## Step 4: kalite-denetcisi

At normal and tam, once the script passes, hand the files to the read-only QA agent [kalite-denetcisi](../../agents/kalite-denetcisi.md) on sonnet. Pass file paths, level, ledger path, number sources, audience and language, the paths of `<skill-dir>/scripts/teslim_kontrol.py` and `<skill-dir>/references/kurallar.md`, and any banned-term list; never the drafting conversation. Call it as in [references/capraz-goz.md](references/capraz-goz.md), section 4. Fix every GEÇMEDİ, rerun Step 1, call it again; after two fix rounds, list what is left for the user.

In the same step, in parallel and with the same rule of file paths only:

| Agent | Call when | Pass |
|---|---|---|
| [gorsel-denetci](../../agents/gorsel-denetci.md) (sonnet) | Every .docx, .pdf, .pptx or .xlsx at normal and tam | File paths, pages to check (all on the first round, changed pages after a fix) |
| [iddia-dogrulayici](../../agents/iddia-dogrulayici.md) (sonnet) | The file carries outside facts: market figures, competitor facts, prices, regulation or deadline dates, statistics, quotes, "ilk" or "tek" claims; always at tam | Draft path, the path of `z2o-core:arastirma`'s `scripts/kaynak-defteri/sources.py`, a work folder in the project, the producer's ledger if any, internal number sources, audience and date |

Their GEÇMEDİ items join the same fix list and the same two-round limit. A claim iddia-dogrulayici marks DOĞRULANAMADI is removed from a customer file or confirmed by the user, and goes on the unverified list in the chat.

## Step 5: Çapraz Göz

At tam, or whenever the user asks, freeze the files with sha256 and send paths only to independent reviewers (hakem-yatirimci, hakem-hibe, hakem-musteri, on opus and sonnet). Verdicts ONAY, DÜZELT, ENGEL; at most two rounds; approval holds only for the reviewed hashes. Protocol: [references/capraz-goz.md](references/capraz-goz.md).

See [references/kurallar.md](references/kurallar.md) for the canonical name list and how to extend the rules.
