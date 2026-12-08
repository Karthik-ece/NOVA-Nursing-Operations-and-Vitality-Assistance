import sqlite3
import os
from datetime import datetime


# =========================================================
# DATABASE PATH
# =========================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

DB_PATH = os.path.join(
    BASE_DIR,
    "nova.db"
)


# =========================================================
# CONNECTION
# =========================================================

def get_connection():

    return sqlite3.connect(
        DB_PATH
    )


# =========================================================
# CREATE TABLE
# =========================================================

def create_alert_table():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alerts (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            alert_type TEXT NOT NULL,

            title TEXT NOT NULL,

            message TEXT NOT NULL,

            created_at TEXT NOT NULL,

            status TEXT NOT NULL DEFAULT 'Active',

            resolved_at TEXT

        )
    """)

    connection.commit()

    connection.close()


# =========================================================
# ADD ALERT
# =========================================================

def add_alert(
    alert_type,
    title,
    message
):

    create_alert_table()

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO alerts
        (
            alert_type,
            title,
            message,
            created_at,
            status
        )

        VALUES (?, ?, ?, ?, ?)
    """, (

        alert_type,

        title,

        message,

        datetime.now().strftime(
            "%d/%m/%Y %I:%M:%S %p"
        ),

        "Active"

    ))

    connection.commit()

    connection.close()


# =========================================================
# GET ALL ALERTS
# =========================================================

def get_alerts():

    create_alert_table()

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            id,
            alert_type,
            title,
            message,
            created_at,
            status,
            resolved_at

        FROM alerts

        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    connection.close()

    alerts = []

    for row in rows:

        alerts.append({

            "id": row[0],

            "type": row[1],

            "title": row[2],

            "message": row[3],

            "created_at": row[4],

            "status": row[5],

            "resolved_at": row[6]

        })

    return alerts


# =========================================================
# GET ACTIVE ALERTS
# =========================================================

def get_active_alerts():

    create_alert_table()

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            id,
            alert_type,
            title,
            message,
            created_at,
            status,
            resolved_at

        FROM alerts

        WHERE status = 'Active'

        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    connection.close()

    alerts = []

    for row in rows:

        alerts.append({

            "id": row[0],

            "type": row[1],

            "title": row[2],

            "message": row[3],

            "created_at": row[4],

            "status": row[5],

            "resolved_at": row[6]

        })

    return alerts


# =========================================================
# GET RESOLVED ALERTS
# =========================================================

def get_resolved_alerts():

    create_alert_table()

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            id,
            alert_type,
            title,
            message,
            created_at,
            status,
            resolved_at

        FROM alerts

        WHERE status = 'Resolved'

        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    connection.close()

    alerts = []

    for row in rows:

        alerts.append({

            "id": row[0],

            "type": row[1],

            "title": row[2],

            "message": row[3],

            "created_at": row[4],

            "status": row[5],

            "resolved_at": row[6]

        })

    return alerts


# =========================================================
# RESOLVE ALERT
# =========================================================

def resolve_alert(alert_id):

    create_alert_table()

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        UPDATE alerts

        SET
            status = 'Resolved',
            resolved_at = ?

        WHERE id = ?
    """, (

        datetime.now().strftime(
            "%d/%m/%Y %I:%M:%S %p"
        ),

        alert_id

    ))

    connection.commit()

    connection.close()


# =========================================================
# DELETE ALERT
# =========================================================

def delete_alert(alert_id):

    create_alert_table()

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM alerts

        WHERE id = ?
    """, (

        alert_id,

    ))

    connection.commit()

    connection.close()


# =========================================================
# INITIALIZE
# =========================================================

create_alert_table()