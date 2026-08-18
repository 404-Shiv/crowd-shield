import sqlite3
import os
import json

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "crowdshield.db")

def get_db_connection():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Cameras
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS cameras (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            rtsp_url TEXT
        )
    ''')
    
    # Zones
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS zones (
            id TEXT PRIMARY KEY,
            camera_id TEXT NOT NULL,
            name TEXT NOT NULL,
            polygon_coords TEXT,
            max_capacity INTEGER DEFAULT 150,
            FOREIGN KEY(camera_id) REFERENCES cameras(id)
        )
    ''')
    
    # Incidents
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS incidents (
            id TEXT PRIMARY KEY,
            camera_id TEXT NOT NULL,
            start_time TEXT NOT NULL,
            end_time TEXT,
            peak_risk_level TEXT,
            status TEXT NOT NULL,
            action_taken TEXT,
            FOREIGN KEY(camera_id) REFERENCES cameras(id)
        )
    ''')
    
    # Reports
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS reports (
            id TEXT PRIMARY KEY,
            incident_id TEXT NOT NULL,
            summary TEXT,
            cause TEXT,
            action_taken TEXT,
            outcome TEXT,
            created_at TEXT NOT NULL,
            FOREIGN KEY(incident_id) REFERENCES incidents(id)
        )
    ''')
    
    # Seed default camera & zone if empty
    cursor.execute("SELECT COUNT(*) FROM cameras")
    if cursor.fetchone()[0] == 0:
        cursor.execute(
            "INSERT INTO cameras (id, name, rtsp_url) VALUES (?, ?, ?)",
            ("cam_main", "Main Gate Sector 4 CCTV", "sample_crowd.mp4")
        )
        polygon = json.dumps([[10, 10], [90, 10], [90, 90], [10, 90]])
        cursor.execute(
            "INSERT INTO zones (id, camera_id, name, polygon_coords, max_capacity) VALUES (?, ?, ?, ?, ?)",
            ("zone_a", "cam_main", "Zone A - North Concourse", polygon, 150)
        )
        cursor.execute(
            "INSERT INTO zones (id, camera_id, name, polygon_coords, max_capacity) VALUES (?, ?, ?, ?, ?)",
            ("zone_b", "cam_main", "Zone B - Exit Corridor D", polygon, 100)
        )

    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print("Database initialized at", DB_PATH)
