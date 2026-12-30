# Hardware & Edge-AI Operations (BOM, MOQ, Site Rollout & RMA)

Operational playbook for teams shipping physical devices, kiosks, cameras, sensors, or edge-AI appliances alongside software.

## 1. BOM & Landed Unit Cost Sheet

Build and reconcile every hardware quote in `.xlsx` with live formulas (never estimate silently):

| Layer | Items to Verify |
|---|---|
| Core BOM | Compute module, camera/sensor, enclosure, power supply, mounting, cables, packaging |
| Manufacturing & QA | Assembly labor, burn-in test, calibration, QC inspection (AQL), scrap allowance (3-5%) |
| Logistics & Customs | Freight (air vs sea), insurance, customs duties, local brokerage, inland delivery |
| Certification & Compliance | CE / FCC / RoHS / TSE / electrical safety testing amortized across batch size |
| Warranty & Spares | Spare-unit buffer (typically 3-10% of deployed fleet) + reverse logistics reserve |

Always model 3 volume tiers (Pilot 10-25 units, Early Rollout 100 units, Scale 500+ units) and highlight single-source long-lead components (`> 8 weeks` lead time) plus MOQ cash-flow lockups.

## 2. Site Survey & Field Readiness Checklist

Before shipping hardware to a customer site, confirm in writing:
- Power supply specifications, backup/UPS needs, and surge protection.
- Network connectivity (wired Ethernet vs Wi-Fi/LTE fallback), firewall outbound ports, and bandwidth budget.
- Physical mounting dimensions, lighting/environmental conditions (temperature, dust, humidity), and local installation responsibility.
- Remote management prerequisites: OTA update channel, device health heartbeat, and local reboot recovery procedure.

## 3. Field Acceptance & RMA Warranty Loop

- Tie installation sign-off to a concrete contractual Acceptance Test Protocol (`z2o-operasyon:teknik-dokuman`).
- Define RMA severity SLAs clearly: DOA replacement window, advance swap vs return-to-base repair, customer-damage exclusions, and spare-pool replenishment triggers.
- Log recurring field failure modes per hardware revision and feed root causes into engineering and supplier reviews (`references/vendor-review.md`).
