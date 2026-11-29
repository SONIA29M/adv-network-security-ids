import sqlite3, csv, random, uuid
from datetime import datetime, timedelta

db = sqlite3.connect("test_alerts.db")
db.execute("""CREATE TABLE IF NOT EXISTS alerts(alert_id TEXT, detected_ts TEXT,
 event_start_ts TEXT, src_ip TEXT, dst_ip TEXT, protocol TEXT,
 attack_type TEXT, severity TEXT, details TEXT)""")
base = datetime.now() - timedelta(hours=1)
missed = set(random.sample(range(40), 3))

with open("attacks.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["attack_id", "attack_type", "src_ip", "target", "start_ts"])
    for i in range(40):
        typ = "Port scan" if i < 20 else "SSH brute force"
        start = base + timedelta(seconds=i * 60)
        w.writerow([i, typ, "192.168.56.10", "192.168.56.20", start.isoformat()])
        if i not in missed:
            det = start + timedelta(seconds=random.uniform(1, 9))
            db.execute("INSERT INTO alerts VALUES(?,?,?,?,?,?,?,?,?)",
                (str(uuid.uuid4()), det.isoformat(), start.isoformat(), "192.168.56.10",
                 "192.168.56.20", "TCP", typ, "Medium", "sample"))
for _ in range(2):  # false alerts on benign traffic
    t = base + timedelta(seconds=random.randint(0, 2400))
    db.execute("INSERT INTO alerts VALUES(?,?,?,?,?,?,?,?,?)",
        (str(uuid.uuid4()), t.isoformat(), t.isoformat(), "192.168.56.30",
         "192.168.56.20", "TCP", "Port scan", "Medium", "sample false alert"))
db.commit()
print("sample test data created")