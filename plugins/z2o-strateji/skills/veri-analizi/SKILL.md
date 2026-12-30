---
name: veri-analizi
description: "Data analysis on CSV, Excel, or SQL: profiling, KPIs, statistics, pilot/A/B results, dashboards. TR: veri analizi, istatistik, dashboard."
license: Apache-2.0
metadata:
  source: "https://github.com/anthropics/knowledge-work-plugins @ main (da38ec1) data/skills/analyze"
  kit: z2o-cowork-kit
---

# Veri analizi (data analysis)

**Context first (the user's portfolio):** identify the product or company, read `.z2o-cowork/project-routing.md`, then the matching `.z2o-cowork/memory/entities/<entity>.md` and, if it exists, `.z2o-cowork/knowledge/urun-pazarlama/<entity>.md` (positioning, ICP, voice; the entity file wins on conflicts). For customer-facing text apply the voice with `z2o-core:marka-sesi`. Use what these files already say and ask only for what is missing. In Cowork the folder lives on the user's computer (`.z2o-cowork`); if it is not connected, say so once and work from what the user provides.

## Which file to read

Load only what the request needs:

- Profiling a new dataset, gaps and quality issues: [references/explore-data.md](references/explore-data.md)
- Significance tests, outliers and trends: [references/statistics.md](references/statistics.md)
- Designing a pilot or impact study (pilot versus control stores, causality): [references/pilot-study-design.md](references/pilot-study-design.md)
- Checking an analysis before it is shared: [references/validate.md](references/validate.md)
- Analytical SQL for Postgres or BigQuery: [references/sql.md](references/sql.md)
- A single-file dashboard with KPI cards and filters: [references/dashboard.md](references/dashboard.md)
- Defining KPIs: formula, source, owner, threshold and action, vanity check: [references/kpi-karti.md](references/kpi-karti.md)



Answer a data question, from a quick lookup to a full analysis to a formal report.

## Usage

```
/analyze <natural language question>
```

## Workflow

### 1. Understand the Question

Parse the user's question and determine:

- **Complexity level**:
  - **Quick answer**: Single metric, simple filter, factual lookup (e.g., "How many users signed up last week?")
  - **Full analysis**: Multi-dimensional exploration, trend analysis, comparison (e.g., "What's driving the drop in conversion rate?")
  - **Formal report**: Comprehensive investigation with methodology, caveats, and recommendations (e.g., "Prepare a quarterly business review of our subscription metrics")
- **Data requirements**: Which tables, metrics, dimensions, and time ranges are needed
- **Output format**: Number, table, chart, narrative, or combination

### 2. Gather Data

**If a data warehouse MCP server is connected:**

1. Explore the schema to find relevant tables and columns
2. Write SQL query(ies) to extract the needed data
3. Execute the query and retrieve results
4. If the query fails, debug and retry (check column names, table references, syntax for the specific dialect)
5. If results look unexpected, run sanity checks before proceeding

**If no data warehouse is connected:**

1. Ask the user to provide data in one of these ways:
   - Paste query results directly
   - Upload a CSV or Excel file
   - Describe the schema so you can write queries for them to run
2. If writing queries for manual execution, use the `z2o-strateji:veri-analizi (sql reference)` skill for dialect-specific best practices
3. Once data is provided, proceed with analysis

### 3. Analyze

- Calculate relevant metrics, aggregations, and comparisons
- Identify patterns, trends, outliers, and anomalies
- Compare across dimensions (time periods, segments, categories)
- For complex analyses, break the problem into sub-questions and address each

### 4. Validate Before Presenting

Before sharing results, run through validation checks:

- **Row count sanity**: Does the number of records make sense?
- **Null check**: Are there unexpected nulls that could skew results?
- **Magnitude check**: Are the numbers in a reasonable range?
- **Trend continuity**: Do time series have unexpected gaps?
- **Aggregation logic**: Do subtotals sum to totals correctly?

If any check raises concerns, investigate and note caveats.

### 5. Present Findings

**For quick answers:**
- State the answer directly with relevant context
- Include the query used (collapsed or in a code block) for reproducibility

**For full analyses:**
- Lead with the key finding or insight
- Support with data tables and/or visualizations
- Note methodology and any caveats
- Suggest follow-up questions

**For formal reports:**
- Executive summary with key takeaways
- Methodology section explaining approach and data sources
- Detailed findings with supporting evidence
- Caveats, limitations, and data quality notes
- Recommendations and suggested next steps

### 6. Visualize Where Helpful

When a chart would communicate results more effectively than a table:

- Use the `data-visualization` skill to select the right chart type
- Generate a Python visualization or build it into an HTML dashboard
- Follow visualization best practices for clarity and accuracy

## Examples

**Quick answer:**
```
/analyze How many new users signed up in December?
```

**Full analysis:**
```
/analyze What's causing the increase in support ticket volume over the past 3 months? Break down by category and priority.
```

**Formal report:**
```
/analyze Prepare a data quality assessment of our customer table -- completeness, consistency, and any issues we should address.
```

## Tips

- Be specific about time ranges, segments, or metrics when possible
- If you know the table names, mention them to speed up the process
- For complex questions, Claude may break them into multiple queries
- Results are always validated before presentation -- if something looks off, Claude will flag it

## Kit notes (z2o-cowork-kit)

- Write to the user in Turkish; write deliverables in the reader's language. No em dashes. Documents go out as .docx and .pdf.
- Mark unverified numbers (prices, benchmarks, market sizes, platform limits, legal thresholds) as unverified; do not present them as facts.
- Before handing over a file, run `z2o-core:teslim-kontrolu`.
- Connector placeholders written as `~~category` map to the user's tools: ~~chat is Slack; ~~email is Gmail (Outlook through Microsoft 365); ~~calendar is Google Calendar; ~~cloud storage and ~~knowledge base are Google Drive, SharePoint or .z2o-cowork on the Mac; ~~project tracker is Asana. Other categories (CRM, support platform, product analytics, data warehouse, design tool, meeting transcription, HRIS) are not connected: work from what the user provides and say so once.
- Charts follow the built-in dataviz skill; a dashboard meant to be reopened is published as an artifact.

**Related kit skills:** `z2o-pazarlama:buyume-raporu`, `z2o-pazarlama:buyume-deneyleri`, `z2o-strateji:saas-metrics`
