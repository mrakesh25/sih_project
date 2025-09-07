import sqlite3
import random
import time
from datetime import datetime

def create_table():
    conn = sqlite3.connect('traffic.db')
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS traffic_stats (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        total_vehicles INTEGER,
                        average_speed REAL,
                        congestion_level TEXT,
                        timestamp TEXT
                    )''')
    conn.commit()
    conn.close()

def insert_random_data():
    conn = sqlite3.connect('traffic.db')
    cursor = conn.cursor()

    total_vehicles = random.randint(20, 100)
    average_speed = round(random.uniform(20, 60), 2)
    
    # Congestion based on vehicles
    if total_vehicles > 80:
        congestion = "High"
    elif total_vehicles > 50:
        congestion = "Medium"
    else:
        congestion = "Low"

    timestamp = datetime.now().strftime('%H:%M:%S')
    cursor.execute('INSERT INTO traffic_stats (total_vehicles, average_speed, congestion_level, timestamp) VALUES (?, ?, ?, ?)',
                   (total_vehicles, average_speed, congestion, timestamp))
    conn.commit()
    conn.close()
    print(f"Inserted: {total_vehicles}, {average_speed}, {congestion}, {timestamp}")

if __name__ == "__main__":
    create_table()
    while True:
        insert_random_data()
        time.sleep(10)  # Insert every 10 seconds
