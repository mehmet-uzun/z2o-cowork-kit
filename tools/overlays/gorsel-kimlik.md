## Generation and data (kit overlay)

- Image generation goes through the Higgsfield connector; credit and approval rules are in `z2o-pazarlama:gorsel-video-uretimi`. Scripts or references that call Gemini, MuAPI or other image APIs with API keys are not used in Cowork: keep their prompt structure and send it to Higgsfield.
- The local search scripts and CSV data in this skill need only Python; run them in the session shell.
- The verbal identity (voice, taglines) stays in `z2o-core:marka-sesi`; this skill covers the visual side.
- No real person's likeness, no children's faces, no other company's trademark in a generated logo; check the TÜRKPATENT and WIPO databases before a logo is adopted and mark this as a check item.
