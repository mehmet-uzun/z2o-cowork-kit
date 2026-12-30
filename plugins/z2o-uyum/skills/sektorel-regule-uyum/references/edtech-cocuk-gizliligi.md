# EdTech & Child-Directed Product Privacy Checklist (COPPA, GDPR-K, UK AADC, TR KVKK)

Operational compliance guide for apps, games, and learning platforms used by children, parents, or schools. Not legal advice.

## 1. Age Thresholds & Parental Consent

| Jurisdiction | Age Threshold | Core Requirement |
|---|---|---|
| US (COPPA) | Under 13 | Verifiable Parental Consent (VPC) before collecting persistent identifiers, voice, video, geolocation, or behavioral profiles |
| EU (GDPR Art. 8 / GDPR-K) | 13 to 16 (member-state dependent) | Verifiable holder-of-parental-responsibility consent; plain-language child-friendly notices |
| UK (Age Appropriate Design Code / AADC) | Under 18 | High-privacy defaults, geolocation off by default, no nudge techniques pushing data sharing |
| Türkiye (KVKK 6698) | Under 18 (minor) | Explicit consent through legal guardian; strict data minimization and localized aydınlatma metni |

## 2. Mandatory Product & UX Guardrails

1. **Neutral age gate:** never hint at the "right" age to pass; persist age failure cleanly without collecting PII.
2. **Parental gate before external links or purchases:** protect external URLs, social links, review prompts, and paywalls/in-app purchases behind an adult-only verification step.
3. **Zero behavioral advertising & third-party ad SDK hygiene:** disable IDFA/GAID behavioral ad networks, retargeting pixels, and cross-app tracking in child-directed flows; verify Apple Kids Category & Google Play Families Policy requirements before store submission (`z2o-pazarlama:aso`).
4. **No dark patterns or pester-power CTAs:** never address the child with "ask your parents to buy Premium" (prohibited under EU UCPD Annex I/28 and TR advertising regulations; check `z2o-uyum:reklam-iddialari`).
5. **Child imagery & media assets:** never generate or upload identifiable photos/likenesses of children in AI tools or ads without documented guardian release; default to illustration or licensed stock.
6. **AI & voice features:** if using camera pose tracking or voice recognition, prefer on-device processing with zero raw video/audio retention; document data flow in a PIA (`z2o-uyum:kvkk-gdpr`).

## 3. School / B2B2C EdTech Readiness (FERPA / School DPA)

- Separate student learning records from marketing databases; prohibit selling or reusing student data for unrelated AI model training.
- Provide a school-ready DPA, data retention/deletion schedule (end-of-term purge), and parent opt-out procedure.
- Separate research on a pedagogical method from efficacy claims about your specific app unless backed by a documented study.
