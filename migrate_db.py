import sqlite3

def migrate():
    # Add is_manual to user_skill table if it doesn't exist
    print("Checking user_skill table...")
    conn = sqlite3.connect('instance/site.db')
    cursor = conn.cursor()
    
    try:
        cursor.execute("SELECT is_manual FROM user_skill LIMIT 1")
    except sqlite3.OperationalError:
        print("Adding is_manual column to user_skill table...")
        try:
            cursor.execute("ALTER TABLE user_skill ADD COLUMN is_manual BOOLEAN DEFAULT 0")
            conn.commit()
            print("Column added successfully.")
        except Exception as e:
            print(f"Error adding column: {e}")
    finally:
        conn.close()

if __name__ == '__main__':
    migrate()
