# Prompt iyileştirme

Use this when the user brings a prompt that gives weak or inconsistent results, or wants a repeated request turned into something reusable. For skills and agent files see `z2o-core:sistem-denetimi` (writing for agents); for material to accompany a prompt, [baglam-paketi.md](baglam-paketi.md).

## Steps

1. **See the failure.** Ask for one output that disappointed and what was wrong with it. Without it, say that the changes are untested guesses.
2. **State the intent in one sentence** and keep it. An improvement that changes what is asked is a different prompt.
3. **Find the cause:**

| Belirti | Olası eksik |
|---|---|
| Generic answer | Context: who, for whom, what is already known |
| Right topic, wrong shape | Output format, length, one good example |
| Invented facts | Sources to use, and what to do when something is unknown |
| Too much or too long | What to leave out, a limit |
| Different every time | A decision rule instead of adjectives such as "iyi", "profesyonel" |
| Ignores a rule | Two rules conflict, or the rule is buried; say it once, with the reason |
| Stops to ask, or never asks | When to assume and when to ask |

4. **Change only what the cause requires.** Longer is not better: remove role play, repeated emphasis and rules the model follows anyway.
5. **Show the difference:**

| Değişiklik | Neden |
|---|---|

6. **Test.** Run old and new on the same two or three real inputs, one of them difficult. If the new one is not better, say so and go back to step 3.

## Tekrar eden istek

If the same request came up at least three times, make it reusable:

- Same wording each time: a saved prompt with named blanks and one filled example.
- Several steps, files or checks: propose a skill, with when to use it, inputs, steps, output, two example requests and one request that should not trigger it. Check first that no kit skill already covers it.
- Same time each week: a scheduled task, after approval.

Remove personal data, customer names and credentials before a prompt is saved or shared.
