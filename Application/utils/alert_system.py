from datetime import datetime

from utils.schedule_system import get_schedule_status
from utils.alert_db import (
    add_alert,
    get_active_alerts as get_database_active_alerts,
    resolve_alert
)


def get_active_alerts_from_medicines(medications):

    alerts = []
    today = datetime.now()

    for medicine in medications:

        stock = medicine.get("stock", 0)

        # =====================================================
        # OUT OF STOCK
        # =====================================================

        if stock == 0:

            alerts.append({
                "type": "critical",
                "title": "Out of Stock",
                "message": (
                    f"{medicine['name']} is completely "
                    f"out of stock for "
                    f"{medicine['resident']}."
                )
            })

        # =====================================================
        # LOW STOCK
        # =====================================================

        elif stock <= 5:

            alerts.append({
                "type": "warning",
                "title": "Low Medicine Stock",
                "message": (
                    f"{medicine['name']} has only "
                    f"{stock} units remaining."
                )
            })

        # =====================================================
        # MEDICINE SCHEDULE
        # =====================================================

        schedule_status = get_schedule_status(
            medicine
        )

        if schedule_status == "Due Now":

            alerts.append({
                "type": "due",
                "title": "Medicine Due",
                "message": (
                    f"{medicine['name']} is due now for "
                    f"{medicine['resident']} "
                    f"at {medicine['schedule']}."
                )
            })

        elif schedule_status == "Missed":

            alerts.append({
                "type": "critical",
                "title": "Medicine Missed",
                "message": (
                    f"{medicine['name']} was scheduled for "
                    f"{medicine['resident']} at "
                    f"{medicine['schedule']} "
                    f"but has not been given."
                )
            })

        # =====================================================
        # EXPIRY
        # =====================================================

        try:

            expiry_date = datetime.strptime(
                medicine["expiry"],
                "%d/%m/%Y"
            )

            days_left = (
                expiry_date - today
            ).days

            if days_left < 0:

                alerts.append({
                    "type": "critical",
                    "title": "Medicine Expired",
                    "message": (
                        f"{medicine['name']} expired on "
                        f"{medicine['expiry']}."
                    )
                })

            elif days_left <= 30:

                alerts.append({
                    "type": "expiry",
                    "title": "Medicine Expiring Soon",
                    "message": (
                        f"{medicine['name']} expires on "
                        f"{medicine['expiry']} "
                        f"({days_left} days remaining)."
                    )
                })

        except (ValueError, KeyError):
            pass

    return alerts


def sync_alerts(medications):

    current_alerts = get_active_alerts_from_medicines(
        medications
    )

    database_alerts = get_database_active_alerts()

    current_keys = set()

    # =====================================================
    # ADD NEW ALERTS
    # =====================================================

    for alert in current_alerts:

        key = (
            alert["title"],
            alert["message"]
        )

        current_keys.add(key)

        already_exists = False

        for db_alert in database_alerts:

            db_key = (
                db_alert["title"],
                db_alert["message"]
            )

            if db_key == key:

                already_exists = True
                break

        if not already_exists:

            add_alert(
                alert["type"],
                alert["title"],
                alert["message"]
            )

    # =====================================================
    # RESOLVE ALERTS THAT ARE NO LONGER ACTIVE
    # =====================================================

    for db_alert in database_alerts:

        db_key = (
            db_alert["title"],
            db_alert["message"]
        )

        if db_key not in current_keys:

            resolve_alert(
                db_alert["id"]
            )


# =========================================================
# COMPATIBILITY FUNCTION
# =========================================================
# Dashboard already uses get_active_alerts().
# Keep this function so Dashboard continues working.
# It also synchronizes medication alerts automatically.

def get_active_alerts(medications):

    sync_alerts(
        medications
    )

    return get_database_active_alerts()