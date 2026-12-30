---
name: insan-kaynaklari
description: "Small-team HR: job posts, interview loops, screening, offers, onboarding, reviews, compensation. TR: işe alım, mülakat, performans, ücret."
metadata:
  kit: z2o-cowork-kit
  owner: the maintainer
---

# İnsan kaynakları (HR hub for a small team)

the user leads a team of about nine people across VentureCo products. This hub covers hiring and people work at that scale. Load only the reference that matches the request.

## Which file to read

| Request | Reference |
|---|---|
| A job post, interview guide with a scoring rubric, offer letter pack | [references/job-post.md](references/job-post.md) |
| Screening candidates fairly against a rubric, reply drafts, interview scheduling | [references/candidate-screening.md](references/candidate-screening.md) |
| A structured interview loop, question bank, bias checklist | [references/interview-loop.md](references/interview-loop.md) |
| A take-home or live work sample with its brief and scoring, or a mock interview | [references/ev-odevi.md](references/ev-odevi.md) |
| An onboarding checklist, first week, 30/60/90-day goals | [references/onboarding.md](references/onboarding.md) |
| Self and manager review templates with behavior examples | [references/performance-review.md](references/performance-review.md) |
| Pay benchmarks and equity modelling (stock options) | [references/compensation.md](references/compensation.md) |
| Team dynamics, psychological safety, burnout, one-to-ones | [references/team-dynamics.md](references/team-dynamics.md) |
| A hiring plan, org design or compensation frame at company level | `z2o-strateji:yonetim-danismani` (CHRO lens) |
| Clause review of an employment or option agreement | `z2o-uyum:sozlesme-hukuk` |

## the user's rules for this hub

- Employees in Türkiye fall under the Labour Law (İş Kanunu 4857), social security (SGK) rules and the KVKK; the references assume US practice. Mark every legal point as a check item for a lawyer or accountant. This is not legal advice.
- Candidate and employee data is personal data: keep it in the project folder, share only what the task needs, and never paste it into public tools.
- Stock option work: read the existing agreements and the master template in the project folder or memory-graph first; never change agreed terms in a draft.
- Salary benchmarks from the web are estimates: give the source, date and a range, not a single figure.
- Offers, rejections and messages to candidates are drafts; nothing is sent without approval.
- Documents go out as .docx and .pdf; run `z2o-core:teslim-kontrolu` first.
- Connector placeholders written as `~~category` in the references map as described in `z2o-operasyon:operasyon`.

**Related kit skills:** `z2o-strateji:yonetim-danismani`, `z2o-uyum:sozlesme-hukuk`, `z2o-operasyon:operasyon`
