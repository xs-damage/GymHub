from datetime import datetime

from flask import Flask, render_template
from sync import sync_checkins
from flask import redirect, url_for
from api.auth import login
from api.classes import get_classes

from database.queries import (
    get_stats,
    get_recent_checkins
)

app = Flask(__name__)


# ----------------------------
# Helper Functions
# ----------------------------

def format_timestamp(timestamp):
    """
    Convert a Unix timestamp (milliseconds)
    into a readable date/time.
    """

    dt = datetime.fromtimestamp(timestamp / 1000)

    return {
        "date": dt.strftime("%A %d %B %Y"),
        "time": dt.strftime("%H:%M")
    }


# ----------------------------
# Dashboard
# ----------------------------

@app.route("/")
def dashboard():

    stats = get_stats()

    checkins = get_recent_checkins()

    return render_template(
        "dashboard.html",
        stats=stats,
        checkins=checkins
    )


# ----------------------------
# Classes
# ----------------------------

@app.route("/classes")
def classes():

    # Login to Gym API
    session = login()

    # Download classes
    class_data = get_classes(
        session["headers"],
        session["club_uuid"]
    )

    classes = []

    for item in class_data:

        workout = item["brief"]

        start = format_timestamp(
            workout["startDateTime"]
        )

        classes.append({

            "id": workout["id"],

            "name": workout["name"],

            "date": start["date"],

            "time": start["time"],

            "instructor":
                workout["instructor"]["fullName"],

            "booked":
                workout["booked"],

            "reservable":
                workout["reservable"],

            "capacity":
                workout["maxCapacity"],

            "booked_count":
                workout["totalBooked"]

        })

    classes.sort(
        key=lambda x: (x["date"], x["time"])
    )

    return render_template(
        "classes.html",
        classes=classes
    )
@app.route("/sync")
def sync():

    total = sync_checkins()

    print(f"Downloaded {total} check-ins")

    return redirect(url_for("dashboard"))

# ----------------------------
# Run Flask
# ----------------------------

if __name__ == "__main__":

    sync_checkins()
    app.run()
