<!-- adapted from https://github.com/Nanako0129/sepia @ v0.12.3 (d6cc9cb) skills/sepia (MIT) -->

# Professional text route (profesyonel metin)

Load for business and professional text in Turkish or English: customer proposals and RFP answers, grant narratives (TÜBİTAK, EIC, Horizon Europe), investor updates, release notes, technical articles, postmortems and customer emails. Run it after language detection and before the word-level bank ([patterns-tr.md](patterns-tr.md); for English [humanizer-en-v3.md](humanizer-en-v3.md) and [patterns-en.md](patterns-en.md)). Conventional structure is fine in these genres. The target is filler inside the structure, a missing stance, and specifics that are missing or invented. Success means the text carries information and sounds like the person or company that signs it; passing a detector is not the goal.

## 0 Evidence and calibration

Studies are as recorded in sepia's research ledger. They measured detection or editing, not the fixes in this file, so every fix here is an inference unless a line says otherwise. All measured work is English (sepia adds Chinese); nothing here is measured on Turkish.

| Finding | Source | Used in |
|---|---|---|
| Shape gives machine prose away more than words: structural features alone separated 2,250 human company blog posts from 11,250 machine mirrors at 98.0 macro-F1 on held-out companies | Madler 2026, preprint, LLM-scored features, detection only | Checks 3, 6, 7, 8; outline test |
| Slop is cumulative: one hit means little, clusters mean rewrite. Models handed the whole taxonomy at once agreed with expert annotators at near-zero kappa | Shaib et al. 2025 | One check per pass (that this works better is an inference); cluster rule |
| After paraphrasing, expert readers still caught machine text and cited its vocabulary more often; casual wording alone did not hide other cues | Russell, Karpinska, Iyyer 2025 | Defect list first, then fixes; no forced casualness |
| Professional writers editing machine paragraphs: 74% replacements, 18% deletions, 8% insertions | Chakrabarty, Laban, Wu 2025 (literary fiction and creative nonfiction) | §4 order of operations |
| Machine-edited texts lose content-word share sharply against their human sources (lexical density d = -3.10): the editing trace is added filler | Shan, Lee, Hao 2026, English preprint, open-weight editors, associational | §4 deletion and reversion tests (untested) |
| Instruction-tuned models keep one dense, noun-heavy style across genres | Reinhart et al. 2025 | §1: edit toward the setting's own examples |

Calibration: aim at the setting's band, not the opposite pole (a TÜBİTAK form stays formal; forced casualness is a new fingerprint). Fix what the checks flag and nothing more. Leave slack: a plain sentence or an ordinary paragraph is human, so do not polish every line.

## 1 Read the setting first

Before editing or drafting, read 2 or 3 recent human-written pieces from the same setting and edit toward them, not toward a generic "human" voice. For the user:

1. `.z2o-cowork/project-routing.md`: identify the entity, the audience and the project folder.
2. Earlier delivered documents in that folder of the same type and audience (same customer, same programme, same kind of email). Prefer pieces the user wrote or visibly edited, emails he sent, and versions a customer or evaluator accepted. A Claude draft sent unchanged is not a human example; if you cannot tell, ask once.
3. `.z2o-cowork/brand-voice.md`, and the voice cards through `z2o-core:marka-sesi`.
4. `.z2o-cowork/memory/entities/<entity>.md`: facts, names, accepted claims and fixed terms. On facts it wins over every example.

State in one line what you took: register (siz or sen, how much "-dir", formality), usual length per section or email, how pieces open and close, fixed terms and product names, formatting habits (tables, numbering), and habits to keep even when a pattern bank flags them. Example wording and numbers illustrate style only; never copy a number from an old document or a card.

No examples found: use the genre baseline in §7 and report `Örnekler: yok, tür varsayılanı`.

Precedence: the setting sets the register and the voice card works inside it. If they conflict directly (a warm product card against a formal TÜBİTAK form), name the conflict and let the user choose; never override either silently. A card's default sentence length is a band for the average, not a length for every sentence; check 9 still applies.

