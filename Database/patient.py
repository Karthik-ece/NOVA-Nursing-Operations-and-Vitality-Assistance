import sqlite3

#FUNCTION FOR ADDING A NEW PATIENT

def add_patient(name,age,gender,room,medical_condition,emergency_contact,status):
    conn = sqlite3.connect("nova.db")
    cursor=conn.cursor()
    cursor.execute("""
                   INSERT INTO patients(
                   name,
                   age,
                   gender,
                   room,
                   medical_condition,
                   emergency_contact,
                   status)
                   VALUES(?,?,?,?,?,?,?)""",(
                       name,
                       age,
                       gender,
                       room,
                       medical_condition,
                       emergency_contact,
                       status
                   ))
    conn.commit()
    conn.close()
    print("patient added successfully!")

# FUNCTION FOR VIEWING PATIENT DEETS

def view_patients():
    conn=sqlite3.connect("nova.db")
    cursor=conn.cursor()
    cursor.execute("SELECT * FROM patients")
    rows=cursor.fetchall()
    if len(rows)==0:
        print("No Patients Found")
    else:
        print("\n-----PATIENT LIST-----")
        for row in rows:
         print(row)
    conn.close()
    
    # FUNCTION FOR SEARCHING PATIENT DEETS

def search_patient(patient_id):
   conn=sqlite3.connect("nova.db")
   cursor=conn.cursor()
   cursor.execute(
      "SELECT * FROM patients WHERE patient_id = ?",(patient_id,)
   )
   row = cursor.fetchone()
   if row:
      print("\n-----PATIENT FOUND-----")
      print(row)
   else:
      print("Patient not found.")
      conn.close()

#FUNCTION FOR UPDATING A PATIENT'S DEETS

def update_patient(patient_id, name, age, gender, room, medical_condition, emergency_contact, status):
    conn = sqlite3.connect("nova.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE patients
        SET
            name = ?,
            age = ?,
            gender = ?,
            room = ?,
            medical_condition = ?,
            emergency_contact = ?,
            status = ?
        WHERE patient_id = ?
    """, (
        name,
        age,
        gender,
        room,
        medical_condition,
        emergency_contact,
        status,
        patient_id
    ))

    conn.commit()

    if cursor.rowcount == 0:
        print("Patient not found.")
    else:
        print("Patient updated successfully!")

    conn.close()

#FUNCTION TO DELETE A PATIENT

def delete_patient(patient_id):
   conn=sqlite3.connect("nova.db")
   cursor=conn.cursor()

   cursor.execute("DELETE FROM patients WHERE patient_id=?",(patient_id,)
     )
   conn.commit()

   if cursor.rowcount == 0:
      print("Patient not found.")
   else:
      print("Patient deleted successfully!")
   conn.close

   