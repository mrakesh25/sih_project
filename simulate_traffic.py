import sqlite3
import random
import time
from datetime import datetime

DB_FILE = 'traffic.db'

# Congestion levels
congestion_levels = ['Low', 'Medium', 'High']

def generate_traffic():
    total_vehicles = random.randint(20, 120)  # realistic vehicle count
    average_speed = random.randint(20, 60)    # km/h
    # Determine congestion based on vehicles & speed
    if total_vehicles > 90 or average_speed < 30:
        congestion = 'High'
    elif total_vehicles > 50 or average_speed < 40:
        congestion = 'Medium'
    else:
        congestion = 'Low'
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return total_vehicles, congestion, average_speed, timestamp

def insert_traffic_data():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    total_vehicles, congestion, avg_speed, ts = generate_traffic()
    cursor.execute(
        "INSERT INTO traffic_stats (total_vehicles, congestion_level, average_speed, timestamp) VALUES (?, ?, ?, ?)",
        (total_vehicles, congestion, avg_speed, ts)
    )
    conn.commit()
    conn.close()
    print(f"Inserted: {ts} | Vehicles: {total_vehicles} | Speed: {avg_speed} | Congestion: {congestion}")

if __name__ == "__main__":
    print("Starting traffic simulation... Press Ctrl+C to stop.")
    try:
        while True:
            insert_traffic_data()
            time.sleep(60)  # insert every 60 seconds
    except KeyboardInterrupt:
        print("Simulation stopped.")
