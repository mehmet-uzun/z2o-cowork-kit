# MedTech, HealthTech & Cosmetics Readiness (EU MDR 2017/745 & ISO 13485)

Operational checklist for founders and product/marketing teams building health, wellness, dermatology/cosmetics AI, or clinical software. Not legal or regulatory counsel.

## 1. Intended Purpose & Qualification Boundary (Wellness vs Medical Device)

Under EU MDR 2017/745 Art. 2(1), marketing copy, App Store screenshots, and sales decks define **intended purpose** just as much as the technical specification.

| Signal | Likely Qualification | Action |
|---|---|---|
| Diagnoses, predicts, monitors, or treats disease/injury (e.g. acne/melanoma diagnosis, arrhythmia detection, dosage recommendation) | Medical Device Software (MDSW) under MDR Annex VIII Rule 11 (usually Class IIa or higher) | Stop general wellness launch; engage QA/RA specialist and Notified Body path |
| Cosmetic routine recommendation, non-clinical visual hydration/appearance tracking, general fitness/mindfulness coaching | Non-medical consumer / cosmetic support (if zero diagnostic or therapeutic language) | Enforce strict disclaimer + remove clinical/doctor visuals; audit copy with `z2o-uyum:reklam-iddialari` |

## 2. MDR Technical File Readiness (Annex II & Annex III)

If classified as MDSW, prepare and version-control:
1. Device description, software architecture, and intended purpose statement.
2. Risk management file per ISO 14971 (hazard analysis, clinical risk-benefit, residual risk).
3. Software lifecycle documentation per IEC 62304 (SOUP list, verification & validation protocols).
4. Clinical Evaluation Plan (CEP) & Report (CER) under Annex XIV (benchmark datasets, demographic bias checks, real-world clinical evidence).
5. Post-Market Surveillance (PMS) plan, vigilance reporting procedure, and PSUR cadence.
6. EU AI Act overlap: MDSW using AI is typically **High-Risk AI** under EU AI Act Annex I; align QMS and technical documentation with `z2o-uyum:eu-ai-act`.

## 3. ISO 13485 QMS & CAPA Core Controls

- **Document control:** unique document IDs, version history, review/approval signatures, controlled distribution.
- **Design & development controls:** design inputs -> outputs -> verification -> validation -> design transfer.
- **Supplier & cloud control:** quality agreements and BAA/DPA with cloud/AI infrastructure vendors (`z2o-uyum:kvkk-gdpr`).
- **CAPA loop:** nonconformity log -> root-cause analysis -> corrective/preventive action -> effectiveness verification.
- **Internal audit & management review:** scheduled cadence with independent reviewer and dated minutes.

## 4. Cosmetics & Digital Health Claim Red Lines

- Never use white-coat/physician imagery or synthetic AI "doctors" endorsing consumer products.
- Never claim "%X reduction" without the study method, sample size, duration, and test report on file.
- Separate wellness/cosmetic features from clinical diagnostic modules in both UI and marketing.