## 2 The ten checks, one at a time

Run each check as its own pass, note quoted evidence, then move to the next. Weight by document shape:

| Shape | Weight first |
|---|---|
| Article-like: proposal narrative, grant section, investor update, technical article, postmortem | 3 relevance, 2 density, 4 stance, then the outline test below |
| Short: customer email, RFP question answer, release-note line, compliance-matrix cell | 5 specificity, 8 templatedness. Density matters less at short length, but a short answer buried in filler still fails |

| # | Check | Look for (EN and TR) | Fix |
|---|---|---|---|
| 1 | Chatbot residue | "Great question", "I hope this helps", "Certainly!", offers of more help, "Let's dive in"; "Harika bir soru!", "Elbette!", "Umarım işinize yarar", "Başka bir konuda yardımcı olabilirsem", "Hadi başlayalım" | Delete. Letter greetings and sign-offs stay (§3) |
| 2 | Density | Statements true in any context ("in today's fast-paced world", "it's important to note"; "Günümüzün hızla değişen dünyasında", "Önemle belirtmek gerekir ki", "büyük önem arz etmektedir"). Could it say the same at half the length? | Cut. Length follows stakes both ways: a trim that lost a required condition, caveat or next step fails too |
| 3 | Relevance | Paragraphs that do not serve the reader's task (decide, score, approve, reply): the question or requirement restated, background the reader already has, scope tours ("Bu bölümde sırasıyla ... ele alınacaktır") | Cut; start where the reader's question starts |
| 4 | Stance | No judgment where one is required: options without a recommendation, an update without a miss, a postmortem without a wrong call; hedge chains ("olabileceği değerlendirilmektedir", "çeşitli faktörlerin etkili olduğu düşünülmektedir") | Commit to one position; hedge once, where the doubt is real |
| 5 | Specificity | Versions, numbers with units and conditions, dates, names, standards, part numbers: missing, round or unsourced ("önemli ölçüde", "kısa sürede") | Real value from the source or the entity file. Never invent: a confident wrong fact is a top tell. Missing: ask the user in the chat; no TODO or placeholder in a delivered file |
| 6 | Formatting tells | Bold-label bullets carrying prose, emoji, Title Case where the setting uses sentence case, equal-length sections, lists of exactly three everywhere, a heading restated by its first sentence, fractal summaries (announce, say, recap at every level) | Prose for prose, tables for enumerable facts; say each thing once, where it lives. Sparse formatting does not prove a human |
| 7 | Conclusion residue | "In conclusion", a restated summary, generic outlook; "Sonuç olarak", "Özetle", "Gelecekte de ... sürdüreceğiz", "nice başarılara" | End when the content ends: on the last fact, the decision or the next step |
| 8 | Templatedness | One frame recycled: every requirement answered "... önerdiğimiz çözümle tam olarak karşılanmaktadır", every work package opened "Bu iş paketinde ... amaçlanmaktadır" | Let the frame follow the content, or tabulate. Fixed status words stay fixed (§3) |
| 9 | Rhythm | Uniform paragraph lengths; three or more adjacent sentences of about the same length (a candidate that counts only with other hits); "-arak", "-ip", "-mekte olup" chains in every sentence | Move words, do not add them: split one long sentence, merge two short ones, cut a clause. Lists, tables and one-line replies have no rhythm to measure |
| 10 | Fluency | Grammatical but unsayable: "gerçekleştirilmesinin sağlanması planlanmaktadır", long "X'in Y'sinin Z'si" chains, translation odor | Read it aloud; rewrite as a person would write it in an email. Turkish translation odor: [patterns-tr.md](patterns-tr.md) |

Long pieces: run the outline test after the checks. List the first sentence of every paragraph; if the list reads as a clean summary, or the paragraphs answer *what is X, why it matters, how, conclusion* in that order, the structure is machine-shaped. Inside a required template, run it within each section, not across the template's own order. Give the middle sections the most attention: readers and detectors spot machine text most in the body and least at the opening and close (Tripto et al. 2025).

