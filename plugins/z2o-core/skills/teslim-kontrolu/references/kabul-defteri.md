<!-- adapted from https://github.com/Leonxlnx/unlazy @ main (1667149) SKILL.md, references/gates.md, references/orchestration.md (MIT); https://github.com/huytieu/COG-second-brain @ main (4cdb601) .claude/skills/closed-loop/SKILL.md (MIT) -->

# Kabul defteri (acceptance ledger)

Write down what "done" means before drafting, check every row against the finished file, and report only what the evidence shows. A confident "hazır" is not evidence; a filled Kanıt cell is.

## When to open it

Open the ledger at the start of any report, proposal, grant section, deck, analysis or contract, before the first paragraph is drafted. Chat answers, one-line fixes and hafif work need none.

Keep it as a Markdown file in the working folder, outside the delivery package, so kalite-denetcisi and the Çapraz Göz reviewers can read it by path. Show the table in the chat when you open it and again in the final report.

## Stakes level (seviye)

Set the level when you open the ledger. If you are unsure between two levels, ask the user one single-select question.

| Seviye | When | Checks |
|---|---|---|
| hafif | Internal note or working file that stays with the user | Script only (teslim-kontrolu Steps 1 to 3); no ledger file |
| normal | Anything that leaves the user: customer or partner document, email attachment, report for the team | Ledger, script (`--musteri` when the reader is outside the company), kalite-denetcisi (Step 4) |
| tam | Investor document, grant application, contract, large proposal (tender, RFQ response, multi-line price offer) | normal plus Çapraz Göz (Step 5, [capraz-goz.md](capraz-goz.md)) |

## Table format

| # | Ölçüt | Kaynak | Doğrulama | Durum | Kanıt |
|---|---|---|---|---|---|

- **#**: S1 to S6 for the standing rows, K and Ç for the QA rows, 1, 2, 3 for rows from the request.
- **Ölçüt**: one outcome you can see in the file ("Bölüm 5'te üç fiyat seçeneği var"), not an activity ("fiyatlar gözden geçirildi").
- **Kaynak**: where it comes from: "kullanıcının mesajı", "çağrı metni s. 12", "şartname md. 3.2", "sabit kural".
- **Doğrulama**: `betik: KOD` (a teslim_kontrol.py code at zero), `hesap` (recomputed from the source), `okuma: bölüm` (a named section read), `kalite-denetcisi`, `Çapraz Göz`, `z2o-uyum:reklam-iddialari`.
- **Durum**: `açık` (not checked yet), `geçti` (checked, evidence written), `kaldı` (checked and failed: fix, then check again), `devir` (cannot be met in this delivery: goes to the devir list).
- **Kanıt**: file and section or page, or the command and its result ("teklif.pdf s. 7", "`teslim_kontrol.py --musteri`: UZUN_TIRE 0"). A row with an empty Kanıt is not geçti.

## Standing rows

Every ledger starts with these. They are the user's delivery rules.

| # | Ölçüt | Kaynak | Doğrulama |
|---|---|---|---|
| S1 | .docx ve .pdf birlikte (the user başka biçim istemediyse) | sabit kural | dosya listesi; betik iki dosyada |
| S2 | Belge Türkçe (the user başka dil istemediyse) | sabit kural | okuma: tüm belge |
| S3 | Uzun tire yok | sabit kural | betik: UZUN_TIRE |
| S4 | Yer tutucu, iç not ve "doğrulanmadı" işareti yok | sabit kural | betik: YER_TUTUCU, IC_NOT, DOGRULANMADI |
| S5 | Kanonik adlar | kurallar.md | betik: AD; okuma |
| S6 | Her sayının kaynağı var; toplam ve yüzdeler kaynaktan yeniden hesaplandı | sabit kural | hesap |

At normal and tam add row K, "kalite-denetcisi GEÇTİ". At tam add row Ç, "Çapraz Göz ONAY; teslim edilen dosyaların hash'i onaylananla aynı".

Add project rules as rows when they apply: a customer's banned terms (`--yasak`), the compliance wording "Karşılanır / Önerimizle Karşılanır", out-of-scope items stated in writing, page limits from the call text. For claim-heavy marketing or ad text (results, health, "en iyi", comparisons with rivals), add a row whose Doğrulama is `z2o-uyum:reklam-iddialari`.

## Writing rows that can fail

1. Reread the user's request and give every separately omittable outcome or constraint its own row: a table he asked for is a row; "kısa tut" is a row.
2. Prefer a mechanical check (a script code, a recomputation) over reading. Read only when nothing mechanical decides the outcome, and name the section.
3. Recompute numbers from the source (model .xlsx, memory-graph entity file, call text, figures from the user), never from the draft. A number copied from the draft into Kanıt proves nothing.
4. Before trusting a zero, make sure the check saw the text. A DOSYA finding ("PDF metni okunamadı") means the script read nothing from that file: check it another way before writing Kanıt.
5. Only the user removes a row. When he changes the request, update the rows first, then the draft.

## Working the ledger

1. Before drafting: write the rows, set the level, show the table. Ask only about rows whose source is unclear.
2. After drafting: run each Doğrulama, fill Kanıt, set Durum. Fix every `kaldı` and check it again.
3. Before reporting: reread the request against the rows and re-measure every number you will quote.
4. Report: the table, then the devir list.

Never call the work done ("hazır", "tamamlandı") while a row is `açık` or `kaldı`. A `devir` row is not a pass: it is named in the report.

## Example (normal, customer proposal, mid-check)

| # | Ölçüt | Kaynak | Doğrulama | Durum | Kanıt |
|---|---|---|---|---|---|
| S3 | Uzun tire yok | sabit kural | betik: UZUN_TIRE | geçti | `teslim_kontrol.py --musteri teklif.docx teklif.pdf`: UZUN_TIRE 0 |
| S6 | Sayıların kaynağı var | sabit kural | hesap | kaldı | Toplam s. 6: 1.284.000 TL; fiyat.xlsx Özet!D14: 1.248.000 TL |
| 1 | Üç fiyat seçeneği | kullanıcının mesajı | okuma: Bölüm 5 | geçti | teklif.pdf s. 6 |
| 2 | Kapsam dışı maddeler yazılı | kullanıcının kuralı | okuma: Bölüm 7 | geçti | teklif.pdf s. 9 |
| 3 | Kablolama ayrı kalem olarak fiyatlı | kullanıcının mesajı | hesap | devir | birim maliyet doğrulanmadı |
| K | kalite-denetcisi GEÇTİ | seviye normal | kalite-denetcisi | açık | |

S6 is `kaldı` (the total does not match the price sheet) and K is still `açık`, so this proposal is not ready.

## Devir list in the chat

Every devir row goes into a numbered list after the table, with what the user must decide or supply. For the example above:

1. #3 Kablolama birim maliyeti doğrulanmadı: tedarikçi fiyatı gelince satır fiyatlanır; fiyatı the user iletecek.

Doubts live in this list, never inside the delivered file.
