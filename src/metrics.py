import sqlite3, csv, sys
from datetime import datetime

db_path = sys.argv[1] if len(sys.argv) > 1 else "test_alerts.db"
attacks = list(csv.DictReader(open("attacks.csv")))
alerts = sqlite3.connect(db_path).execute(
    "SELECT detected_ts, src_ip, attack_type FROM alerts").fetchall()

used, lats = set(), []
for a in attacks:
    start = datetime.fromisoformat(a["start_ts"])
    for i, (dts, ip, typ) in enumerate(alerts):
        if i in used:
            continue
        gap = (datetime.fromisoformat(dts) - start).total_seconds()
        if ip == a["src_ip"] and typ == a["attack_type"] and 0 <= gap <= 30:
            used.add(i); lats.append(gap); break

det, total_alerts = len(used), len(alerts)
print(f"Attacks launched:   {len(attacks)}")
print(f"Attacks detected:   {det}  (detection rate {100*det/len(attacks):.1f}%)")
print(f"False alerts:       {total_alerts-det} of {total_alerts} "
      f"({100*(total_alerts-det)/total_alerts:.1f}% of alerts)")
print(f"Avg latency:        {sum(lats)/len(lats):.1f}s   Max: {max(lats):.1f}s")