Then the word-level bank, with the same cluster rule: [patterns-tr.md](patterns-tr.md) for Turkish fingerprints (parasitic "bir", "-dir" overuse, repeated subjects, translation odor); [humanizer-en-v3.md](humanizer-en-v3.md) and [patterns-en.md](patterns-en.md) for English.

## 3 Do not flag

Conventional is not slop, and over-correction is its own fingerprint. Check this list before you report a finding.

| Leave alone | Why |
|---|---|
| Required headings and template order, in the template's own case: TÜBİTAK form sections and the three 1501/1507 scoring dimensions; Horizon Europe "Excellence", "Impact", "Quality and efficiency of the implementation"; EIC form sections; RFP numbering; compliance-matrix columns | Evaluators score against them (`z2o-strateji:hibe-basvurusu`) |
| Programme wording repeated where it answers a criterion: "expected outcomes", TRL, "Endüstriyel Ar-Ge İçeriği", "Yenilikçi Yönü", "Ulusal Kazanım" | Evaluators look for the call's language; check 5 still wants the evidence beside it |
| Fixed compliance answers ("Karşılanır", "Önerimizle Karşılanır") and standard commercial terms (validity, advance payment, delivery, warranty) | Deliberate templates |
| Legal boilerplate: NDA and contract clauses, KVKK aydınlatma metni, disclaimers, signature blocks | Meaning depends on the exact wording; changes go through `z2o-uyum:sozlesme-hukuk` |
| Formal register in a formal setting: "-dir/-dır", "arz ederiz", "Bilgilerinize sunarız", passive "yapılacaktır" in a TÜBİTAK form or an official letter | Register match beats forced casualness |
| Conventional Turkish email lines: "Ekte teklifimizi bulabilirsiniz", "Saygılarımızla", "İyi çalışmalar" | They predate chatbots |
| Tables and lists for enumerable facts | the user prefers tables; the tell is bold-label bullets carrying prose |
| Terse replies, clean grammar and punctuation | Human defaults, not tells |
| Quoted material, citations, references, code, commands, figures in tables, product and customer names as written | Load-bearing: report a pattern inside them, never edit it |
| A single hit: one "robust", one "ayrıca", one long sentence | Only clusters count |
| the user's own habits, verified in the §1 examples | Edit toward his voice, not a generic one |
| Em dash rate as authorship evidence | Rates differ by model release (per 1,000 words: Claude Opus 4.6 9.09, GPT-5.4 1.43, a human mean of 3.23 from eight essays; Freeburg 2026). The kit removes em dashes as house style, a different reason |
| Paragraph count or average paragraph length | Directions contradict across corpora; only uniformity within one text counts (check 9) |

## 4 Edit discipline: deletion and reversion tests

Generation and editing leave different traces. The editing trace is filler poured around the content (Shan et al. 2026), and professional editors mostly replace and seldom insert (Chakrabarty et al. 2025). Order of operations:

1. **Replace** a word that carries meaning with a plainer, exact one ("leverage" with "use", "hayata geçirmek" with "kurmak"). Never swap a cliché for a blander paraphrase; if nothing exact exists, delete the line.
2. **Delete** a phrase that carries no information, with no stand-in ("Bu noktada belirtmek gerekir ki", "It's worth noting that"). This overrides the "replace, never just delete" lines above the filler tables in patterns-tr.md and patterns-en.md: use their right-hand column only when the word carries meaning.
3. **Insert** only a specific from the source, the entity file or the user, or a repair: the subject or finite verb a split sentence needs (splitting a Turkish "-arak" chain needs a finite verb), the verb that replaces a nominalization.

Work in two stages: list every defect with its check number first (Mode 1), then fix item by item, structure before paragraphs, paragraphs before sentences, sentences before words. Then run both tests on your own edits:

