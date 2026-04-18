import sqlite3
from datetime import datetime

def run_detection():
    conn = sqlite3.connect('siem.db')
    cursor = conn.cursor()

    # RULE 1: Brute Force (More than 5 failures from same IP)
    cursor.execute('''
        SELECT source_ip, COUNT(*) as fail_count 
        FROM logs 
        WHERE status = 'FAILED' 
        GROUP BY source_ip 
        HAVING fail_count >= 5
    ''')
    
    failures = cursor.fetchall()
    for ip, count in failures:
        cursor.execute('''
            INSERT INTO alerts (timestamp, severity, rule_name, description, source_ip)
            VALUES (?, ?, ?, ?, ?)
        ''', (datetime.now().strftime('%Y-%m-%d %H:%M:%S'), "HIGH", "Brute Force Detected", f"{count} failed logins detected.", ip))

    # RULE 2: Admin Login (Simple policy check)
    cursor.execute("SELECT source_ip, timestamp FROM logs WHERE username = 'admin' AND status = 'SUCCESS'")
    admins = cursor.fetchall()
    for ip, ts in admins:
        cursor.execute('''
            INSERT INTO alerts (timestamp, severity, rule_name, description, source_ip)
            VALUES (?, ?, ?, ?, ?)
        ''', (ts, "MEDIUM", "Admin Login", "Successful login to admin account.", ip))

    conn.commit()
    conn.close()

if __name__ == "__main__":
    run_detection()
    print("Detection rules applied.")