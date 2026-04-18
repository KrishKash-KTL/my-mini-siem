import sqlite3

def init_db():
    conn = sqlite3.connect('siem.db')
    cursor = conn.cursor()
    
    # Raw Logs Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME,
            source_ip TEXT,
            username TEXT,
            event_type TEXT,
            status TEXT,
            message TEXT
        )
    ''')
    
    # Alerts Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME,
            severity TEXT,
            rule_name TEXT,
            description TEXT,
            source_ip TEXT
        )
    ''')
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print("Database initialized.")