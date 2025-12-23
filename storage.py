import json
import sqlite3

def save_to_json(data):
    with open("users.json", "w") as file:
        json.dump(data, file, indent=4)

def save_to_sqlite(data):
    connection = sqlite3.connect("users.db")
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER,
        name TEXT,
        email TEXT,
        city TEXT
    )
    """)

    cursor.execute("DELETE FROM users")

    for user in data:
        cursor.execute(
            "INSERT INTO users VALUES (?, ?, ?, ?)",
            (user["id"], user["name"], user["email"], user["city"])
        )

    connection.commit()
    connection.close()
