import subprocess, csv, sys, uuid, os
from datetime import datetime

# usage: python attack_runner.py scan|ssh <attacker_ip> <target_ip> [--dry-run]
kind, src, target = sys.argv[1], sys.argv[2], sys.argv[3]
dry = "--dry-run" in sys.argv

cmds = {"scan": ("Port scan", ["nmap", "-sS", "-T4", target]),
        "ssh": ("SSH brute force", ["hydra", "-l", "labuser", "-P", "wordlist.txt",
                                    "ssh://" + target])}
attack_type, cmd = cmds[kind]

start = datetime.now().isoformat()
new = not os.path.exists("attacks.csv")
with open("attacks.csv", "a", newline="") as f:
    w = csv.writer(f)
    if new:
        w.writerow(["attack_id", "attack_type", "src_ip", "target", "start_ts"])
    w.writerow([str(uuid.uuid4())[:8], attack_type, src, target, start])

print("Logged start:", start, "|", " ".join(cmd))
if not dry:
    subprocess.run(cmd)   # lab-only targets that your team owns