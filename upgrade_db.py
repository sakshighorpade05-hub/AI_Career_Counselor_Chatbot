import sqlite3

DB_NAME = "career_counselor.db"

def upgrade_chat_logs():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Check if 'response' column exists
    cursor.execute("PRAGMA table_info(chat_logs);")
    columns = [col[1] for col in cursor.fetchall()]

    if "response" not in columns:
        print("Adding 'response' column to chat_logs...")
        cursor.execute("ALTER TABLE chat_logs ADD COLUMN response TEXT;")
        conn.commit()
        print("✅ Upgrade complete: 'response' column added.")
    else:
        print("✅ Database already upgraded. 'response' column exists.")

    conn.close()

if __name__ == "__main__":
    upgrade_chat_logs()
