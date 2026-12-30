<!-- adapted from https://github.com/chaseai-yt/claudex-loop @ main (8cf5e2c) skills/claudex-loop/SKILL.md, skills/claudex-loop/references/runtime.md (MIT); https://github.com/huytieu/COG-second-brain @ main (4cdb601) .claude/skills/closed-loop/SKILL.md, .claude/skills/ultragoal/SKILL.md (MIT) -->

# Çapraz Göz (cross-review protocol)

Independent reviewers read the finished files the way the real reader will. The drafter never grades its own work: reviewers get file paths and a short brief, never the drafting conversation.

## When

- Seviye `tam`: investor documents, grant applications, contracts, large proposals.
- Whenever the user asks ("çapraz göz", "hakeme gönder", "bağımsız gözle bak").
- Only after the script (Step 1) and kalite-denetcisi (Step 4) have passed, so reviewers spend their attention on substance.

## 1. Freeze

Hash every file under review and write the hashes into the ledger's Ç row:

```bash
sha256sum FILE...          # macOS shell: shasum -a 256 FILE...
```

Freeze the .docx and its exported .pdf together. Do not edit, re-export or rename them while reviewers run. When the reviewers return, hash again: a changed hash means a file was touched, and that round does not count.

## 2. Select reviewers

| Belge türü | Hakemler (each line is a separate call) |
|---|---|
| Yatırımcı (deck, memo, financial summary) | hakem-yatirimci on opus; hakem-yatirimci on sonnet |
| Hibe (TÜBİTAK, EIC, Horizon Europe) | hakem-hibe on opus; hakem-hibe on sonnet; hakem-yatirimci on sonnet, market and impact sections only |
| Teklif ya da RFP yanıtı | hakem-musteri on opus; hakem-musteri on sonnet |
| Sözleşme | hakem-musteri on opus, as the counterparty's lens (legal review stays with `z2o-uyum:sozlesme-hukuk`) |

Run the calls in parallel. The same agent on two tiers is two calls with two contexts, never one call asked to play two reviewers.

## 3. Brief

Each reviewer gets only this, filled in:

```text
Files: <absolute paths>  (sha256: <first 12 characters of each>)
Type: investor | grant | proposal | contract
Audience and language: <who reads it>, <Turkish or English>
Criteria: <call text, RFP or specification path with pages, or quoted criteria with their source> | none given
Ledger: <path of the kabul defteri>
Scope: whole document | sections <list>
Round: 1 | 2 (changed sections <list>; round-1 findings with a disposition for each)
```

Never pass the drafting conversation, earlier drafts, your own assessment or a summary of what the document "means to say". If a reviewer would need that to follow the document, the document is missing it.

## 4. How to call

1. If the Agent tool lists the plugin agent type `z2o-core:<name>` (for example `z2o-core:hakem-hibe`), use it and pass `model` (`opus` or `sonnet`) explicitly on every call: whether Cowork honours the agent file's own `model:` and `tools:` lines is not verified.
2. Otherwise spawn a general-purpose subagent. Read `<skill-dir>/../../agents/<name>.md` (`<skill-dir>` is teslim-kontrolu's base directory) and pass its full text, then the brief, as the prompt; pass the model explicitly.
3. In fallback mode the subagent has write tools and only its instructions keep it read-only; the second hash in step 1 catches a slip.
4. If the model cannot be set, report "model: belirlenemedi" for that reviewer. Never claim a tier you did not get.

Cowork runs Claude models only, so diversity comes from separate contexts and model tiers, not from another provider. Do not describe the review as cross-provider.

## 5. Verdicts and merging

| Karar | Meaning |
|---|---|
| ONAY | No open yüksek or orta finding; düşük findings may remain |
| DÜZELT | At least one concrete finding with a suggested fix |
| ENGEL | A problem a fix round cannot solve (wrong programme, unsupported core claim, information only the user has), or the reviewer could not read what it needed |

1. The overall verdict is the strictest single verdict.
2. An empty, malformed or failed reply is not ONAY. Run that reviewer once more; if it fails again, report "hakem çalışmadı".
3. ENGEL: stop. Do not fix around it. Take the finding and its evidence to the user.
4. DÜZELT: decide each finding: accept and fix, or reject with a one-line reason; log both. Rerun Step 1 (and Step 4 when numbers or names changed), hash the new files, and send round 2 to every round-1 reviewer on the same model, ONAY ones included because the hashes changed: the changed sections plus each round-1 finding with its disposition.
5. At most 2 rounds. Whatever is still DÜZELT or ENGEL after round 2 goes to the user as a numbered list: finding, reviewer, your position. Do not manufacture agreement.

## 6. Approval is tied to the hash

ONAY covers exactly the files whose hashes were reviewed. Before delivery, hash the files again; they must match. Any change after ONAY, a PDF re-export included, re-opens review of the affected part by the same reviewers (one round), unless the user waives it. Record a waiver as "the user onayıyla incelemesiz değişiklik", never as ONAY.

## 7. Report in the chat

| Hakem | Model | Karar | Açık madde |
|---|---|---|---|
| hakem-hibe | opus | DÜZELT | 3 (1 yüksek) |
| hakem-hibe | sonnet | ONAY | 0 |
| hakem-yatirimci | sonnet | DÜZELT | 1 |

Below the table: the round (Tur 1/2), the hashes the final verdict covers (first 12 characters), and the numbered list of what is left for the user. Copy the result into the ledger's Ç row.
