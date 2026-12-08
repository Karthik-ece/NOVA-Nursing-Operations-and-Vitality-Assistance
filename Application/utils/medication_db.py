# =========================================================
# N.O.V.A. MEDICATION DATABASE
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

    return sqlite3.connect(DB_PATH)


# =========================================================
# CREATE MEDICATION TABLE
# =========================================================

def create_medication_table():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS medications (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            resident TEXT NOT NULL,

            dosage TEXT NOT NULL,

            schedule TEXT NOT NULL,

            stock INTEGER NOT NULL,

            expiry TEXT NOT NULL,

            status TEXT DEFAULT 'Due',

            given_today INTEGER DEFAULT 0,

            given_time TEXT

        )
    """)

    connection.commit()
    connection.close()


# =========================================================
# ADD DEFAULT MEDICINES
# =========================================================

def add_initial_medications():

    create_medication_table()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM medications"
    )

    count = cursor.fetchone()[0]

    if count == 0:

        medicines = [

            (
                "Paracetamol",
                "Ravi Kumar",
                "500 mg",
                "8:00 AM",
                20,
                "15/09/2026",
                "Due",
                0,
                None
            ),

            (
                "Amoxicillin",
                "Lakshmi Devi",
                "250 mg",
                "10:00 AM",
                10,
                "20/10/2026",
                "Due",
                0,
                None
            ),

            (
                "Vitamin D",
                "Suresh Kumar",
                "1000 IU",
                "1:00 PM",
                8,
                "30/11/2026",
                "Due",
                0,
                None
            )

        ]

        cursor.executemany("""
            INSERT INTO medications
            (
                name,
                resident,
                dosage,
                schedule,
                stock,
                expiry,
                status,
                given_today,
                given_time
            )

            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)

        """, medicines)

        connection.commit()

    connection.close()


# =========================================================
# GET ALL MEDICATIONS
# =========================================================

def get_medications():

    create_medication_table()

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

    medications = []

    for row in rows:

        medications.append({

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

    return medications


# =========================================================
# ADD MEDICATION
# =========================================================

def add_medication(medicine):

    create_medication_table()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO medications
        (
            name,
            resident,
            dosage,
            schedule,
            stock,
            expiry,
            status,
            given_today,
            given_time
        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)

    """, (

        medicine["name"],

        medicine["resident"],

        medicine["dosage"],

        medicine["schedule"],

        medicine["stock"],

        medicine["expiry"],

        medicine.get(
            "status",
            "Due"
        ),

        int(
            medicine.get(
                "given_today",
                False
            )
        ),

        medicine.get(
            "given_time"
        )

    ))

    connection.commit()
    connection.close()


# =========================================================
# UPDATE MEDICATION
# =========================================================

def update_medication(medicine):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE medications

        SET

            name = ?,

            resident = ?,

            dosage = ?,

            schedule = ?,

            stock = ?,

            expiry = ?,

            status = ?,

            given_today = ?,

            given_time = ?

        WHERE id = ?

    """, (

        medicine["name"],

        medicine["resident"],

        medicine["dosage"],

        medicine["schedule"],

        medicine["stock"],

        medicine["expiry"],

        medicine.get(
            "status",
            "Due"
        ),

        int(
            medicine.get(
                "given_today",
                False
            )
        ),

        medicine.get(
            "given_time"
        ),

        medicine["id"]

    ))

    connection.commit()
    connection.close()


# =========================================================
# DELETE MEDICATION
# =========================================================

def delete_medication(medicine_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        DELETE FROM medications
        WHERE id = ?
        """,
        (medicine_id,)
    )

    connection.commit()
    connection.close()


# =========================================================
# INITIALIZE DATABASE
# =========================================================

create_medication_table()

add_initial_medications()