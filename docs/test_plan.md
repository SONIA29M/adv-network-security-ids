# Test Plan

All attacks run only inside the team's isolated virtual lab, against systems the team owns and controls.

## Scenarios

1. **Port scans:** 20 Nmap runs against the target (TCP SYN `-sS` and connect `-sT` scans, at speeds `-T2` to `-T4`).
2. **SSH brute force:** 20 Hydra runs against a lab-only test account, at varying attempt rates.
3. **Benign traffic:** legitimate traffic (curl loops, normal SSH logins, scp transfers, or replayed PCAPs) to measure false positives.
4. **High-volume traffic (optional):** a traffic flood generated with a tool such as hping3 or iperf3, to test the volume rule.

## Method

1. `attack_runner.py` logs each attack's start time to `attacks.csv`. This is the ground truth.
2. The detection system raises alerts, which are stored in the alerts table.
3. `metrics.py` matches alerts to attacks: same source IP, same attack type, alert within 30 seconds after the attack start. Each alert matches at most one attack.
4. PCAPs of each scenario are saved as evidence.

## Metrics and targets

| Metric | Target | How it is measured |
|---|---|---|
| Detection rate | ≥ 90% of attacks flagged | Detected attacks ÷ attacks launched, per attack type |
| False alerts | < 10% of alerts | Alerts that match no attack ÷ total alerts |
| Detection latency | < 10 seconds | Alert time minus attack start time |
| Attacks detected | Count per category | Correctly classified alerts by attack type |

## Open decisions

- The false-alert formula above (false alerts ÷ total alerts) is technically the false discovery rate. The team still needs to decide whether to report a true false-positive rate (false alerts ÷ benign events) or keep this definition under a different name.
- The team needs to agree on exactly what counts as "attack start" and "alert created".

## Current status

The measurement scripts work on generated sample data only. The official 40-attack run needs the lab, capture, detection engine and database, which are not yet built.
