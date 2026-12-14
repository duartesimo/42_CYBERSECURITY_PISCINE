import sqlite3


# Create database connection
connection = sqlite3.connect("tests/database.db")
cursor = connection.cursor()

# Create users table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        username TEXT NOT NULL,
        email TEXT NOT NULL
    )
""")

# Insert sample data
cursor.execute("DELETE FROM users")

cursor.executemany("""
    INSERT INTO users (username, email)
    VALUES (?, ?)
""", [
    ("alice", "alice@example.com"),
    ("bob", "bob@example.com"),
    ("charlie", "charlie@example.com")
])

connection.commit()
connection.close()

print("Database created successfully")
