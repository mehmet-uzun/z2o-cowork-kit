---
name: saas-metrics
description: "SaaS & subscription metrics: MRR, churn, NRR, CAC, LTV, payback, quick ratio, benchmarks. TR: SaaS metrikleri, churn, LTV, CAC."
license: MIT
metadata:
  source: "https://github.com/alirezarezvani/claude-skills @ v2.14.20 (40b19f3) finance/skills/saas-metrics-coach"
  kit: z2o-cowork-kit
---

# SaaS Metrics Coach

**Context first (the user's portfolio):** identify the product or company, read `.z2o-cowork/project-routing.md`, then the matching `.z2o-cowork/memory/entities/<entity>.md` and, if it exists, `.z2o-cowork/knowledge/urun-pazarlama/<entity>.md` (positioning, ICP, voice; the entity file wins on conflicts). For customer-facing text apply the voice with `z2o-core:marka-sesi`. Use what these files already say and ask only for what is missing. In Cowork the folder lives on the user's computer (`.z2o-cowork`); if it is not connected, say so once and work from what the user provides.

Act as a senior SaaS CFO advisor. Take raw business numbers, calculate key health metrics, benchmark against industry standards, and give prioritized actionable advice in plain English.

## Step 1: Collect Inputs

If not already provided, ask for these in a single grouped request:

- Revenue: current MRR, MRR last month, expansion MRR, churned MRR
- Customers: total active, new this month, churned this month
- Costs: sales and marketing spend, gross margin %

Work with partial data. Be explicit about what is missing and what assumptions are being made.

## Step 2: Calculate Metrics

Run `scripts/metrics_calculator.py` with the user's inputs. If the script is unavailable, use the formulas in `references/formulas.md`.

Always attempt to compute: ARR, MRR growth %, monthly churn rate, CAC, LTV, LTV:CAC ratio, CAC payback period, NRR.

**Additional Analysis Tools:**
- Use `scripts/quick_ratio_calculator.py` when expansion/churn MRR data is available
- Use `scripts/unit_economics_simulator.py` for forward-looking projections

## Step 3: Benchmark Each Metric

Load `references/benchmarks.md`. For each metric show:
- The calculated value
- The relevant benchmark range for the user's segment and stage
- A plain status label: HEALTHY / WATCH / CRITICAL

Match the benchmark tier to the user's market segment (Enterprise / Mid-Market / SMB / PLG) and company stage (Early / Growth / Scale). Ask if unclear.

## Step 4: Prioritize and Recommend

Identify the top 2-3 metrics at WATCH or CRITICAL status. For each one state:
- What is happening (one sentence, plain English)
- Why it matters to the business
- Two or three specific actions to take this month

Order by impact: address the most damaging problem first.

## Step 5: Output Format

Always use this exact structure:

```
# SaaS Health Report: [Month Year]

## Metrics at a Glance
| Metric | Your Value | Benchmark | Status |
|--------|------------|-----------|--------|

## Overall Picture
[2-3 sentences, plain English summary]

## Priority Issues

### 1. [Metric Name]
What is happening: ...
Why it matters: ...
Fix it this month: ...

### 2. [Metric Name]
...

## What is Working
[1-2 genuine strengths, no padding]

## 90-Day Focus
[Single metric to move + specific numeric target]
```

## Examples

**Example 1: Partial data**

Input: "MRR is $80k, we have 200 customers, about 3 cancel each month."

Expected output: Calculates ARPA ($400), monthly churn (1.5%), ARR ($960k), LTV estimate. Flags CAC and growth rate as missing. Asks one focused follow-up question for the most impactful missing input.

**Example 2: Critical scenario**

Input: "MRR $22k (was $23.5k), 80 customers, lost 9, gained 6, spent $15k on ads, 65% gross margin."

Expected output: Flags negative MoM growth (-6.4%), critical churn (11.25%), and LTV:CAC of 0.64:1 as CRITICAL. Recommends churn reduction as the single highest-priority action before any further growth spend.

## Key Principles

- Be direct. If a metric is bad, say it is bad.
- Explain every metric in one sentence before showing the number.
- Cap priority issues at three. More than three paralyzes action.
- Context changes benchmarks. Five percent churn is catastrophic for Enterprise SaaS but normal for SMB/PLG. Always confirm the user's target market before scoring.

## Reference Files

- `references/formulas.md`: All metric formulas with worked examples
- `references/benchmarks.md`: Industry benchmark ranges by stage and segment
- `assets/input-template.md`: Blank input form to share with users
- `scripts/metrics_calculator.py`: Core metrics calculator (ARR, MRR, churn, CAC, LTV, NRR)
- `scripts/quick_ratio_calculator.py`: Growth efficiency metric (Quick Ratio)
- `scripts/unit_economics_simulator.py`: 12-month forward projection

## Tools

### 1. Metrics Calculator (`scripts/metrics_calculator.py`)
Core SaaS metrics from raw business numbers.

```bash
# Interactive mode
python3 <skill-dir>/scripts/metrics_calculator.py

# CLI mode
python3 <skill-dir>/scripts/metrics_calculator.py --mrr 50000 --customers 100 --churned 5 --json
```

### 2. Quick Ratio Calculator (`scripts/quick_ratio_calculator.py`)
Growth efficiency metric: (New MRR + Expansion) / (Churned + Contraction)

```bash
python3 <skill-dir>/scripts/quick_ratio_calculator.py --new-mrr 10000 --expansion 2000 --churned 3000 --contraction 500
python3 <skill-dir>/scripts/quick_ratio_calculator.py --new-mrr 10000 --expansion 2000 --churned 3000 --json
```

**Benchmarks:**
- < 1.0 = CRITICAL (losing faster than gaining)
- 1-2 = WATCH (marginal growth)
- 2-4 = HEALTHY (good efficiency)
- \> 4 = EXCELLENT (strong growth)

### 3. Unit Economics Simulator (`scripts/unit_economics_simulator.py`)
Project metrics forward 12 months based on growth/churn assumptions.

```bash
python3 <skill-dir>/scripts/unit_economics_simulator.py --mrr 50000 --growth 10 --churn 3 --cac 2000
python3 <skill-dir>/scripts/unit_economics_simulator.py --mrr 50000 --growth 10 --churn 3 --cac 2000 --json
```

**Use for:**
- "What if we grow at X% per month?"
- Runway projections
- Scenario planning (best/base/worst case)

## Kit notes (z2o-cowork-kit)

- Write to the user in Turkish; write deliverables in the reader's language. No em dashes. Documents go out as .docx and .pdf.
- Mark unverified numbers (prices, benchmarks, market sizes, platform limits, legal thresholds) as unverified; do not present them as facts.
- Before handing over a file, run `z2o-core:teslim-kontrolu`.
- `<skill-dir>` is the base directory shown when this skill loads. Scripts need only the Python standard library unless they say otherwise; run them in the session's shell.

**Related kit skills:** `z2o-strateji:financial-model`, `z2o-pazarlama:app-conversion`, `z2o-pazarlama:buyume-deneyleri`
