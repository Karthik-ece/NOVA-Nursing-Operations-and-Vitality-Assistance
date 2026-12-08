from datetime import datetime


events = []


def add_event(event_text):

    event = {
        "time": datetime.now().strftime("%I:%M %p"),
        "event": event_text
    }

    events.insert(
        0,
        event
    )


def get_recent_events():

    return events