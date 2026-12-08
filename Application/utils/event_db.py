# =========================================================
# N.O.V.A. EVENT DATABASE
# =========================================================

import sqlite3
import os


# =========================================================
# DATABASE LOCATION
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
# DATABASE CONNECTION
# =========================================================

def get_connection():

    return sqlite3.connect(
        DB_PATH
    )


# =========================================================
# CREATE EVENTS TABLE
# =========================================================

def create_event_table():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS events (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            message TEXT NOT NULL,

            timestamp TEXT NOT NULL

        )
    """)

    connection.commit()

    connection.close()


# =========================================================
# ADD EVENT
# =========================================================

def add_event(message):

    create_event_table()

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO events
        (
            message,
            timestamp
        )

        VALUES (?, ?)
    """, (
        message,
        __import__("datetime").datetime.now().strftime(
            "%d/%m/%Y %I:%M:%S %p"
        )
    ))

    connection.commit()

    connection.close()


# =========================================================
# GET EVENTS
# =========================================================

def get_events():

    create_event_table()

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            id,
            message,
            timestamp

        FROM events

        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    connection.close()

    events = []

    for row in rows:

        events.append({

            "id": row[0],

            "message": row[1],

            "timestamp": row[2]

        })

    return events


# =========================================================
# DELETE EVENT
# =========================================================

def delete_event(event_id):

    create_event_table()

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM events

        WHERE id = ?
    """, (
        event_id,
    ))

    connection.commit()

    connection.close()


# =========================================================
# INITIALIZE EVENT TABLE
# =========================================================

create_event_table()