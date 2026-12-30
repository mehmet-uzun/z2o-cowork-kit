<!-- adapted from https://github.com/phuryn/pm-skills @ main (8607e3b) pm-execution/skills/strategy-red-team/SKILL.md, pm-execution/commands/red-team-prd.md, pm-execution/skills/pre-mortem/SKILL.md, pm-execution/commands/pre-mortem.md (MIT) -->

# Kırmızı takım ve lansman pre-mortem'i

Adds what [challenge.md](challenge.md) lacks: a red team that attacks only the few load-bearing claims of a plan and returns a cheap test and a kill criterion for each, and a launch pre-mortem that separates real risks from overblown and unspoken ones. For the full assumption inventory, dependency chain and reversibility use [challenge.md](challenge.md); for one assumption with downside numbers [stress-test.md](stress-test.md); for a decision with no good option [hard-call.md](hard-call.md); for a team workshop or several variables at once `z2o-strateji:scenario-planning`.

Read the plan itself (document, PRD, deck, model), never a summary of it.

When the plan was drafted in this conversation, or is going to a board, investor, grant body or customer, run the red team in a separate context: call the [kirmizi-takim](../../../agents/kirmizi-takim.md) agent on opus with the plan's file paths, the goal, the mode (Kırmızı takım or Lansman pre-mortem'i), the depth, the memory-graph entity file and the paths of this file and challenge.md, never the drafting conversation. It applies this method and adds severity and evidence tags.

## Mod seçimi

| Mod | Ne zaman | Çıktı |
|---|---|---|
| Kırmızı takım | Before committing to a strategy, roadmap, PRD, price, hire or investment | 3 to 5 ranked kill-assumptions, each with evidence to get this week, a kill criterion and the cheapest test |
| Lansman pre-mortem'i | Plan about 80% done; launch, delivery or pilot start 2 to 4 weeks away | Tigers, paper tigers, elephants; launch-blocking list with owners; go/no-go |

Ask only what the plan and the entity file do not say, as one single-select group:
1. "Neyi sınıyoruz?" (a) Strateji veya yol haritası (b) PRD veya özellik (c) Lansman, teslimat veya pilot (d) Fiyat, işe alım veya yatırım
2. "Geri dönüş ne kadar zor?" (a) Kolay geri alınır (b) Pahalı ama mümkün (c) Geri dönüşsüz. For (c), also run the reversibility step in challenge.md.
3. "Karar ne zaman?" (a) Bu hafta (b) Bu ay (c) Tarih yok

## Kırmızı takım

1. List every claim the plan treats as true: user, market, constraint, mechanism, timeline, team, cost. Mark each load-bearing (if false, the plan dies) or cosmetic. Attack only load-bearing claims.
2. Steelman first: write the strongest reason the claim could be true, then attack that version. An attack on a weak version is worthless.
3. Write each failure mode as "Şu durumda çöker: ...", concrete and falsifiable. "Aktivasyon asıl darboğaz değilse çöker" beats "uygulama riski".
4. Score Etki (impact if wrong), Olasılık (likelihood it is wrong) and Ucuzluk (cheapness to test; 3 means it can be checked this week at almost no cost), each 1 to 3. Rank by E×O×U. The top item is this week's test; put the ranking first.
5. Default to "the risk is real" unless the plan cites evidence against it. Never invent a weakness: if a claim is well reasoned, say so and why. A red team that manufactures doubt is as useless as one that rubber-stamps.
6. Keep 3 to 5 kill-assumptions, each specific to this plan. Five real ones beat twenty generic risks.

| No | Taşıyıcı iddia | Şu durumda çöker | E×O×U | Bu hafta alınacak kanıt | Öldürme kriteri | En ucuz test |
|---|---|---|---|---|---|---|

Evidence to get this week is a specific data pull, query, call or conversation that confirms or kills the claim cheaply. The cheapest test is the smallest experiment that moves the belief; write it as the experiment card in `z2o-strateji:urun-yonetimi` (kesif-cerceveleri reference).

**Öldürme kriteri kuralları**
1. A number, a date and an action: "<metrik> <tarih> itibarıyla <eşik> altındaysa: dur, küçült veya yön değiştir."
2. Written before the evidence comes in and recorded with the decision (`z2o-core:memory-graph-kayit`; a full decision record follows [decide.md](decide.md)).
3. Not loosened after the result. A change needs new information, written down with the reason.
4. the user decides. The criterion makes the decision fast; it does not make it for him.

**Ne değişmeli:** one move per surviving kill-assumption, as a numbered list.

| Hamle | Ne zaman |
|---|---|
| Önce test et | A cheap test exists: delay the commitment until the result |
| Küçült veya aşamalandır | The test is slow: commit a smaller first step that still teaches |
| Sigortala | Failure is costly but unlikely: contingency, second supplier, exit clause |
| Çıkar | The plan works without the part that depends on the claim |
| Bilerek kabul et | No cheap test and the upside is worth it: record it as a bet with its kill criterion |

## Lansman pre-mortem'i

1. Set the scene: "Lansman 14 gün sonra yapıldı ve başarısız oldu: müşteri benimsemedi, gelir hedefi tutmadı, itibar zarar gördü." Ask what went wrong, what was missed, what we were overconfident about.
2. Sweep five areas: teknik (performance, integration, data), kullanıcı (adoption, usability, expectations), iş (revenue, competitor response, timing), operasyon (support load, documentation, training, installation), bağımlılık (third parties, suppliers, import and customs, regulation).
3. Classify every risk:

| Sınıf | Anlamı | Ne yapılır |
|---|---|---|
| Kaplan (tiger) | Real risk, backed by evidence, experience or clear logic | Act; set its urgency (step 4) |
| Kâğıt kaplan (paper tiger) | Looks frightening but is unlikely or overblown | Say why, and what would turn it into a tiger; spend nothing |
| Fil (elephant) | Nobody says it out loud; unclear whether it is real | Name it, give a conversation opener, investigate before launch |

4. When unsure, call it a tiger. Elephants are the most valuable output; name them plainly ("Kimsenin söylemediğini söyleyeyim: ...", "Bu tarih kayarsa bunu ilk kim fark eder?").
5. Tiger urgency: Lansmanı durdurur (fix before launch), Hızlı takip (within 30 days after launch), İzle (monitor with a trigger value).
6. Every launch-blocking tiger gets a mitigation, an owner and a date. If there are many, recommend delaying or phasing the launch, plainly.
7. Revisit the list 2 to 3 weeks before launch.

| No | Risk | Sınıf | Aciliyet | Önlem | Sahip | Tarih |
|---|---|---|---|---|---|---|

**Git / gitme kontrolü:** every launch-blocking tiger mitigated; fast-follow items owned and dated; trigger values set for tracked tigers; rollback plan defined; support and the customer contact briefed.

## Çıktı

Write to the user in Turkish, in this order:
1. Hüküm, one sentence: which claim most likely breaks the plan and what to test first. If the plan is genuinely strong, say so and name the one thing still worth checking.
2. Sıralı öldürücü varsayımlar: the table above.
3. Sağlam gerekçeli olanlar: what holds and why.
4. Değerlendiremediklerim: where the plan gave too little to judge.
5. Ne değişmeli: the numbered moves.
6. In pre-mortem mode: the risk table, the elephants and the go/no-go check.

For an irreversible or high-stakes call, offer an independent second read: give a subagent only the plan, not your findings, run the same steps, and list where the two reads disagree. Ask first; most plans do not need it.
