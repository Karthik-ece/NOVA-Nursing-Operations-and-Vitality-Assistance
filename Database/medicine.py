import sqlite3

#TO ADD MEDICINE

def add_medicine(medicine_name,stock,minimum_stock,expiry_date,supplier):
    conn=sqlite3.connect("nova.db")
    cursor=conn.cursor()
    cursor.execute(
        """INSERT INTO medicines(
        medicine_name,
        stock,
        minimum_stock,
        expiry_date,
        supplier )
        VALUES(?,?,?,?,?)""",(
            medicine_name,
            stock,
            minimum_stock,
            expiry_date,
            supplier
        )
    )
    conn.commit()
    conn.close()
    print("Medicine added successfully")

# TO VIEW MEDICINES

def view_medicine():
    conn=sqlite3.connect("nova.db")
    cursor=conn.cursor()
    cursor.execute("SELECT * FROM medicines")
    rows=cursor.fetchall()
    if len(rows)==0:
        print("No Medicines found!")
    else:
        print("\n-----Medicine List-----")
        for row in rows:
            print(row)
    conn.close()

# TO UPDATE MEDICINES

def update_medicine(medicine_id,medicine_name,stock,minimum_stock,expiry_date,supplier):
    conn=sqlite3.connect("nova.db")
    cursor=conn.cursor()
    cursor.execute("""
                   UPDATE medicines
                   SET
                   medicine_name=?,
                   stock=?,
                   minimum_stock=?,
                   expiry_date=?,
                   supplier =? 
                   WHERE medicine_id=?""",(
                       medicine_name,
                       stock,
                       minimum_stock,
                       expiry_date,
                       supplier,
                       medicine_id
                   )
                   )
    conn.commit()
    if cursor.rowcount==0:
        print("Medicine not found!")
    else:
        print("Medicine updated successfully!")
    conn.close()

    # DELETE A MEDICINE

def delete_medicine(medicine_id):
    conn=sqlite3.connect("nova.db")
    cursor=conn.cursor()
    cursor.execute("DELETE FROM medicines WHERE medicine_id=?",(medicine_id,))
    conn.commit()
    if cursor.rowcount==0:
        print("Medicine not found!")
    else:
        print("Medicine deleted successfully!")
    conn.close()
