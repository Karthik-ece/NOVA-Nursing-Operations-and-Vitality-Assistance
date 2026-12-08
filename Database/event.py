import sqlite3
from datetime import datetime

# TO GET EVENT DETAILS FROM BLE

def log_event(patient_id, event_type, zone):
    conn = sqlite3.connect("nova.db")
    cursor = conn.cursor()

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status = "Active" 
    
    cursor.execute("""
        INSERT INTO events(
            patient_id,
            event_type,
            zone,
            timestamp,
            status
        )
        VALUES(?,?,?,?,?)
    """, (
        patient_id,
        event_type,
        zone,
        timestamp,
        status
    ))

    conn.commit()

    if cursor.rowcount == 0:
        print("Event could not be logged.")
    else:
        print("Event logged successfully!")

    conn.close()


def view_events():
    conn = sqlite3.connect("nova.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM events
        ORDER BY timestamp DESC
    """)

    rows = cursor.fetchall()

    if len(rows) == 0:
        print("No events found.")
    else:
        print("\n----- EVENT HISTORY -----")
        for row in rows:
            print(row)

    conn.close()


def view_active_events():
    conn = sqlite3.connect("nova.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM events
        WHERE status = 'Active'
        ORDER BY timestamp DESC
    """)

    rows = cursor.fetchall()

    if len(rows) == 0:
        print("No active events.")
    else:
        print("\n----- ACTIVE EVENTS -----")
        for row in rows:
            print(row)

    conn.close()


def view_patient_events(patient_id):
    conn = sqlite3.connect("nova.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM events
        WHERE patient_id = ?
        ORDER BY timestamp DESC
    """, (patient_id,))

    rows = cursor.fetchall()

    if len(rows) == 0:
        print("No events found for this patient.")
    else:
        print("\n----- PATIENT EVENT HISTORY -----")
        for row in rows:
            print(row)

    conn.close()


def resolve_event(event_id):
    conn = sqlite3.connect("nova.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE events
        SET status = 'Resolved'
        WHERE event_id = ?
    """, (event_id,))

    conn.commit()

    if cursor.rowcount == 0:
        print("Event not found.")
    else:
        print("Event resolved successfully!")

    conn.close()