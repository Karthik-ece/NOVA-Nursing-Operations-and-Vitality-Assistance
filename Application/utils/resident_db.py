# =========================================================
# N.O.V.A. RESIDENT DATABASE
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
# CREATE RESIDENT TABLE
# =========================================================

def create_resident_table():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS residents (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            age TEXT NOT NULL,

            gender TEXT NOT NULL,

            room TEXT NOT NULL,

            contact TEXT,

            health TEXT,

            status TEXT NOT NULL DEFAULT 'Active'

        )
    """)

    connection.commit()

    # -----------------------------------------------------
    # ADD STATUS COLUMN TO EXISTING DATABASE
    # -----------------------------------------------------

    cursor.execute(
        "PRAGMA table_info(residents)"
    )

    columns = cursor.fetchall()

    column_names = [
        column[1]
        for column in columns
    ]

    if "status" not in column_names:

        cursor.execute("""
            ALTER TABLE residents
            ADD COLUMN status TEXT
            DEFAULT 'Active'
        """)

        connection.commit()

    connection.close()


# =========================================================
# ADD INITIAL RESIDENTS
# =========================================================

def add_initial_residents():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM residents"
    )

    count = cursor.fetchone()[0]

    if count == 0:

        residents = [

            (
                "Ravi Kumar",
                "72",
                "Male",
                "R-101",
                "9876543210",
                "Diabetes, Hypertension",
                "Active"
            ),

            (
                "Lakshmi Devi",
                "68",
                "Female",
                "R-102",
                "9876501234",
                "Arthritis",
                "Active"
            ),

            (
                "Suresh Kumar",
                "75",
                "Male",
                "R-103",
                "9876512345",
                "Heart condition",
                "Active"
            )

        ]

        cursor.executemany("""
            INSERT INTO residents
            (
                name,
                age,
                gender,
                room,
                contact,
                health,
                status
            )

            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, residents)

        connection.commit()

    connection.close()


# =========================================================
# GET ALL RESIDENTS
# =========================================================

def get_residents():

    create_resident_table()

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            id,
            name,
            age,
            gender,
            room,
            contact,
            health,
            status

        FROM residents

        ORDER BY id
    """)

    rows = cursor.fetchall()

    connection.close()

    residents = []

    for row in rows:

        residents.append({

            "id": row[0],

            "name": row[1],

            "age": row[2],

            "gender": row[3],

            "room": row[4],

            "contact": row[5],

            "health": row[6],

            "status": row[7]

        })

    return residents


# =========================================================
# ADD RESIDENT
# =========================================================

def add_resident(resident):

    create_resident_table()

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO residents
        (
            name,
            age,
            gender,
            room,
            contact,
            health,
            status
        )

        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (

        resident["name"],

        resident["age"],

        resident["gender"],

        resident["room"],

        resident["contact"],

        resident["health"],

        resident.get(
            "status",
            "Active"
        )

    ))

    connection.commit()

    connection.close()


# =========================================================
# UPDATE RESIDENT
# =========================================================

def update_resident(resident):

    create_resident_table()

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        UPDATE residents

        SET
            name = ?,
            age = ?,
            gender = ?,
            room = ?,
            contact = ?,
            health = ?,
            status = ?

        WHERE id = ?
    """, (

        resident["name"],

        resident["age"],

        resident["gender"],

        resident["room"],

        resident["contact"],

        resident["health"],

        resident.get(
            "status",
            "Active"
        ),

        resident["id"]

    ))

    connection.commit()

    connection.close()


# =========================================================
# DELETE RESIDENT
# =========================================================

def delete_resident(resident_id):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM residents

        WHERE id = ?
    """, (

        resident_id,

    ))

    connection.commit()

    connection.close()


# =========================================================
# INITIALIZE DATABASE
# =========================================================

create_resident_table()

add_initial_residents()