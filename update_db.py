import sqlite3

conn = sqlite3.connect("career_counselor.db")
cursor = conn.cursor()

# Add missing columns if they don't exist
try:
    cursor.execute("ALTER TABLE tests ADD COLUMN score TEXT")
except sqlite3.OperationalError:
    print("Column 'score' already exists in tests")

try:
    cursor.execute("ALTER TABLE chat_logs ADD COLUMN response TEXT")
except sqlite3.OperationalError:
    print("Column 'response' already exists in chat_logs")

conn.commit()
conn.close()

print("Database update complete.")
