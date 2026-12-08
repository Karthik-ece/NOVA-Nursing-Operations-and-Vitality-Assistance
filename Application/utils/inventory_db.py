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
# GET DATABASE CONNECTION
# =========================================================

def get_connection():

    return sqlite3.connect(DB_PATH)


# =========================================================
# GET INVENTORY
# =========================================================

def get_inventory():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            id,
            name,
            resident,
            dosage,
            schedule,
            stock,
            expiry,
            status,
            given_today,
            given_time
        FROM medications
        ORDER BY id
    """)

    rows = cursor.fetchall()

    connection.close()

    inventory = []

    for row in rows:

        inventory.append({

            "id": row[0],

            "name": row[1],

            "resident": row[2],

            "dosage": row[3],

            "schedule": row[4],

            "stock": row[5],

            "expiry": row[6],

            "status": row[7],

            "given_today": bool(row[8]),

            "given_time": row[9]

        })

    return inventory