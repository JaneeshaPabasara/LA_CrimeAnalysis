# LA Crime Pattern Analysis 2020–2024
**Data source:** LAPD Crime Data — data.lacity.org  
**Dataset:** 1,004,894 incidents | Jan 2020 – Dec 2024  
**Prepared by:** Janeesha Pabasara  

---

## Project Objective
Identify actionable crime patterns across LAPD divisions using 5 years of incident data
to support patrol scheduling, resource allocation, and clearance rate improvement decisions.

---

## Key Findings

### Finding 1 — Vehicle crime dominates (18% of all incidents)
Vehicle Stolen is the #1 crime type with **115,184 incidents (11.5%)**.
Combined with Burglary from Vehicle (63,515), vehicle-related crime accounts for
**~18% of all reported incidents**. Battery - Simple Assault is #2 with 74,821 incidents.

### Finding 2 — Crime peaks at noon and Friday evenings
- **Peak hour: 12:00 (noon)** — 67,806 incidents recorded at this hour alone
- The **12pm–8pm window** accounts for the majority of daily incidents across all 7 days
- **Friday 17:00–18:00** is the single highest-crime cell in the week
- **Safest window: 2am–6am** — consistently lowest across all days
- Implication: patrol concentration should shift heavily toward afternoon hours

### Finding 3 — Pacific division has the worst clearance rate: 12.8%
Fewer than 1 in 8 cases is resolved in Pacific division.

| Area | Total Crimes | Clearance Rate |
|---|---|---|
| Pacific | 59,513 | 12.8% |
| Central | 69,668 | 14.3% |
| West LA | 45,725 | 15.4% |
| Hollywood | 52,429 | 15.7% |
| Newton | 49,173 | 15.7% |

These 5 divisions represent the highest unresolved caseload risk in the city.

### Finding 4 — Weapon use is statistically determined by crime type
A chi-square test confirms weapon involvement is not random across crime types:
- **χ² = 326,812 | df = 4 | p < 0.001**
- Battery involves weapons in ~100% of cases (strong-arm / hands / feet)
- Vehicle Stolen and Identity Theft involve weapons in under 0.1% of cases
- Result: weapon-focused interventions should target violent crime categories only

### Finding 5 — Crime trend and forecast
- Overall trend shows a **gradual decline from 2020 peaks (~20,000/month)**
- Prophet model projects **~14,000–17,000 incidents/month for Q1 2025**
- Note: sharp decline in late 2024 reflects LAPD's transition to NIBRS reporting,
  not a genuine crime reduction — data becomes incomplete from mid-2024

---

## Recommendations

1. **Shift patrol concentration to 12pm–8pm** across all divisions.
   The afternoon window shows 2–3× higher incident rates than 2am–6am every day of the week.

2. **Prioritise clearance support in Pacific and Central divisions.**
   Both have high volume AND the lowest clearance rates, creating compounding backlog.
   Dedicated detective resources or case review programmes would have the highest impact here.

3. **Target vehicle theft prevention in 77th Street and Central.**
   These two divisions combine for the highest total incidents with vehicle crimes as the
   leading category. Targeted anti-theft campaigns and bait car programmes are recommended.

---

## Data Limitations
- Dataset covers Jan 2020–Dec 2024. LAPD transitioned to NIBRS reporting mid-2024,
  causing incomplete data in the final months. Treat 2024 H2 figures as underestimates.
- 0.2% of records (2,240 rows) had missing coordinates (LAT=0, LON=0) and were
  excluded from geographic analysis.
- Incident counts reflect reported crimes only, not convictions or confirmed incidents.
- Victim age field contains 269,315 unknown/zero values (~27%) excluded from age analysis.

---

## Tools & Methodology
| Tool | Purpose |
|---|---|
| SQLite + DBeaver | Data loading, exploratory SQL, clearance rate queries |
| Tableau Prep Builder | ETL cleaning flow, calculated fields, .hyper export |
| Python (Pandas, Prophet, Scipy) | Descriptive stats, forecasting, chi-square test |
| Streamlit + Folium | Interactive web dashboard with map |
| Tableau Desktop | 4-sheet executive dashboard with filter actions |