| Test | Applies to | How | If yes |
|---|---|---|---|
| Deletion | Every word or phrase you added | Strike it. Does the sentence still parse and say the same? | It was filler: delete it |
| Reversion | Every replacement | Put the original back. Was it sound and the same in fewer words? | Keep the original |

Repair fails both tests and stays. Spoken-register restorations (English contractions, "because", "so"; Turkish "çünkü", "ama", "yani", a dropped "-dir" or subject) are allowed only where the same edit removed filler and the passage does not end longer than it began. No register drift: the rewrite is never more promotional than its source.

- Deletion example: an edit turned "Kurulum iki gün sürer." into "Kurulum aslında oldukça kısa, iki gün sürer." Strike "aslında oldukça kısa": nothing is lost, so it goes.
- Reversion example: "Kurulum iki gün sürer." became "Kurulum süreci iki günlük bir zaman dilimini kapsamaktadır." The original is sound and shorter: revert.

## 5 Rebuild mode: fact list, then a fresh draft

Use when patching costs more than rebuilding: 10 or more high findings per 500 words, failures across most of the ten checks, structural defects (fractal summaries, symmetric sections, no stance), or the user asks for "sıfırdan yaz".

1. Extract a bare fact list from the draft: every claim, number with unit and condition, name, date, price, deadline, requirement ID and commitment, plus the intent (what the reader should decide or do). One line each; sentences that carry nothing yield no line.
2. Verify each line against its source: the customer's document, the entity file, the user's messages. Mark lines with no source. Nothing new enters the list.
3. Ask the user only about gaps that block the piece, in one short numbered list, with options where the answer is a choice. Do not ask what the entity file or the customer's document already answers.
4. Take the structure from the setting: required headings and their order first, then the §1 examples, then the §7 genre note. Never from the old draft's order.
5. Write fresh from the list, not from the old sentences, in the register found in §1.
6. Diff the new draft against the list: every line present or dropped on purpose with a reason, nothing without a source. Then run §2 and the word bank, and the deletion test (§4) on every phrase that maps to no line of the list.
7. Report the dropped lines and the open gaps.

## 6 Priors when the draft is Claude's own

Use only when Claude wrote the draft (this session, an earlier one, or the user says so). Never infer the model from the prose: even a trained six-way classifier reached 68.4% macro-F1 on fiction, and reading is not that classifier. A prior says where to look first; a finding still needs quoted evidence from the text.

Source: Anthropic, "Prompting Claude Opus 5" (vendor guidance, unmeasured). The Opus 5.5 page states no default length, tone or formatting and says Opus 5 prompts carry over, so these rows are priors for Opus 5.5 as well.

| Vendor-stated Opus 5 default | Look at | Fix |
|---|---|---|
| "default user-facing responses run longer than prior Opus models'" | Check 2 first | Keep what changes the reader's next action |
| Files it writes "are often longer than on prior models" | Checks 6 and 7: fractal summaries, sections that exist for completeness, boilerplate | Vendor instruction: "Match the length of written documents to what the task needs: cover the substance, but do not pad with filler sections, redundant summaries, or boilerplate." |
| Narrates readily: "it tends to announce what it is about to do" and "narrates corrections to its earlier statements more than prior models do" | Announcements ("Aşağıda ... ele alacağım", "Let me walk through"); lines about earlier drafts ("Önceki taslakta ... yazıyordu; doğrusu ...") | Cut announcements and corrections that change nothing for the reader |

Weaker priors, from Anthropic's statements on other Claude releases (Opus-class orchestrator 5 and 5.1) as recorded by sepia: metaphor where a literal phrase exists ("a dial worth turning" for "a parameter worth varying"); elaboration past the task (option surveys, root-cause essays, structure heavier than the content); arrow-chain shorthand ("A → B → fails") and labels the reader never saw defined; long sentences with few paragraph breaks. Little bold and few lists is a recent Claude default, not evidence of a human.

## 7 Genre notes

