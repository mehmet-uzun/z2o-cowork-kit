# English AI Fingerprint Dictionary

Reference loaded by the humanizer skill when the input is detected as English. Use the tables for substitution; use the examples to calibrate severity.

## High-Severity Patterns

### Overused Filler Words

Replace, never just delete. Every cut needs a concrete word in its place.

| AI word | Replace with (context-dependent) |
|---------|----------------------------------|
| delve | dig into, look at, unpack, get into |
| leverage | use, apply, lean on |
| robust | sturdy, reliable, well-tested |
| holistic | whole-picture, end-to-end |
| crucial / vital | matters, the key thing, decisive |
| foster | build, encourage, grow |
| facilitate | help, run, set up |
| furthermore | also, plus, on top of that |
| moreover | also, plus |
| in addition | also, plus |
| utilize | use |
| navigate | handle, work through, get through |
| landscape (metaphorical) | market, scene, field |
| unprecedented | never seen before, first-of-its-kind |
| paradigm shift | major change, new approach |
| game-changer | shift, breakthrough |
| seamless | smooth, no friction |
| dive deep | look closely, examine |
| at the end of the day | in the end, finally |
| it's worth noting | (often deletable; if kept: "note that") |
| key takeaway | the lesson, what to remember |
| harness (the power of) | use |
| underscore | highlight, show |
| myriad | many, a lot of |
| plethora | many, a lot of |
| tapestry | mix, blend |
| testament | proof, sign |
| in today's fast-paced world | (delete the whole phrase) |
| in the realm of | in |
| serves as | is |

### Hedging Chains

Cut entirely or commit to a position. AI piles hedges to look balanced; humans pick a side.

- "It's important to note that..."
- "One might argue..."
- "It could be said that..."
- "In many cases..."
- "Generally speaking..."
- "It's worth considering..."
- "While it's true that X, it's also true that Y..." (false-balance)
- "Some experts believe..."
- "There is a growing consensus..."

### Vague Authority Claims (cite or cut)

| Vague | Fix |
|-------|-----|
| "Studies show..." | name the study, year, sample size |
| "Experts agree..." | which experts |
| "Many companies..." | which companies |
| "Research suggests..." | which research |
| "Significantly improved..." | by how much (%, $, time) |
| "A growing body of research..." | one specific paper |
| "Recent data suggests..." | what data, when, where from |

### False Certainty Without Attribution

- "It is widely known that..." (by whom?)
- "Everyone agrees..." (no they don't)
- "Undeniably..." (deniability is the test of an opinion)
- "Of course, X" (when X is contested)
- "Naturally," (when nothing about it is natural)

## Medium-Severity Patterns

### Structural Tells

- **Em-dash overuse**: more than 2 per 500 words is suspicious
- **Identical paragraph rhythm**: every paragraph runs Statement → Explanation → Example → Bridge
- **Tripartite list addiction**: "X, Y, and Z" repeating in adjacent sentences
- **"In conclusion" mirror**: the closing paragraph restates the intro almost verbatim
- **Header parallelism**: every H2 starts with a gerund ("Building...", "Understanding...", "Navigating...")
- **Symmetric pros/cons sections**: equal word count, equal bullet count, no actual recommendation

### Connector Overuse

- Starting consecutive sentences with: "Additionally," "Furthermore," "Moreover," "However,"
- Stacked "On one hand... on the other hand..."
- Forced "First... Second... Third..." when items aren't truly sequential

### Tone Tells

- Every paragraph ends on an upswing, with no acknowledgment of difficulty or doubt
- No first-person opinion anywhere ("I think", "we found", "in my experience")
- No specific names: companies, people and products are abstracted to "organizations" / "stakeholders" / "solutions"

## Low-Severity Patterns

- Oxford comma inconsistency
- Title-case-everything in headers when sentence case fits the brand
- Optional "that" overuse
- Passive voice when active is shorter
- Missing contractions (it is / it's, do not / don't) in conversational contexts

## Replacement Examples (full sentences)

**Before**: "It's important to note that leveraging our robust platform can foster significant improvements in operational efficiency."
**After**: "Our platform cuts ops time roughly in half. We've seen it across 12 deployments."
**Why it works**: Drops three filler words, replaces vague "significant" with a real number, names the evidence (12 deployments).

**Before**: "Many companies are navigating the unprecedented landscape of AI adoption."
**After**: "Most companies have no playbook for AI adoption yet. Neither did we, six months ago."
**Why it works**: Drops "navigating", "unprecedented", and "landscape"; adds a personal admission that lands as honest.

**Before**: "In today's fast-paced world, it is crucial to harness the power of data-driven decision-making."
**After**: "If you're not making decisions from your data, you're making them from gut. Sometimes that's fine. Often it's not."
**Why it works**: Cuts the entire opening cliché, replaces abstract claim with a concrete trade-off, takes a position.

**Before**: "There is a growing consensus among experts that organizations should foster a culture of continuous improvement."
**After**: "Continuous improvement only works when the team trusts you not to weaponize the metrics. Most don't, at first."
**Why it works**: Names the actual obstacle (trust), drops the false-consensus hedge, takes a contrarian position grounded in real friction.

## When to Refuse the Patch

Tell the user the text needs a full rewrite (not a humanize patch) when:

- 10+ high-severity findings per 500 words
- The piece has no thesis, just a parade of platitudes
- The "evidence" is all "studies show" with no actual studies
- Removing AI tells would leave less than 30% of the text intact
