from datetime import datetime, timedelta


def get_schedule_status(medicine):

    if medicine.get("status") == "Given":
        return "Given"

    schedule = medicine.get("schedule", "").strip()

    if schedule == "":
        return "Upcoming"

    try:
        scheduled_time = datetime.strptime(
            schedule,
            "%I:%M %p"
        ).time()
    except ValueError:
        return "Upcoming"

    now = datetime.now()

    scheduled_datetime = datetime.combine(
        now.date(),
        scheduled_time
    )

    due_start = scheduled_datetime - timedelta(minutes=15)
    due_end = scheduled_datetime + timedelta(minutes=15)

    if now < due_start:
        return "Upcoming"

    if due_start <= now <= due_end:
        return "Due Now"

    return "Missed"