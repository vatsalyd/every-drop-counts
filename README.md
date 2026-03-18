# 💧 Water Management — India Farm Success Stories
### DSL251 · Data Analysis & Visualization · Mini-Project

> *"Every drop saved is a future harvest secured."*

A data storytelling project analyzing **21 documented farm success stories** across India under the theme of **Water Management**. Built for DSL251 at IIT Bhilai, this project goes beyond analysis — it tells a structured narrative about how Indian farmers turned water scarcity into opportunity.

---

## 📌 Project Overview

| Detail | Info |
|--------|------|
| **Course** | DSL251 — Data Analysis & Visualization |
| **Theme** | 5.2 — Water Management |
| **Student** | Vatsal Yadav · Roll No: B24DS036 |
| **Dataset** | FarmSuccess Categorized (`Water Management` sheet) |
| **Cases Analyzed** | 21 success stories across 14 Indian states |

---

## 🗂️ Repository Structure

```
📦 water-management-dsl251/
├── 📄 water_management_report.pdf     ← Full analytical report (A, B deliverables)
├── 🌐 dashboard.html                  ← Interactive storytelling dashboard (C deliverable)
├── 📊 charts/
│   ├── chart1_strategy_freq.png       ← Strategy frequency bar chart
│   ├── chart2_outcomes_lollipop.png   ← Quantified outcomes lollipop
│   ├── chart3_cg_applicability.png    ← CG applicability stacked bar
│   ├── chart4_climate_donut.png       ← Climate challenge donut
│   ├── chart5_geo_bubble.png          ← Geographic bubble map
│   ├── chart6_cost_impact.png         ← Cost vs. impact scatter
│   └── chart7_before_after.png        ← Before/after comparison
├── 📓 report.py                       ← PDF generation script (ReportLab)
├── 📓 charts.py                       ← Visualization generation script (Matplotlib)
└── 📄 README.md
```

---

## 📦 Deliverables

### A · Analytical Report (PDF)
A fully formatted, multi-section report following the rubric structure:

- **Executive Summary** — Key stats, who should care and why
- **Problem Framing** — Why water management is India's most critical agricultural challenge
- **Data Overview** — Variable descriptions, 6 documented data quality issues and resolutions
- **Insights & Patterns** — 7 charts, trend analysis, outliers, and unexpected findings
- **Story Arc** — Structured narrative: Context → Conflict → Resolution → Impact
- **Extra Credit** — Thematic comparison, policy memo, and uncertainty discussion
- **Conclusion** — Actionable summary for Chhattisgarh

### B · Visualization Portfolio (7 Charts, 5+ Types)

| # | Chart Type | Insight Title |
|---|---|---|
| 1 | Horizontal Bar | Micro-irrigation & Farm Ponds dominate the playbook |
| 2 | Lollipop / Dot Plot | 40–87% gains achieved across strategies |
| 3 | Stacked Bar | Every micro-irrigation case rates High for Chhattisgarh |
| 4 | Donut Chart | Drought & scarcity define 57% of all contexts |
| 5 | Geographic Bubble Map | Success spans 14 states across India |
| 6 | Quadrant Scatter | Low-cost methods match high-tech in impact |
| 7 | Before / After Bars | Five step-change farm transformations |

### C · Storytelling Artifact — Interactive Dashboard
A self-contained `dashboard.html` file. Open in any browser — no server needed.

**Features:**
- 📊 Live Chart.js visualizations (strategy, climate, CG applicability, outcomes, cost/impact)
- 🃏 All 21 case study cards with filterable view (by CG relevance, strategy, women-led)
- 📖 Narrative captions guiding the audience through the story arc
- 🗺️ Before/after visual comparisons
- 📋 Prioritized policy recommendation table
- 🔍 Scroll-spy navigation with section highlights

---

## 📊 Key Findings

- **Micro-irrigation leads** — 6 of 21 cases use drip/sprinkler; delivers up to **80% yield gain** and **49% water savings**
- **Low-cost ≠ low-impact** — Traditional systems like Bihar's Ahar-Pyne and Bundelkhand's Havelis match capital-intensive solutions
- **Women are quiet champions** — 5 of 21 stories are women-led, including a **Rs 45 Lakh turnover** from barren land using only water harvesting trenches
- **Chhattisgarh can replicate** — 13 of 21 cases rate "High" or "Very High" in CG applicability, directly supporting the NGGB scheme
- **Community × water = systemic change** — Village-level cooperation reversed migration and restored groundwater across multiple cases

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| `Python 3.12` | Core scripting |
| `ReportLab` | PDF report generation |
| `Matplotlib` + `Seaborn` | Static chart visualizations |
| `Pandas` + `OpenPyXL` | Data loading and cleaning |
| `NumPy` | Derived numeric computations |
| `Chart.js` (CDN) | Interactive dashboard charts |
| `HTML / CSS / JS` | Self-contained dashboard artifact |

---

## 🚀 Running Locally

**Generate charts:**
```bash
pip install matplotlib seaborn pandas openpyxl numpy
python charts.py
```

**Generate PDF report:**
```bash
pip install reportlab
python report.py
```

**Open the dashboard:**
```bash
# Just open the file in any browser
open dashboard.html
```

---

## 🏗️ Story Arc

```
CONTEXT          →    CONFLICT          →    RESOLUTION        →    IMPACT
─────────────────     ─────────────────      ─────────────────      ─────────────────
60% of India's        Five distinct          Solutions across        Yields +17–87%
agriculture is        crisis types:          the full spectrum:      Income Rs 18k–45L
rain-fed. Water       drought, depletion,    drip tech, farm         Migration reversed
stress is not a       runoff waste,          ponds, watershed,       Barren land greened
future risk —         spring collapse,       traditional revival,    Women leading
it's today's          salinization.          ecological restore.     Year-round farming.
reality.
```

---

## 📜 AI Usage Declaration

AI tools (Claude, Anthropic) were used for:
- Grammar refinement and phrasing
- Visualization ideation

All **data interpretation**, **chart creation**, **insight generation**, and **narrative construction** are the original work of the author.

---

## 📄 License

This project was submitted as academic coursework for DSL251 at IIT Bhilai. Not licensed for commercial use.
