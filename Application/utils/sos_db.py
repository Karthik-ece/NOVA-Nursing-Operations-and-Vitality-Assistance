import sqlite3
import os
from datetime import datetime


# =====================================================
# DATABASE PATH
# =====================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

DB_PATH = os.path.join(
    BASE_DIR,
    "nova.db"
)


# =====================================================
# DATABASE CONNECTION
# =====================================================

def get_connection():
    return sqlite3.connect(DB_PATH)


# =====================================================
# CREATE SOS TABLE
# =====================================================

def create_sos_table():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sos_alerts (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            resident TEXT NOT NULL,

            room TEXT NOT NULL,

            message TEXT,

            triggered_at TEXT NOT NULL,

            status TEXT NOT NULL DEFAULT 'Active',

            acknowledged_at TEXT

        )
    """)

    connection.commit()
    connection.close()


# =====================================================
# ADD SOS ALERT
# =====================================================

def add_sos_alert(
    resident,
    room,
    message="Emergency SOS triggered"
):

    create_sos_table()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO sos_alerts
        (
            resident,
            room,
            message,
            triggered_at,
            status
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        resident,
        room,
        message,
        datetime.now().strftime(
            "%d/%m/%Y %I:%M:%S %p"
        ),
        "Active"
    ))

    connection.commit()
    connection.close()


# =====================================================
# GET ALL SOS ALERTS
# =====================================================

def get_sos_alerts():

    create_sos_table()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            id,
            resident,
            room,
            message,
            triggered_at,
            status,
            acknowledged_at
        FROM sos_alerts
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    connection.close()

    alerts = []

    for row in rows:

        alerts.append({
            "id": row[0],
            "resident": row[1],
            "room": row[2],
            "message": row[3],
            "triggered_at": row[4],
            "status": row[5],
            "acknowledged_at": row[6]
        })

    return alerts


# =====================================================
# GET ACTIVE SOS ALERTS
# =====================================================

def get_active_sos_alerts():

    create_sos_table()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            id,
            resident,
            room,
            message,
            triggered_at,
            status,
            acknowledged_at
        FROM sos_alerts
        WHERE status = 'Active'
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    connection.close()

    alerts = []

    for row in rows:

        alerts.append({
            "id": row[0],
            "resident": row[1],
            "room": row[2],
            "message": row[3],
            "triggered_at": row[4],
            "status": row[5],
            "acknowledged_at": row[6]
        })

    return alerts


# =====================================================
# GET ACKNOWLEDGED SOS HISTORY
# =====================================================

def get_acknowledged_sos():

    create_sos_table()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            id,
            resident,
            room,
            message,
            triggered_at,
            status,
            acknowledged_at
        FROM sos_alerts
        WHERE status = 'Acknowledged'
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    connection.close()

    alerts = []

    for row in rows:

        alerts.append({
            "id": row[0],
            "resident": row[1],
            "room": row[2],
            "message": row[3],
            "triggered_at": row[4],
            "status": row[5],
            "acknowledged_at": row[6]
        })

    return alerts


# =====================================================
# ACKNOWLEDGE SOS
# =====================================================

def acknowledge_sos(sos_id):

    create_sos_table()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE sos_alerts
        SET
            status = 'Acknowledged',
            acknowledged_at = ?
        WHERE id = ?
    """, (
        datetime.now().strftime(
            "%d/%m/%Y %I:%M:%S %p"
        ),
        sos_id
    ))

    connection.commit()
    connection.close()


# =====================================================
# DELETE SOS
# =====================================================

def delete_sos(sos_id):

    create_sos_table()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM sos_alerts
        WHERE id = ?
    """, (sos_id,))

    connection.commit()
    connection.close()


# =====================================================
# CREATE TABLE WHEN MODULE LOADS
# =====================================================

create_sos_table()