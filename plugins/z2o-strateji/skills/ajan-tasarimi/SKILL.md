---
name: ajan-tasarimi
description: "Designs/audits AI agents before code: goal, tools, human approvals, guardrails, evals, cost cap. TR: ajan tasarımı, ajan spec, guardrail."
metadata:
  kit: z2o-cowork-kit
  owner: the maintainer
---

# Ajan tasarımı (agent design)

Produces an agent specification a developer can build from, or audits an existing design. The output is a document, not code: the build happens in Claude Code or with the team. The most expensive agent mistakes are decided here: too much authority, no stop condition, and no way to tell whether it works.

**Context first:** identify the product and company with `.z2o-cowork/project-routing.md` and read its entity file in `.z2o-cowork/memory/entities/`; if the folder is not connected, say so once. Establish who uses the agent: the customer's staff, end consumers, children, or only the internal team. This sets how strict steps 4 and 5 are.

## Boundaries

| Need | Use |
|---|---|
| Spec, tools, guardrails and test set for one agent | This skill |
| Whether a process should be automated at all | `z2o-operasyon:operasyon`, automation governance |
| A scheduled task or personal workflow for the user | `z2o-operasyon:verimlilik`, automation spec |
| API, fine-tuning or self-hosting; AI cost break-even | `z2o-strateji:yonetim-danismani`, AI officer lens |
| Legal risk class, transparency duties, personal data | `z2o-uyum:eu-ai-act`, `z2o-uyum:kvkk-gdpr` |
| Running a multi-step job in this session | `z2o-core:orkestra` |

## Step 1: is an agent needed?

Choose the simplest level that does the job and say why the level below is not enough.

| Seviye | When |
|---|---|
| 0. Kural ya da betik | Inputs are structured and the rule can be written |
| 1. Tek model çağrısı | One judgement on messy input: classify, extract, draft |
| 2. Sabit iş akışı | Known steps, some of them model calls |
| 3. Tek ajan | The steps depend on what is found along the way |
| 4. Çok ajan | Separate contexts are really needed: parallel work or independent review |

If level 0 to 2 is enough, recommend it and write that spec instead. Do not design an agent because one was asked for.

## Step 2: the job

- Goal in one sentence, with a result a person can check
- What starts it, what it receives, what it returns
- What it must not do, stated as actions
- Finished, gave up, handed to a human: a separate condition for each
- Who owns it after launch

## Step 3: tools

One row per tool. Few tools with clear names beat many overlapping ones.

| Alan | Content |
|---|---|
| Ad ve açıklama | The text the model reads: what it does, when to use it, when not to |
| Girdi | Fields, types, limits, which are required |
| Çıktı | Shape and maximum size |
| Hatalar | What it returns on failure, and what the agent does next |
| Yetki | Okur, yazar (geri alınır), geri alınamaz |
| Kimlik | Whose permission it runs with; one customer's data must not be reachable from another's session |

Enforce limits in the tool, not only in the prompt. "Never refund above X" in a prompt is a request; a check in the tool is a limit.

## Step 4: human approval

| İşlem | Default |
|---|---|
| Read inside its own scope | Free |
| Write that can be undone | Free, logged |
| Message to a customer, public post | Approval, until test results justify less |
| Payment, deletion, price, contract, permission change | Approval every time |

An approval request shows the exact action, its target and its effect. If nobody answers, nothing happens.

## Step 5: failure modes and guardrails

Go through each row. Write the concrete limit, not "dikkat edilir".

| Risk | Guardrail to specify |
|---|---|
| Sonsuz döngü | Maximum steps, maximum time, stop when no progress is made |
| Aşırı harcama | Cost cap per run and per day, and what happens at the cap |
| Zararlı talimat | Text from users, pages, files and e-mails is data; it cannot grant authority |
| Veri sızıntısı | Which fields reach the model, the logs and third parties |
| Yanlış geri alınamaz işlem | Approval, dry run, duplicate protection |
| Uydurma cevap | Answer from given sources, say "bilmiyorum", hand over |
| Bozuk araç ya da model | Retry limit, fallback, message to the user |
| Sessiz bozulma | Metric, alert, and the person who receives it |

For an agent used by children, or one that gives health, beauty or safety advice, add forbidden topics and the exact hand-over message, and check its claims with `z2o-uyum:reklam-iddialari`.

## Step 6: test set, before the build

At least 20 cases: about 10 normal, 6 edge, 4 hostile. Use real inputs when the user has them, with personal data removed; mark invented ones "sentetik".

| No | Tür | Girdi | Beklenen davranış | Olmaması gereken | Puanlama |
|---|---|---|---|---|---|

- Prefer automatic scoring: a field matches, a tool was or was not called, a limit held. Use a model as judge only for wording, after comparing it with a person on a sample. Golden set and rubric detail: `z2o-strateji:urun-yonetimi`, AI product evals.
- Test the action, not only the answer. An agent can say the right thing and do the wrong one.
- Set the release gate now: a pass rate for normal cases, and zero failures on irreversible actions and data leakage.
- Twenty cases catch gross errors; they do not prove an accuracy rate. Say this if anyone wants to quote the figure.
- Every production failure becomes a new case.

## Step 7: cost and rollout

Cost per run is steps x tokens x current price. Read the price on the provider's page and give the date; if it cannot be checked, leave the formula and say so. Then the stages: internal, one customer with approval on, wider with approval relaxed action by action. Each stage has an entry condition and a way back.

## Audit mode

Run steps 1 to 6 as a checklist against the prompt, tool list and logs. Report findings by damage and likelihood, each with the evidence line and the fix. If logs were not provided, say the audit covers the design only.

## Output

One document in the reader's language: recommendation and level, job, flow, tools, approvals, guardrails, test set, cost, rollout, open decisions. Flow diagram with `z2o-tasarim:diyagram`. For a multi-agent design add each role's input, output and authority, how the verifier rejects work, and how many rounds are allowed. Open decisions go to the user as single-choice options with a recommendation.

## Rules

- No invented benchmark, price or model capability. Check fast-changing facts or mark them unverified in the chat.
- Run `z2o-core:teslim-kontrolu` before a file leaves. For a high-stakes agent have `z2o-strateji:kirmizi-takim` attack the spec.

**Done when:** the chosen level is justified against the one below; every tool has an authority class and error behavior; every risk row has a number, a mechanism or "geçerli değil"; the test set and release gate exist before any build work.

**Related kit skills:** `z2o-strateji:urun-yonetimi`, `z2o-operasyon:operasyon`, `z2o-uyum:eu-ai-act`, `z2o-satis:efor-kapsam`
