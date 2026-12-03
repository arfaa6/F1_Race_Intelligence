# Formula 1 Race Intelligence Dashboard — Project Documentation

## 1. Project Overview & Problem Statement
The **Formula 1 Race Intelligence** project analyzes 17 seasons (2010–2026) of Formula 1 competition data across **6,464 race outcomes**, **10 competing teams**, and **29 Grand Prix circuits**. It is designed to support:
- **Team Performance Strategists:** Benchmarking championship points trajectories, evaluating starting tyre compounds (`Soft`, `Medium`, `Hard`, `Intermediate`), and identifying strong driver/nationality pools.
- **Motorsport Broadcast Analysts:** Tracking driver leaderboards, countries hosting the most Grand Prix rounds, and podium distributions for broadcast graphics.
- **Technical Regulation Analysts:** Examining DNF failure patterns (`Engine`, `Hydraulics`, `Mechanical`, `Brake Failure`, `Gearbox`, `Collision`) across teams, circuits, and regulation eras.

## 2. Data Collection & Schema Setup
- **Source Structure:** Multi-sheet workbook with **13,750+ combined rows** across **5 sheets** (`circuits`, `race_results`, `championship_standings`, `lap_intelligence`, and `qualifying_results`) and **41 validated columns**, with `race_results` holding **6,464 rows**.
- **Tableau Connection & Relationships:** Loaded into Tableau and configured as an **extract** for fast rendering across all **9 visualizations** and **9 story scenes**. `race_results`, `lap_intelligence`, and `qualifying_results` connect via `race_id` and `circuit_id`, `circuits` links on `circuit_id`, and `championship_standings` is modeled independently for constructor standings.

## 3. Data Preparation & Calculations
- **Missing Values & Data Types:** Retained DNF records with `dnf_reason` populated to support reliability analysis while excluding null `gap_to_leader_s` values from gap-based aggregations. Verified numeric measures (points, laps led, DRS overtakes, air temperature, lap times) alongside categorical dimensions (driver, team, country, circuit type, tyre compound, and DNF reason).
- **Calculated Fields & Parameters:**
  - **DNF Count:** Counts race retirements by DNF reason.
  - **Points Cumulative:** Tracks running points totals per driver across seasons.
  - **Top N Parameter:** Integer parameter (default: `10`) dynamically controlling how many top entries appear on leaderboard views.
- **Global Controls:** Synchronized **DNF Reason** and **Year of Race Date** dropdown filters alongside the **Top N Parameter** across interactive views.

## 4. Data Visualization & Dashboard Design
Built **9 visualizations** on a dark-mode (`#0B0D10` / `#14181F` / `#191E27` with `#1A1D24` story callouts, white text, and F1 red `#E10600` accents) broadcast analytics layout:
1. **KPI Summary Cards (4 KPIs):** Seasons in Play (`17`), Race Outcomes Logged (`6,464`), Competing Teams (`10`), and Circuits Showcased (`29`).
2. **Geographic Map:** Global driver / Grand Prix nation distribution.
3. **Driver Reliability Analysis:** Stacked bar chart broken down by DNF reason.
4. **Driver Performance Leaderboard:** Leaderboard view controlled by the `Top N` parameter.
5. **Team Performance Ranking:** Team comparison bar view.
6. **Team Championship Performance Analysis:** Season-by-season championship trend analysis.
7. **Tyre Compound Usage Distribution:** Breakdown across `Soft`, `Medium`, `Hard`, and `Intermediate` compounds.
8. **Country-Wise Race Participation:** Host nation participation view.
9. **Podium Achievements by Driver and Team:** Packed bubble chart of podium outcomes.

## 5. 9-Scene Data Story & Performance Testing
- **9-Scene Narrative Story:** Guides viewers step-by-step through the analysis:
  1. Global scale overview (KPIs)
  2. Geographic driver distribution
  3. Driver reliability and DNF analysis (dark-themed `#1A1D24` note box verified)
  4. Individual driver performance leaderboard
  5. Team performance ranking
  6. Season-by-season championship analysis
  7. Tyre strategy patterns
  8. Country-level race participation
  9. Podium achievement distribution across drivers and teams
- **Performance & UI Testing:** Verified Tableau Public extract rendering, dark-theme contrast on Scene 3 after republishing, filter/parameter responsiveness (`DNF Reason`, `Year of Race Date`, `Top N Parameter`), and embedded rendering inside the Flask web app.

## 6. Tableau Public Publishing, Flask Web App & Deliverables
- **Tableau Public:** Published both the interactive dashboard (`F1RaceIntelligence`) and the 9-scene story (`Story1`) to Tableau Public for browser access and embedding.
- **Flask Web Integration & Hosting:** Built a Flask application (`web_app/app.py` and `web_app/templates/index.html`) embedding both the dashboard and story, configured with `requirements.txt` (`flask`, `gunicorn`) for deployment via `gunicorn --chdir web_app app:app` on Render.
- **Submission Deliverables:** Includes the **GitHub Repository Link**, **Live Demo Link**, screenshots/walkthrough, and completed SmartBridge phase templates for `myskillwallet.ai`.