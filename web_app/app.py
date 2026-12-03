import os
from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    project_meta = {
        "title": "Formula 1 Race Intelligence",
        "subtitle": "Championship Telemetry, Reliability & Strategy Analysis (2010–2026)",
        "seasons": "17",
        "race_outcomes": "6,464",
        "teams": "10",
        "circuits": "29",
        "total_rows": "13,750+",
        "sheets_count": "5",
        "columns_count": "41",
        "visualizations_count": "9",
        "story_scenes_count": "9",
        "default_top_n": 10,
        "tableau_dashboard_url": "https://public.tableau.com/views/F1_Race_Intelligence_17960399093600/F1RaceIntelligence",
        "tableau_story_url": "https://public.tableau.com/views/F1_Race_Intelligence_17960399093600/Story1",
        "github_url": "https://github.com/arfaa6/F1_Race_Intelligence",
        "demo_url": "https://f1-race-intelligence-l047.onrender.com/"
    }
    return render_template("index.html", meta=project_meta)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=False, host="0.0.0.0", port=port)