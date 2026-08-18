import sqlite3


DATABASE = "database/gymhub.db"


def save_checkins(checkins):

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()


    for visit in checkins:

        cursor.execute("""
        INSERT OR IGNORE INTO checkins
        (
            checkin_date,
            timezone,
            gym_name,
            gym_address,
            duration
        )

        VALUES (?, ?, ?, ?, ?)

        """,
        (
            visit["checkInDate"],
            visit["timezone"],
            visit["gymLocationName"],
            visit["gymLocationAddress"],
            visit["duration"]
        ))


    connection.commit()
    connection.close()


    print(
        f"Saved {len(checkins)} check-ins"
    )
