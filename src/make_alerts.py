import sqlite3, random, uuid
from datetime import datetime, timedelta

db = sqlite3.connect("alerts.db")
db.execute("""CREATE TABLE IF NOT EXISTS alerts(
 alert_id TEXT, detected_ts TEXT, event_start_ts TEXT,
 src_ip TEXT, dst_ip TEXT, protocol TEXT,
 attack_type TEXT, severity TEXT, details TEXT)""")

types = [("Port scan", "Medium"), ("SSH brute force", "High"),
         ("High volume traffic", "Medium")]
srcs = ["192.168.56.10", "192.168.56.11", "192.168.56.12"]
now = datetime.now()

for _ in range(200):
    t, sev = random.choice(types)
    start = now - timedelta(minutes=random.randint(0, 300))
    det = start + timedelta(seconds=random.uniform(1, 9))
    db.execute("INSERT INTO alerts VALUES(?,?,?,?,?,?,?,?,?)",
        (str(uuid.uuid4()), det.isoformat(), start.isoformat(),
         random.choice(srcs), "192.168.56.20", "TCP", t, sev, "sample data"))
db.commit()
print("done")