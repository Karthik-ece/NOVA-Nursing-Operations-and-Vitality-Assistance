from datetime import datetime


def get_schedule_status(medicine):
    """
    Determines the current status of a medicine.

    Returns:
        Given
        Upcoming
        Due Now
        Missed
    """

    # ---------------------------------------------------------
    # ALREADY GIVEN
    # ---------------------------------------------------------

    if medicine.get("status") == "Given":
        return "Given"

    # ---------------------------------------------------------
    # GET SCHEDULE
    # ---------------------------------------------------------

    schedule = medicine.get("schedule", "").strip()

    if not schedule:
        return "Upcoming"

    # ---------------------------------------------------------
    # CONVERT SCHEDULE TIME
    # ---------------------------------------------------------

    try:
        scheduled_time = datetime.strptime(
            schedule,
            "%I:%M %p"
        ).time()

    except ValueError:
        return "Upcoming"

    # ---------------------------------------------------------
    # CURRENT TIME
    # ---------------------------------------------------------

    now = datetime.now()

    scheduled_datetime = datetime.combine(
        now.date(),
        scheduled_time
    )

    # ---------------------------------------------------------
    # COMPARE TIME
    # ---------------------------------------------------------

    if now < scheduled_datetime:

        return "Upcoming"

    elif now >= scheduled_datetime:

        # If medicine hasn't been given and
        # scheduled time has passed, consider it missed.

        return "Missed"

    return "Upcoming"