# LA Crime Analytics Platform (2020–2024)

End-to-end BI project: SQL → Python → Tableau Prep → Streamlit → Tableau Desktop  
**Dataset:** LAPD Crime Data 2020–2024 — 1,004,894 incidents (data.lacity.org)

---

## Key Findings
1. **Vehicle Stolen is the #1 crime** — 115,184 incidents (11.5% of total)
2. **Crime peaks at noon** — the 12pm–8pm window dominates all 7 days; Friday 17:00–18:00 is the highest single cell
3. **Pacific division has the worst clearance rate: 12.8%** — fewer than 1 in 8 cases resolved
4. **Weapon use is crime-type specific** — χ²=326,812, p<0.001 confirms the association is not random

---

## Tools Used
| Tool | Role |
|---|---|
| SQLite + DBeaver | Data loading, exploratory queries, clearance rate analysis |
| Tableau Prep Builder | Cleaning flow, calculated fields (Hour of Day, Day of Week, Valid Coords), .hyper export |
| Python — Pandas, Prophet, Scipy | Descriptive stats, monthly forecasting, chi-square test |
| Python — Streamlit, Folium, Plotly | Interactive web dashboard with heatmap and crime map |
| Tableau Desktop | 4-sheet executive dashboard with linked filter actions |

---

## Live Links
- **Streamlit Dashboard:** *(add link after deploying to share.streamlit.io)*
- **Tableau Public:** *(add link after publishing)*

---

## Project Structure
```
crime_analytics_project/
├── app.py                        # Streamlit dashboard
├── data/
│   ├── raw/
│   │   ├── crime_data.csv        # Original LAPD dataset (1M rows)
│   │   └── crime.db              # SQLite database
│   └── clean/
│       ├── crime_clean.hyper     # Tableau Prep output (for Tableau Desktop)
│       └── crime_geo.csv         # Rows with valid coordinates (for mapping)
├── notebooks/
│   ├── analysis.py               # Descriptive stats, forecast, heatmap, chi-square
│   └── validation.py             # Data quality checks
├── sql/
│   └── transformations.sql       # Monthly trend, clearance rate, top crimes
├── tableu/
│   └── crime_analytics.twbx      # Tableau packaged workbook
└── reports/
    └── executive_summary.md      # 2-page findings report
```

---

## How to Run the Streamlit Dashboard
```bash
# Clone and set up
git clone https://github.com/YOUR_USERNAME/lapd-crime-analytics
cd lapd-crime-analytics
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# Run
streamlit run app.py
```

---

## Data Note
This dataset was frozen when LAPD transitioned to NIBRS reporting in 2024.
The drop in incident counts from mid-2024 onwards reflects incomplete reporting,
not a genuine crime reduction. Treated here as historical analysis (2020–2024).