| Genre | Reader's task, human baseline | Hunt first | Rules |
|---|---|---|---|
| Customer proposal, RFP answer (teklif, şartname cevabı) | The buyer checks each requirement and the price. Human answers follow the requirement order: status, then how, then evidence | Marketing inflation ("yenilikçi, uçtan uca, kusursuz çözüm", "We are thrilled to present"); benefits without a mechanism ("performansı önemli ölçüde artırır"); the requirement restated before the answer; options without a recommendation; a closing about long-term partnership | Each claim carries its artifact (spec value with conditions, standard, test, reference site); value claims only from earlier accepted documents or the entity file; out of scope in one plain line; end at validity and the next step. Structure: `z2o-satis:proposal` |
| Grant narrative (TÜBİTAK, EIC, Horizon Europe) | The evaluator scores each criterion and wants the problem in numbers, named state of the art, the novelty in one sentence, measurable objectives, a plan and real risks | Topic-survey opening ("Günümüzde yapay zekâ hızla gelişmektedir"); "çığır açan", "paradigma değişimi" without a comparison; impact as "önemli katkı sağlayacaktır"; every objective in one frame; generic risk mitigations; outlook endings | Keep template headings and call wording (§3); novelty states what exists, what differs and the evidence; objectives carry baseline, target and how they are measured; formal register stays; figures only from the memory-graph or the user (`z2o-strateji:hibe-basvurusu`) |
| Investor update (yatırımcı güncellemesi) | The investor scans numbers, then problems, then the ask | Enthusiasm openers ("Heyecanla paylaşıyoruz", "We're thrilled"); metrics without the prior period; no missed target; generic asks ("her türlü tanışmaya açığız"); an outlook paragraph | KPI table with the prior period; the miss in one plain line with what changes; each ask names the person or the kind of introduction; promotional wording is the main risk (investor-email profile in [avoid-ai-writing.md](avoid-ai-writing.md)); structure: `z2o-strateji:board-deck` |
| Release notes, changelog (sürüm notları, App Store "Yenilikler") | The user decides whether to update and what changes for them | "Excited to announce", "powerful new features", "improved performance", "daha hızlı ve akıcı" without a number; a journey intro and a road-ahead outro; emoji headers | Breaking changes first, with the exact migration step; one line per change, verb first; every claim carries its artifact (number, version, issue); length follows the release; voice only if earlier notes have it |
| Technical article, blog post (teknik makale) | The reader came for a problem someone actually hit | Topic-survey opening; a list disguised as prose; invented concept labels; every alternative covered, none chosen; nothing failed; benchmarks without conditions; a both-sides conclusion | Open on the incident or the number; one opinion stated as yours, with the condition that would change it; keep the dead end; numbers with machine, version, data size and runs; no real incident means "notes on X", never an invented one |
| Postmortem, incident note (olay raporu) | The team wants the mechanism and owned actions | Agentless fog ("hatalar yapıldı", "değişiklik devreye alındı"); generic lessons ("izlemeyi iyileştireceğiz"); a hedged root cause; self-praise ("ekip hızla tespit etti"); a moral at the end | Blameless, not agentless: name systems and roles; timeline in absolute times with timezone, wrong turns included; the exact config, query or limit; impact numbers first; every action has an owner and a date; unknowns marked unknown |
| Customer email (müşteri e-postası) | The customer wants the answer or the decision | A thanks or praise opener by reflex; their message restated; bullets for a one-sentence answer; hedged non-answers; "Umarım faydalı olmuştur" | Answer in the first sentence; questions to the customer come first, numbered; disagree plainly with one reason; keep the conventional greeting and sign-off; an offer-of-help line only if the user's sent emails use one |

## Report lines

Add these to the humanizer output after the top AI tells, in Turkish:

- `Örnekler:` files read in §1, or `yok, tür varsayılanı`
- `Başarısız kontroller:` one line per failed check, `#n ad: "alıntı"`
- `Korunanlar:` do-not-flag items left in place, with the reason
- `Silme ve geri alma testi:` how many additions were deleted and how many replacements reverted
- `Yeniden kurulum:` dropped facts and open gaps (rebuild mode only)
