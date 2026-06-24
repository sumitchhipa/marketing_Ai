import sys
from pathlib import Path
import subprocess

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT_DIR))

from flask import Flask, render_template, redirect
from database.connection import get_connection

app = Flask(
    __name__,
    template_folder="../templates",
    static_folder="../static"
)


@app.route("/")
def dashboard():

    conn = get_connection()
    cursor = conn.cursor()

    # Latest Campaign Data
    cursor.execute("""
        SELECT
            c.campaign_name,
            c.platform,
            MAX(p.spend),
            MAX(p.ctr),
            MAX(p.conversions),
            MAX(p.roas)

        FROM campaigns c

        LEFT JOIN performance p
        ON c.id = p.campaign_id

        GROUP BY c.campaign_name, c.platform

        ORDER BY c.campaign_name
    """)

    campaigns = cursor.fetchall()

    # Total Campaigns
    cursor.execute("""
        SELECT COUNT(DISTINCT campaign_name)
        FROM campaigns
    """)
    total_campaigns = cursor.fetchone()[0]

    # Critical Campaigns
    cursor.execute("""
        SELECT COUNT(*)
        FROM performance
        WHERE roas < 1
    """)
    critical_campaigns = cursor.fetchone()[0]

    # Healthy Campaigns
    cursor.execute("""
        SELECT COUNT(*)
        FROM performance
        WHERE roas >= 1
    """)
    healthy_campaigns = cursor.fetchone()[0]

    # Total Actions
    cursor.execute("""
        SELECT COUNT(*)
        FROM actions
    """)
    total_actions = cursor.fetchone()[0]

    # Recent Actions
    cursor.execute("""
        SELECT
            c.campaign_name,
            a.action,
            a.status,
            a.created_at

        FROM actions a

        JOIN campaigns c
        ON a.campaign_id = c.id

        ORDER BY a.id DESC

        LIMIT 10
    """)

    recent_actions = cursor.fetchall()

    conn.close()

    return render_template(
        "dashboard.html",
        campaigns=campaigns,
        total_campaigns=total_campaigns,
        critical_campaigns=critical_campaigns,
        healthy_campaigns=healthy_campaigns,
        total_actions=total_actions,
        recent_actions=recent_actions
    )


@app.route("/run-analysis")
def run_analysis():

    subprocess.run(
        ["uv", "run", "main.py"]
    )

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)

