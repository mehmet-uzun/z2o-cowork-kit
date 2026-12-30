# Hybrid Hardware + SaaS / AI Unit Economics & Quote Guardrails

Reference for `z2o-satis:efor-kapsam` and `z2o-satis:proposal` when pricing deals that combine physical hardware, custom setup/integration effort, and recurring software or AI inference fees.

## 1. Never Blend Three Different Margin Profiles

Always separate commercial quotes into three distinct lines (internally and, where strategic, commercially):

| Component | Cost Driver | Target Guardrail | Common Trap |
|---|---|---|---|
| Hardware (CapEx or Lease) | Landed BOM + freight + customs + spares + RMA | Protect positive hardware gross margin or explicit payback window | Subsidizing hardware without a minimum binding software term |
| Implementation & Site Setup (NRE) | 3-point PERT P80 effort (`efor_hesap.py`) + site visits + acceptance | Price fixed-scope milestones with written exclusions & change-order rates | Giving away custom integrations "to close the pilot" |
| Recurring Software & AI (OpEx) | Cloud hosting + per-interaction / per-camera AI inference + support SLA | Verify unit gross margin at realistic peak usage (P90 volume), not average | Flat unlimited AI pricing whose inference cost flips negative on heavy customers |

## 2. AI Inference Margin Floor Check

Before quoting a flat per-seat or per-site recurring fee on an AI-powered product:
1. Measure or bound tokens / frames / API calls per unit per day at both median and P90 usage.
2. Compute monthly variable AI + cloud cost per active unit using current provider pricing (mark date and verify; never guess).
3. Enforce a clear usage tier, fair-use cap, or overage mechanism in the proposal and SOW (`z2o-uyum:sozlesme-hukuk`).

## 3. Pilot-to-Rollout Commercial Bridge

- Define pilot duration, exact success KPIs, hardware ownership/return terms if the customer does not convert, and pre-agreed rollout unit pricing before the pilot starts.
- Never let a discounted pilot price silently become the baseline anchor for a 100-site rollout without volume commitments.
