import sqlite3

DB_NAME = 'career_counselor.db'

def add_id_to_contact_table():
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        # Step 1: Check if 'id' column already exists
        cursor.execute("PRAGMA table_info(contact)")
        columns = [col[1] for col in cursor.fetchall()]
        if 'id' in columns:
            print("✅ 'id' column already exists in contact table.")
            return

        # Step 2: Rename old table
        cursor.execute("ALTER TABLE contact RENAME TO contact_old")

        # Step 3: Create new table with 'id' as primary key
        cursor.execute('''
            CREATE TABLE contact (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                subject TEXT NOT NULL,
                message TEXT NOT NULL,
                submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        # Step 4: Copy data from old table
        cursor.execute('''
            INSERT INTO contact (name, email, subject, message, submitted_at)
            SELECT name, email, subject, message, submitted_at FROM contact_old
        ''')

        # Step 5: Drop old table
        cursor.execute("DROP TABLE contact_old")

        conn.commit()
        print("✅ 'id' column added successfully to contact table.")

    except Exception as e:
        print("❌ Error:", e)

    finally:
        conn.close()

# Run the function
if __name__ == "__main__":
    add_id_to_contact_table()
