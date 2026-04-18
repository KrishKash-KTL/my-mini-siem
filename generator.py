import sqlite3
import random
import time
from datetime import datetime

def generate_fake_logs(num_entries=50):
    conn = sqlite3.connect('siem.db')
    cursor = conn.cursor()
    
    ips = ["192.168.1.10", "10.0.0.5", "172.16.0.20", "123.45.67.89"]
    users = ["admin", "guest", "user1", "k_kashyap"]
    events = ["LOGIN", "FILE_ACCESS", "LOGOUT"]

    for _ in range(num_entries):
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        source_ip = random.choice(ips)
        username = random.choice(users)
        event = random.choice(events)
        
        # Simulate an attack: 80% chance of success, 20% failure
        status = "FAILED" if random.random() < 0.2 else "SUCCESS"
        message = f"{event} attempt from {source_ip}"
        
        cursor.execute('INSERT INTO logs (timestamp, source_ip, username, event_type, status, message) VALUES (?,?,?,?,?,?)',
                       (timestamp, source_ip, username, event, status, message))
    
    # SIMULATE BRUTE FORCE: One IP failing many times
    attacker_ip = "192.168.99.99"
    for _ in range(10):
        cursor.execute('INSERT INTO logs (timestamp, source_ip, username, event_type, status, message) VALUES (?,?,?,?,?,?)',
                       (datetime.now().strftime('%Y-%m-%d %H:%M:%S'), attacker_ip, "admin", "LOGIN", "FAILED", "Brute force simulation"))

    conn.commit()
    conn.close()

if __name__ == "__main__":
    generate_fake_logs()
    print("Logs generated.")