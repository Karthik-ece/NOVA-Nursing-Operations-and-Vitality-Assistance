from datetime import datetime, timedelta

from utils.schedule_system import get_schedule_status


now = datetime.now()

due_time = now.strftime("%I:%M %p")

medicine = {
    "name": "Test Due Medicine",
    "schedule": due_time,
    "status": "Due"
}

status = get_schedule_status(medicine)

print("Current Time:", due_time)
print("Test Due Medicine →", status)