---
name: humanizer
description: "Finds AI-writing patterns and rewrites text naturally in TR or EN, with optional voice. TR: insanileştir, robotik, yapay zeka izi, doğal yaz."
metadata:
  kit: z2o-cowork-kit
  owner: the maintainer
---

# Humanizer

Three-mode pipeline: **Detect, Humanize, Voice Injection**. Default run = Detect + Humanize. Voice Injection is opt-in and needs brand voice context.

The skill works on Turkish and English text. It first detects the language and loads the matching pattern bank, because Turkish AI fingerprints (translation-flavored phrasing, formal-letter tone, repeated subjects, parasitic "bir", "-dir/-dır" overuse) differ from English ones (em-dash overuse, "delve, leverage, robust" filler, hedging chains, uniform structure).

## Input and mode

- Input: pasted text, a file path (read it) or a URL (fetch it). If nothing is given, ask once: "Hangi metni insanileştireyim? Metni yapıştır ya da dosya yolu veya bağlantı ver."
- Audit only ("sadece kontrol et", "tespit et", "--detect"): run Mode 1.
- Default: Mode 1 and Mode 2.
- Brand voice requested ("marka sesiyle", "--voice"): Mode 1, Mode 2 and Mode 3.
- Mostly machine-written professional text, or "sıfırdan yaz": Mode 1, then the rebuild mode in profesyonel-metin.md §5 (verified fact list, fresh draft) instead of a patch.

## Step 0: Language detection (always first)

On the input text:

1. `tr_chars` = count of {ç, ğ, ı, ö, ş, ü, Ç, Ğ, İ, Ö, Ş, Ü}
2. `tr_stop` = count of word tokens in {bir, ve, için, ile, olan, bu, da, de, ki, mi, çok, daha, kadar, gibi, ama, ancak, fakat, çünkü, gerek, üzere}
3. `en_stop` = count of word tokens in {the, and, of, to, in, that, is, it, for, with, as, on, by, this, are, was, but, or, an, be}

Decision:
- `tr_chars / total_chars > 0.02` or `tr_stop > en_stop * 1.5`: **TR**, load [references/patterns-tr.md](references/patterns-tr.md)
- `en_stop > tr_stop * 1.5`: **EN**, load [references/humanizer-en-v3.md](references/humanizer-en-v3.md) (structural patterns, strongest first) and [references/patterns-en.md](references/patterns-en.md) (word-level replacements)
- Otherwise ask once: "Bu metin Türkçe mi İngilizce mi? / Is this Turkish or English?"

Print the detected language at the top of the output.

For a deep English audit of an important piece (investor email, LinkedIn post, grant text), also use [references/avoid-ai-writing.md](references/avoid-ai-writing.md): context profiles per text type and a final check that every number, name and link survived the rewrite.

For business and professional text in either language (customer proposals and RFP answers, grant narratives, investor updates, release notes, technical articles, postmortems, customer emails), also load [references/profesyonel-metin.md](references/profesyonel-metin.md): read 2 or 3 earlier human-written pieces from the same setting first, run its ten checks one at a time, keep its do-not-flag list, and add its report lines to the output.

## Mode 1: Detect (AI pattern audit)

Scan the text with the loaded bank. Tag each finding with a severity and a category.

Severity:
- **Yüksek (high):** filler words, hedging chains, vague authority claims, false certainty
- **Orta (medium):** em-dash overuse, identical paragraph structure, "sonuç olarak / in conclusion" mirrors, connector overuse
- **Düşük (low):** minor stylistic preferences

**Humanity score** (0 to 100): start at 100, subtract 3 per high, 2 per medium and 0.5 per low finding, floor at 0.

Output of Mode 1:
- Text with each pattern flagged inline (severity label and a short name)
- Counts by category and severity
- Humanity score
- Top 3 AI tells by frequency

## Mode 2: Humanize (rewrite)

1. **Cut or replace; add only facts.** Replace a word that carries meaning with a plainer, exact one; delete a phrase that carries none, with no stand-in; insert only a sourced specific or a grammatical repair. Professional editors mostly replace and seldom insert, and machine editing pads text with filler (studies in [references/profesyonel-metin.md](references/profesyonel-metin.md) §0). Fix rhythm by moving words, then run the deletion and reversion tests in §4 of that file.
2. **Vary sentence rhythm.** Mix long and short sentences on purpose. If three sentences in a row run past 20 words, break one.
3. **Specific over general.** Replace vague claims with concrete numbers, names, dates and examples from the source. If the source lacks the data, flag the gap and do not invent it. Never fabricate statistics, sources or quotes.
4. **Vary paragraph structure.** Mix single-sentence paragraphs, question and answer pairs and plain statements. Do not add staged "human" touches (fake self-corrections, confessions, "I might be wrong but"): those read as a new AI fingerprint and conflict with the VentureCo voice cards.
5. **Preserve meaning and facts.** Humanizing changes style, not content: claims, numbers, names and recommendations stay the same.

## Mode 3: Voice injection (opt-in)

Run only when the user asks for brand voice. Sources, in order:

1. `z2o-core:marka-sesi` for VentureCo, its products and RetailAI (core card, product card, audience overlay)
2. Earlier messages in this session
3. One pasted example of approved content (ask once if missing)

Extract sentence length, formality, humor, stance and signature moves; apply them consistently and list at the end which voice elements were used.

## Output (always in this order)

1. Detected language: TR, EN or ambiguous
2. Mode(s) that ran
3. Humanity score: before and after
4. Top 3 AI tells with counts
5. Before and after for the three most changed paragraphs
6. Full rewrite

Length: up to 500 words inline in the chat; longer texts go to a .docx (docx skill) and a PDF in the project folder the user is working in, with the score and top tells in the chat.

## Proactive flags

- 10 or more high findings per 500 words: say the piece needs a fresh draft from the source intent, not a patch, and offer the rebuild mode (profesyonel-metin.md §5: verified fact list, then a fresh draft in the setting's structure).
- 5 or more vague authority claims without data: name the specificity gap; do not invent numbers.
- Voice injection requested without voice context: ask for one example; do not invent a voice.
- Humanity score above 85 before any rewrite: say the text is already mostly human and suggest a light polish.
- Translation odor (Turkish text that maps one to one onto English idioms): flag it; a fresh Turkish draft is often better than a patch.

## Kit notes

- No em dashes in the rewrite. No emojis. Write to the user in Turkish.
- For files, finish with `z2o-core:teslim-kontrolu`.

**Related kit skills:** `z2o-core:marka-sesi`, `z2o-pazarlama:copywriting`, `z2o-pazarlama:icerik-uretimi`
