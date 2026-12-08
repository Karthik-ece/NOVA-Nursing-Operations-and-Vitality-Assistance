from patient import add_patient

# add_patient(
#    "Ramesh",
#     68,
#     "Male",
#     "A-102",
#     "Diabetes",
#     "9876543211",
#     "Stable"
# )

from patient import view_patients

# view_patients()

from patient import search_patient
# search_patient(1)

from patient import update_patient
# update_patient(
#     2,
#     "Ramesh",
#     69,
#     "Male",
#     "B-201",
#     "Diabetes",
#     "9876543211",
#     "stable"
# )

from patient import delete_patient
# delete_patient(2)

from medicine import add_medicine
# add_medicine(
#     "paracetamol",
#     120,
#     30,
#     "2027-08-15",
#     "APOLLO PHARMACY"
# )

from medicine import view_medicine
# view_medicine()

from medicine import update_medicine
# update_medicine(
#     1,
#     "Paracetamol 650mg",
#     95,
#     25,
#     "2028-01-20",
#     "APOLLO PHARMACY"
# )

from medicine import delete_medicine
# delete_medicine(1)

from event import log_event, view_events, view_active_events, view_patient_events, resolve_event

# log_event(1, "SOS", "Hall A")

# view_events()

# view_active_events()

# view_patient_events(1)

# resolve_event(1)

# view_active_events()


from patient_medicine import (
    assign_medicine,
    view_patient_medicines,
    view_all_patient_medicines,
    update_patient_medicine,
    remove_patient_medicine
)


# 1. Assign medicine to patient
print("\n--- ASSIGN MEDICINE TEST ---")

assign_medicine(
    patient_id=1,
    medicine_id=1,
    dosage="1 tablet",
    timing="8:00 AM"
)


# 2. View medicines of a specific patient
print("\n--- VIEW PATIENT MEDICINES TEST ---")

view_patient_medicines(1)


# 3. View all assignments
print("\n--- VIEW ALL ASSIGNMENTS TEST ---")

view_all_patient_medicines()


# 4. Update medicine timing/dosage
print("\n--- UPDATE ASSIGNMENT TEST ---")

update_patient_medicine(
    id=1,
    dosage="2 tablets",
    timing="9:00 AM"
)


# Check update
view_patient_medicines(1)


# 5. Remove medicine assignment
print("\n--- REMOVE ASSIGNMENT TEST ---")

remove_patient_medicine(1)


# Check deletion
view_all_patient_medicines()