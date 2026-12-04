# Formula 1 Race Intelligence (2010–2026)

An end-to-end Motorsport Business Intelligence and Web Analytics application analyzing **17 Formula 1 seasons (2010–2026)** across **6,464 race outcomes**, **10 competing teams**, and **29 circuits**, built with **Tableau Public** and **Flask**.

## Project Links
- **Live Demo Link (Render / PythonAnywhere):** https://f1-race-intelligence-l047.onrender.com/
- **GitHub Repository Link:** `https://github.com/arfaa6/F1_Race_Intelligence
- **Tableau Public Interactive Dashboard:** [F1 Race Intelligence Dashboard](https://public.tableau.com/views/F1_Race_Intelligence_17960399093600/F1RaceIntelligence)
- **Tableau Public 9-Scene Data Story:** [F1 Race Intelligence 9-Scene Story](https://public.tableau.com/views/F1_Race_Intelligence_17960399093600/Story1)

---

## Dataset & Data Modeling Overview
- **Dataset Scope:** Multi-sheet workbook containing **13,750+ total rows** and **41 validated columns** across 5 sheets: `circuits`, `race_results` (`6,464` rows), `championship_standings`, `lap_intelligence`, and `qualifying_results`.
- **Tableau Extract & Relationships:** Configured in extract mode for fast dashboard and story rendering. `race_results`, `lap_intelligence`, and `qualifying_results` connect on `race_id` and `circuit_id`, `circuits` links on `circuit_id`, and `championship_standings` supports constructor championship analysis.
- **Calculated Fields & Parameters:** Includes `DNF Count`, `Points Cumulative`, and `Top N Parameter` (default: `10`), paired with synchronized `DNF Reason` and `Year of Race Date` global controls.

---

## Dashboard & 9-Scene Story Highlights
- **9 Dashboard Visualizations:** KPI Summary Cards (`17` Seasons, `6,464` Race Outcomes, `10` Teams, `29` Circuits), Geographic Map, Driver Reliability Stacked Bar Chart, Top-N Driver Leaderboard, Team Performance Ranking, Season Championship Trend Chart, Tyre Compound Distribution (`Soft`, `Medium`, `Hard`, `Intermediate`), Country-Wise Race Participation, and Podium Achievements Packed Bubble Chart.
- **9-Scene Data Story:** Walks through global scale, geographic distribution, DNF reliability, top drivers, team rankings, seasonal trends, tyre compounds, country participation, and podium achievements.

---

## Repository Structure
```text
F1_Race_Intelligence/
├── data/
├── templete/
├── tableau/
├── web_app/
│   ├── app.py
│   └── templates/
│       └── index.html
├── docs/
│   └── project documentation.md
├── .gitignore
├── requirements.txt
└── README.md

Local Setup & Run

BASH

pip install -r requirements.txt
python web_app/app.py

Open http://127.0.0.1:5000 in your browser.