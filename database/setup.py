import sqlite3


DATABASE = "database/gymhub.db"


connection = sqlite3.connect(DATABASE)

cursor = connection.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS checkins (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    checkin_date TEXT UNIQUE,

    timezone TEXT,

    gym_name TEXT,

    gym_address TEXT,

    duration INTEGER

)
""")


connection.commit()
connection.close()


print("Database created successfully")
