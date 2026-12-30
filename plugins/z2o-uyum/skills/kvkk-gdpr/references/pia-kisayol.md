<!-- adapted from https://github.com/anthropics/claude-for-legal @ main (4a6c651) privacy-legal/skills/use-case-triage/SKILL.md, privacy-legal/skills/pia-generation/SKILL.md (Apache-2.0) -->

# PIA kısayolu: yeni özellik için gizlilik triyajı

For a new feature, pilot, vendor or new use of data already held, before it is built. One sitting decides whether it goes ahead, needs a one-page PIA, needs a full DPIA, or stops. The full DPIA method and its script are in [dpia_methodology.md](dpia_methodology.md), KVKK basics in [kvkk.md](kvkk.md), contract terms in [dpa-inceleme.md](dpa-inceleme.md). GDPR articles were checked on EUR-Lex on 2026-10-01; KVKK sources could not be opened (Doğrulanmadı). Not legal advice.

## 1. Intake (with the product owner, conversational)

1. What is the feature and what does it solve for the user?
2. Which fields exactly (never "user data"); new collection or data already held?
3. Whose data: users, a customer's customers, staff, children, people passing a camera?
4. What happens to it: storage, analysis, profiling, automated decisions, sharing?
5. Which vendors and regions (cloud, AI API, analytics)?
6. Retention and deletion: how long, how deleted, what about backups?
7. Who inside can see it (developers, support, customer success)?
8. Would the user be surprised to learn about it?
9. Is there an opt-out or consent switch, and does this flow actually check it?

## 2. Outcomes

| Sonuç | When | Next |
|---|---|---|
| DEVAM | No indicator below and consistent with the notice | One-paragraph file note: what was checked and why no PIA |
| PIA GEREKLİ | One or more strong indicators, no mandatory trigger | One-page PIA (Section 5) before launch; a pilot needs it too |
| DPIA ZORUNLU | GDPR: likely high risk; systematic and extensive evaluation of people, including profiling, with legal or similarly significant effects; large-scale special category data; large-scale systematic monitoring of a publicly accessible area; or a type on a supervisory authority's list | Full DPIA ([dpia_methodology.md](dpia_methodology.md)); if high risk remains after measures, consult the authority before starting |
| DUR | Conflicts with the aydınlatma metni, gizlilik politikası or a consent given, or has no legal basis as designed | Redesign, or fix the notice and basis first; no workaround when none exists |

Basis: GDPR Art. 35(1), 35(3)(a)-(c), 35(4), 36(1). For Turkish-only processing, whether KVKK requires an assessment is open (Doğrulanmadı); kit default: same outcomes, with DPIA ZORUNLU read as "full DPIA strongly advised".

Strong indicators (the full criteria list is in [dpia_methodology.md](dpia_methodology.md)): children's data; faces, bodies or skin images (biometric data when processed to identify a person: GDPR Art. 4(14), 9(1)); health-related inferences; cameras watching staff or customers; a new AI use; combining datasets collected separately; scores or labels inferred about people; transfer abroad to a cloud or AI vendor; processing users would not expect; solely automated decisions with legal or similarly significant effects (Art. 22(1)).

## 3. Notice and consent check

Compare the feature with what people were told: aydınlatma metni, gizlilik politikası, açık rıza texts, app store privacy labels, in-app consent screens. A direct conflict is DUR, not "proceed with care".

| The notice says | The feature does | Result |
|---|---|---|
| Collects X, Y, Z | Also collects W | Update the notice before launch, or drop W |
| Lists purposes | Uses existing data for a new purpose | Check compatibility with the original purpose, otherwise a new basis (consent where needed); tell people about the new purpose before use (GDPR Art. 13(3)) |
| States a retention period | Keeps data longer, or after account deletion | Fix retention or the notice |
| Names recipients and transfers abroad | Adds a vendor or region | Notice, DPA and transfer mechanism first |
| Consent for one purpose | Reuses that consent for another | DUR until a separate consent exists |

The GDPR items a notice must state include purposes and legal basis, recipients, transfers abroad and retention (Art. 13(1)(c), (e), (f), 13(2)(a)).

## 4. Edge cases

- "It is anonymised": ask how, and whether people can be re-identified from the dataset; pseudonymised data is still personal data.
- "Just a pilot": real people's data gets the same triage.
- "The vendor handles privacy": the vendor runs infrastructure; the user's company still decides the purpose, so a DPA and this triage still apply.
- "We already do something similar": earlier unassessed processing does not cover a new one that differs in scale, purpose or data.
- Inferred data counts: a skin score, a learning level or a "customer mood" label is personal data about that person.
- AI involved: run the AI triage in parallel (`z2o-uyum:eu-ai-act`, file kullanim-triyaji.md).

## 5. One-page PIA

| Bölüm | İçerik |
|---|---|
| Özellik | What it does, in plain words; product and company |
| Veri | Fields, data subjects, new or existing |
| Hukuki dayanak | Per purpose: the KVKK condition or açık rıza; the GDPR basis for EU users |
| Akış | Collection, storage (system, region, encryption), access, sharing (vendor and DPA), retention and deletion |
| Bildirim uyumu | Result of Section 3 |
| Riskler | Two to five risks tied to this design: likelihood, impact, measure, owner, status |
| Haklar | How access, correction, deletion and objection work for this data |
| Sonuç | ONAYLANDI, KOŞULLU, DEĞİŞİKLİK GEREKLİ or ONAYLANMADI; conditions with owner and date |

Risk quality: "data breach" or "KVKK non-compliance" are not risks. Better: "support staff can open customers' skin photos in the admin panel without an access log"; "the marketing opt-out is not checked in the new recommendation e-mail"; "kitchen clips showing staff faces are kept 90 days while the metric needs 7".

the user signs the PIA; conditions go to Asana with owners. Run `z2o-core:teslim-kontrolu` before the file leaves.

## Doğrulanmadı

kvkk.gov.tr and mevzuat.gov.tr could not be opened on 2026-10-01:
- Whether KVKK or Board guidance requires an impact assessment, and any Board list of high-risk processing.
- KVKK conditions for special category data after Law 7499, and rules on children's data and parental consent (kit summary in [kvkk.md](kvkk.md)).
