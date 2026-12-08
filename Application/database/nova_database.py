# =========================================================
# N.O.V.A. DATABASE SYSTEM
# =========================================================
#
# SQLite database for:
# Residents
# Medicines
# Events
#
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

DATABASE_FOLDER = os.path.join(
    BASE_DIR,
    "database"
)

DATABASE_FILE = os.path.join(
    DATABASE_FOLDER,
    "nova.db"
)


# =========================================================
# GET DATABASE CONNECTION
# =========================================================

def get_connection():

    return sqlite3.connect(
        DATABASE_FILE
    )


# =========================================================
# CREATE DATABASE TABLES
# =========================================================

def initialize_database():

    connection = get_connection()

    cursor = connection.cursor()

    # =====================================================
    # RESIDENTS TABLE
    # =====================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS residents (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            age TEXT NOT NULL,

            gender TEXT NOT NULL,

            room TEXT NOT NULL,

            contact TEXT,

            health TEXT
        )
    """)

    # =====================================================
    # MEDICINES TABLE
    # =====================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS medicines (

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

    # =====================================================
    # EVENTS TABLE
    # =====================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS events (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            event TEXT NOT NULL,

            timestamp TEXT NOT NULL
        )
    """)

    connection.commit()

    connection.close()


# =========================================================
# INITIALIZE DATABASE
# =========================================================

initialize_database()


# =========================================================
# TEST
# =========================================================

if __name__ == "__main__":

    print("======================================")
    print("NOVA DATABASE")
    print("======================================")

    print(
        "Database initialized successfully."
    )

    print(
        "Database location:"
    )

    print(
        DATABASE_FILE
    )