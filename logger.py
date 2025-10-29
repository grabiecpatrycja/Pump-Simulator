import sqlite3
from typing import Any, Dict

def init_db() -> None:
    con = sqlite3.connect('pump_logs.db')
    cursor = con.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS pump_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            state TEXT,
            temperature REAL,
            pressure REAL,
            flow REAL,
            current REAL,
            voltage REAL,
            error_code TEXT,
            error_repaired BOOLEAN
        )
    ''')
    con.commit()
    con.close()

def log_to_db(entry: Dict[str, Any]) -> None:
    con = sqlite3.connect('pump_logs.db')
    cursor = con.cursor()

    cursor.execute('''
        INSERT INTO pump_logs (
            timestamp, state, temperature, pressure, flow, current, voltage, error_code, error_repaired
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        entry['timestamp'],
        entry['state'],
        entry['temperature'],
        entry['pressure'],
        entry['flow'],
        entry['current'],
        entry['voltage'],
        entry['error_code'],
        entry['error_repaired']
    ))
    con.commit()
    con.close()