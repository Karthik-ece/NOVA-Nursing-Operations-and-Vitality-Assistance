# =========================================================
# SHARED MEDICINE DATA FOR N.O.V.A.
# =========================================================
#
# Temporary dummy data.
# Later this will be replaced by SQLite.
#
# Medication status:
# Upcoming → Due → Given / Missed
#
# =========================================================


medicine_data = [

    {
        "name": "Paracetamol",
        "resident": "Ravi Kumar",
        "dosage": "500 mg",
        "schedule": "8:00 AM",
        "stock": 20,
        "expiry": "15/09/2026",

        # Medication administration status
        "status": "Due",

        # Time when medicine was given
        "given_time": None
    },

    {
        "name": "Amoxicillin",
        "resident": "Lakshmi Devi",
        "dosage": "250 mg",
        "schedule": "9:00 AM",
        "stock": 4,
        "expiry": "22/09/2026",

        "status": "Due",

        "given_time": None
    },

    {
        "name": "Vitamin D",
        "resident": "Ravi Kumar",
        "dosage": "1000 IU",
        "schedule": "1:00 PM",
        "stock": 35,
        "expiry": "02/10/2026",

        "status": "Due",

        "given_time": None
    }
]