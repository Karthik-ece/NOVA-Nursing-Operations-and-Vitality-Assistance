import sqlite3

#conn and cursor
conn = sqlite3.connect("nova.db")
cursor = conn.cursor()

#patients table
cursor.execute("""CREATE TABLE IF NOT EXISTS patients(
               patient_id INTEGER PRIMARY KEY,
               name TEXT NOT NULL,
               age INTEGER,
               gender TEXT NOT NULL,
               room TEXT,
               medical_condition TEXT,
               emergency_contact TEXT,
               status TEXT)""")

# events table
cursor.execute("""CREATE TABLE IF NOT EXISTS events(
               event_id INTEGER PRIMARY KEY AUTOINCREMENT,
               patient_id INTEGER NOT NULL,
               event_type TEXT NOT NULL,
               zone TEXT,
               timestamp TEXT NOT NULL,
               status TEXT NOT NULL,
               FOREIGN KEY(patient_id) REFERENCES patients(patient_id))""");

# medicine table
cursor.execute("""CREATE TABLE IF NOT EXISTS medicines(
               medicine_id INTEGER PRIMARY KEY,
               medicine_name TEXT NOT NULL,
               stock INTEGER NOT NULL,
               minimum_stock INTEGER NOT NULL,
               expiry_date TEXT,
               supplier TEXT)""");

#patient medicine table
cursor.execute("""CREATE TABLE IF NOT EXISTS patient_medicines(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               patient_id INTEGER NOT NULL,
               medicine_id INTEGER NOT NULL,
               dosage TEXT NOT NULL,
               timing TEXT NOT NULL,
               FOREIGN KEY(patient_id) REFERENCES patients(patient_id),
               FOREIGN KEY(medicine_id) REFERENCES medicines(medicine_id))""");
conn.commit()
conn.close()