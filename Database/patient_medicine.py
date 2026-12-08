import sqlite3


# Assign medicine to patient
def assign_medicine(patient_id, medicine_id, dosage, timing):

    conn = sqlite3.connect("nova.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO patient_medicines(patient_id, medicine_id, dosage, timing)
    VALUES (?, ?, ?, ?)
    """, (patient_id, medicine_id, dosage, timing))

    conn.commit()
    conn.close()

    print("Medicine assigned successfully!")


# View medicines assigned to a patient
def view_patient_medicines(patient_id):

    conn = sqlite3.connect("nova.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT 
        patients.name,
        medicines.medicine_name,
        patient_medicines.dosage,
        patient_medicines.timing

    FROM patient_medicines

    JOIN patients 
    ON patient_medicines.patient_id = patients.patient_id

    JOIN medicines
    ON patient_medicines.medicine_id = medicines.medicine_id

    WHERE patient_medicines.patient_id = ?
    """, (patient_id,))


    medicines = cursor.fetchall()

    if medicines:
        print("\nPatient Medicine Details")
        print("------------------------")

        for medicine in medicines:
            print(
                "Patient:",
                medicine[0],
                "| Medicine:",
                medicine[1],
                "| Dosage:",
                medicine[2],
                "| Timing:",
                medicine[3]
            )

    else:
        print("No medicines assigned to this patient")

    conn.close()



# View all medicine assignments
def view_all_patient_medicines():

    conn = sqlite3.connect("nova.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        patient_medicines.id,
        patients.name,
        medicines.medicine_name,
        patient_medicines.dosage,
        patient_medicines.timing

    FROM patient_medicines

    JOIN patients
    ON patient_medicines.patient_id = patients.patient_id

    JOIN medicines
    ON patient_medicines.medicine_id = medicines.medicine_id
    """)


    records = cursor.fetchall()

    print("\nAll Patient Medicine Assignments")
    print("--------------------------------")

    for record in records:
        print(record)

    conn.close()



# Update dosage or timing
def update_patient_medicine(id, dosage, timing):

    conn = sqlite3.connect("nova.db")
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE patient_medicines
    SET dosage = ?, timing = ?
    WHERE id = ?
    """, (dosage, timing, id))


    conn.commit()
    conn.close()

    print("Medicine schedule updated successfully!")



# Remove medicine assignment
def remove_patient_medicine(id):

    conn = sqlite3.connect("nova.db")
    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM patient_medicines
    WHERE id = ?
    """, (id,))


    conn.commit()
    conn.close()

    print("Medicine removed from patient!")



# Get schedule (for future reminder system)
def get_patient_medicine_schedule():

    conn = sqlite3.connect("nova.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        patient_medicines.patient_id,
        medicines.medicine_name,
        patient_medicines.dosage,
        patient_medicines.timing

    FROM patient_medicines

    JOIN medicines
    ON patient_medicines.medicine_id = medicines.medicine_id
    """)


    schedule = cursor.fetchall()

    conn.close()

    return schedule