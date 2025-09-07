from flask import Flask, render_template, jsonify
import sqlite3
import csv
from flask import Response


app = Flask(__name__)

# -------------------
# Helper function to get traffic data from DB
# -------------------
def get_traffic_data():
    conn = sqlite3.connect('traffic.db')
    cursor = conn.cursor()

    # Get last 10 entries for charts
    cursor.execute("SELECT total_vehicles, average_speed, congestion_level, timestamp FROM traffic_stats ORDER BY id DESC LIMIT 10")
    rows = cursor.fetchall()
    rows.reverse()  # so the oldest comes first

    labels = [row[3] for row in rows]  # timestamp
    total_vehicles_list = [row[0] for row in rows]
    avg_speed_list = [row[1] for row in rows]
    congestion_list = [row[2] for row in rows]

    # Latest values for cards
    if rows:
        latest_total = rows[-1][0]
        latest_speed = rows[-1][1]
        latest_congestion = rows[-1][2]
    else:
        latest_total = latest_speed = 0
        latest_congestion = "Low"

    conn.close()

    return {
        "labels": labels,
        "total_vehicles_list": total_vehicles_list,
        "avg_speed_list": avg_speed_list,
        "congestion_list": congestion_list,
        "total_vehicles": latest_total,
        "average_speed": latest_speed,
        "congestion_level": latest_congestion
    }

# -------------------
# Routes
# -------------------

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/api/traffic")
def api_traffic():
    data = get_traffic_data()
    return jsonify(data)
@app.route("/export_csv")
def export_csv():
    conn = sqlite3.connect('traffic.db')
    cursor = conn.cursor()
    cursor.execute("SELECT id, total_vehicles, average_speed, congestion_level, timestamp FROM traffic_stats ORDER BY id ASC")
    rows = cursor.fetchall()
    conn.close()

    # Create CSV in memory
    def generate():
        # Header
        yield 'ID,Total Vehicles,Average Speed,Congestion Level,Timestamp\n'
        # Data rows
        for row in rows:
            yield ','.join(map(str, row)) + '\n'

    return Response(generate(), mimetype='text/csv',
                    headers={"Content-Disposition": "attachment; filename=traffic_data.csv"})

# -------------------
# Main
# -------------------
if __name__ == "__main__":
    app.run(debug=True)
