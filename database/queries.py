import sqlite3


DATABASE = "database/gymhub.db"


def get_stats():

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()


    cursor.execute("""
        SELECT COUNT(*),
        SUM(duration),
        AVG(duration)

        FROM checkins
    """)

    result = cursor.fetchone()

    connection.close()


    visits = result[0] or 0
    total_minutes = (result[1] or 0) / 60000
    average_minutes = (result[2] or 0) / 60000


    return {
        "visits": visits,
        "hours": round(total_minutes / 60),
        "average": round(average_minutes)
    }


def get_recent_checkins():

    print("DATABASE QUERY: get_recent_checkins called")

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute("""
        SELECT
        checkin_date,
        gym_name,
        duration

        FROM checkins

        ORDER BY checkin_date DESC

        LIMIT 10
    """)


    rows = cursor.fetchall()

    connection.close()


    return rows
