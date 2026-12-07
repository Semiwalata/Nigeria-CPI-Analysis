# Nigeria CPI & Inflation Analysis (Power BI & Python)

## Executive Summary

An end-to-end macroeconomic analytics project examining Nigeria's Consumer Price Index (CPI) and inflation dynamics across national trends, urban-rural disparities, expenditure categories, and state-level dispersion. Built using a reproducible **Python → Processed Excel → Power BI Star Schema** pipeline to translate multi-dimensional price data into executive-ready insights.

---

## Architecture & Workflow Overview

```text
Raw CPI Dataset (data/raw/)
       │
       ▼  Python Cleaning & Validation (scripts/clean_cpi_data.py, explore_cpi.py)
Processed Analytical Tables (data/processed/)
       │
       ▼  Star Schema Modeling & 11 Custom DAX Measures (dax/measures.dax)
Interactive 3-Page Power BI Report (Nigeria_CPI_PowerBI_Analysis.pbix)
```

- **Data Engineering (`scripts/` & `data/`):** Raw CPI records are cleaned, standardized, and split into structured analytical extracts (`National`, `Urban`, `Rural`, `Category`, and `State`).
- **Data Modeling (`Dim_Date`, `Dim_Category`, `Dim_State`):** Modeled as a clean star schema connecting 3 shared dimension tables to 5 fact tables so time-series and cross-segment filters stay consistent.

### Star Schema Data Model

![Star Schema Data Model](images/data_model_star_schema.png)

---

## Key DAX Measures & Analytical Logic

All **11 custom DAX measures** are documented in [`dax/measures.dax`](dax/measures.dax) and formatted with custom format strings to preserve precision and avoid summing non-additive index values.

- **Non-Additive Index & Rate Aggregations (`AVERAGE`):**
  ```dax
  Avg Urban CPI = AVERAGE('Urban_CPI_Extract'[CPI Index])
  ```
  _Ensures multi-period comparisons reflect true average price levels rather than distorted cumulative sums._
- **Food vs. Headline Spread (`pp`):**
  ```dax
  Food vs Headline Spread (pp) = [Food YoY (%)] - [Headline YoY (%)]
  ```
  _Tracks whether staple food inflation is outpacing or trailing overall headline price growth._
- **Urban vs. Rural CPI Gap:**
  ```dax
  Urban vs Rural CPI Gap = [Avg Urban CPI] - [Avg Rural CPI]
  ```
  _Quantifies the persistent index-point cost-of-living premium between urban and rural areas._

---

## Dashboard Walkthrough & Key Macroeconomic Findings

### 1. National Overview

![National Overview](images/page1_national_overview.png)

- **Macro Benchmarks:** Average Headline YoY inflation stands at **20.44%**, Food YoY at **19.77%**, and Core YoY at **20.91%** (`-0.67 pp` Food-vs-Headline spread across the observed window).
- **Seasonal Trajectory:** Food YoY surges above Headline YoY through mid-to-late year before both indicators moderate steadily toward December, mirrored by negative month-over-month adjustments in January and late Q3/Q4.

### 2. Urban vs. Rural & Category Dynamics

![Urban vs. Rural & Category Dynamics](images/page2_urban_category_drivers.png)

- **Persistent Urban Price Premium:** Average Urban CPI (**127.99**) remains consistently higher than Average Rural CPI (**125.95**), maintaining an average spatial gap of **2.04 index points** throughout the calendar cycle.
- **Category Pressure:** Average index levels across **Services**, **All Items**, **Goods**, **Food**, and **Energy** highlight broad-based price elevation led slightly by Services.

### 3. State-Level Inflation Breakdown

![State-Level Inflation Breakdown](images/page3_state_breakdown.png)

- **Food-Driven State Pressure:** Across states, average Food YoY (**20.04%**) outpaces All-Items YoY (**15.49%**) by more than **4.5 percentage points**.
- **Wide Geographic Dispersion:** State All-Items YoY ranges from highs in **Adamawa (33.03%)** and **Yobe (25.21%)** down to **Ebonyi (9.19%)**, demonstrating sharp regional variation in household price pressure.

---

## Repository Structure

```text
Nigeria-CPI-Analysis/
├── data/
│   ├── raw/                  # Original working CPI workbook
│   └── processed/            # Cleaned & structured analytical extracts
├── dax/
│   └── measures.dax          # All 11 documented Power BI DAX measures
├── images/                   # Power BI report pages & star schema screenshots
├── outputs/                  # Exploratory Python chart exports
├── scripts/                  # Python data cleaning & EDA scripts
├── Nigeria_CPI_PowerBI_Analysis.pbix
└── README.md
```

## Tools & Technologies

- **Business Intelligence:** Power BI Desktop, DAX, Power Query, Star Schema Modeling
- **Data Preparation & EDA:** Python (Pandas, Matplotlib/Seaborn), Microsoft Excel
- **Version Control:** Git & GitHub

---

## Strategic Takeaways & Analytical Implications

- **Localized Policy & Pricing Strategy:** National headline figures (`20.44%`) mask severe regional dispersion (`9.19%` in Ebonyi vs. `33.03%` in Adamawa). Businesses and policymakers operating across Nigeria cannot rely solely on national averages for regional wage adjustments, supply-chain budgeting, or targeted food interventions.
- **Urban Cost-of-Living Buffer:** Because urban price levels maintain a consistent ~2-point premium over rural markets alongside elevated Services index levels, compensation and consumer pricing models in metropolitan centers require distinct cost-of-living indexing.
- **Seasonal Procurement Timing:** The recurring mid-year surge in food inflation followed by Q4 moderation underscores the value of forward inventory contracting ahead of Q2/Q3 seasonal tightening.
