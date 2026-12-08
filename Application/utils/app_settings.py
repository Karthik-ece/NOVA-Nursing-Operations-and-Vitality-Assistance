# =========================================================
# N.O.V.A. APPLICATION SETTINGS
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
# CREATE SETTINGS TABLE
# =========================================================

def create_settings_table():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS app_settings (

            id INTEGER PRIMARY KEY,

            nurse_station_name TEXT NOT NULL,

            facility_name TEXT NOT NULL,

            voice_alerts TEXT NOT NULL DEFAULT 'ON',

            refresh_interval INTEGER NOT NULL DEFAULT 30

        )
    """)

    connection.commit()

    # -----------------------------------------------------
    # CREATE DEFAULT SETTINGS
    # -----------------------------------------------------

    cursor.execute(
        "SELECT COUNT(*) FROM app_settings"
    )

    count = cursor.fetchone()[0]

    if count == 0:

        cursor.execute("""
            INSERT INTO app_settings
            (
                id,
                nurse_station_name,
                facility_name,
                voice_alerts,
                refresh_interval
            )

            VALUES (?, ?, ?, ?, ?)
        """, (
            1,
            "N.O.V.A. Nurse Station",
            "N.O.V.A. Care Facility",
            "ON",
            30
        ))

        connection.commit()

    connection.close()


# =========================================================
# GET SETTINGS
# =========================================================

def get_settings():

    create_settings_table()

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            nurse_station_name,
            facility_name,
            voice_alerts,
            refresh_interval

        FROM app_settings

        WHERE id = 1
    """)

    row = cursor.fetchone()

    connection.close()

    if row:

        return {
            "nurse_station_name": row[0],
            "facility_name": row[1],
            "voice_alerts": row[2],
            "refresh_interval": row[3]
        }

    return {
        "nurse_station_name": "N.O.V.A. Nurse Station",
        "facility_name": "N.O.V.A. Care Facility",
        "voice_alerts": "ON",
        "refresh_interval": 30
    }


# =========================================================
# SAVE SETTINGS
# =========================================================

def save_settings(settings):

    create_settings_table()

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        UPDATE app_settings

        SET
            nurse_station_name = ?,
            facility_name = ?,
            voice_alerts = ?,
            refresh_interval = ?

        WHERE id = 1
    """, (

        settings["nurse_station_name"],

        settings["facility_name"],

        settings["voice_alerts"],

        settings["refresh_interval"]

    ))

    connection.commit()

    connection.close()


# =========================================================
# INITIALIZE SETTINGS
# =========================================================

create_settings_table()