# Intrusion Detection and Network Threat Monitoring System

**Course:** CSCE 5585 – Advanced Network Security (UNT)
**Team:** 1
**Author of this repository:** Sonia Nayak (Dashboard & Testing)

## Overview

The project is a virtual-lab intrusion detection and monitoring platform. It captures traffic on an isolated lab network, detects port scans, SSH/web brute-force login attempts and abnormal traffic volume, stores alerts in a database, and shows them on a security dashboard. The system is tested with controlled attacks (Nmap, Hydra) inside the team's own lab, and measured by detection rate, false-positive rate and detection latency.

## Team and roles

| Member | Responsibility |
|---|---|
| Sreeja Badri | Network architecture and traffic capture |
| Sonia | Dashboard/visualization and testing (this repository's focus) |
| Simon Richards | Backend/database |
| Aryan Kumar | Detection engine |

## Team components

This repository contains my prototype of the dashboard and testing component in `src/`, with design files in `docs/` and screenshots in `screenshots/`. It runs on generated sample data.

The lab setup, detection engine, database and the team's own completed dashboard and evaluation are in `IDS-Network-Threat-Monitoring/`. That folder was prepared by my teammates, and its results are theirs. It is not integrated with the dashboard in `src/`.


## Architecture

![Architecture diagram](docs/architecture_diagram.png)

Traffic from legitimate users and a simulated attacker (Kali) passes through a router/firewall into an isolated lab segment. A mirror (SPAN) port copies the traffic to the packet-capture layer (Zeek/Suricata). Parsed events go to the detection engine (port-scan, brute-force and volume rules). Alerts are stored in the event database, and the dashboard reads them from there.

## My component: dashboard and testing

**Dashboard (`src/dashboard.py`)** – a Flask app with Chart.js. It reads the `alerts` table and shows alerts over time, alerts by attack type, top source IPs, severity breakdown, and a table of recent alerts.

**Attack runner (`src/attack_runner.py`)** – launches a controlled Nmap scan or Hydra SSH attack and logs the exact start time to `attacks.csv`. That log is the ground truth for testing.

**Metrics (`src/metrics.py`)** – matches alerts to logged attacks (same source IP, same attack type, alert within 30 seconds after the attack starts) and reports detection rate, false alerts, and detection latency.

**Sample-data generators** – `src/make_alerts.py` creates 200 sample alerts for the dashboard. `src/make_sample_test.py` creates 40 sample attacks and matching alerts to test the metrics script.

## Repository structure

```
.
├── README.md
├── docs/
│   ├── project_proposal.pdf        Original project proposal
│   ├── architecture_diagram.png    System architecture (Figure 1)
│   ├── alert_schema.md             Alert record fields
│   └── test_plan.md                Test scenarios, metrics and targets
├── src/
│   ├── dashboard.py                Flask dashboard
│   ├── attack_runner.py            Logs ground-truth attack start times
│   ├── metrics.py                  Detection rate, false alerts, latency
│   ├── make_alerts.py              Sample alerts for the dashboard
│   ├── make_sample_test.py         Sample attacks and alerts for testing
│   ├── alerts.db                   Sample alerts (SQLite)
│   ├── test_alerts.db              Sample test alerts (SQLite)
│   ├── attacks.csv                 40 sample attacks
│   └── attacks_demo.csv            One attack logged by a dry run
└── screenshots/
    ├── dashboard_charts_1.png      Alerts over time, alerts by attack type
    ├── dashboard_charts_2.png      Top source IPs, severity breakdown
    ├── dashboard_table.png         Recent alerts table
    └── metrics_output.png          metrics.py output on sample data
```

## How to run

Requires Python 3 and Flask. Run everything from inside `src/`, because the scripts read and write files in the current folder.

```
pip install flask
cd src
python dashboard.py
```

Open http://127.0.0.1:5000 in a browser. The page loads Chart.js from a CDN, so it needs an internet connection.

To run the metrics on the included sample data:

```
python metrics.py
```

To regenerate the sample data (optional):

```
python make_alerts.py        # adds 200 more sample alerts to alerts.db
python make_sample_test.py   # overwrites attacks.csv; delete test_alerts.db first for a clean set
python metrics.py
```

To log an attack start time without launching anything (dry run):

```
python attack_runner.py scan 192.168.56.10 192.168.56.20 --dry-run
```

Only run `attack_runner.py` without `--dry-run` against lab machines the team owns and controls.

## Current status

- **Done:** dashboard on sample data, attack runner, metrics script, sample-data generators, test plan, alert schema.
- **Sample results:** on the generated sample data, `metrics.py` reports 37 of 40 attacks detected (92.5%), 2 false alerts out of 39 (5.1%), and 4.8 s average latency. These numbers come from generated data and only show that the measurement pipeline works. They are not results from a real detection system.
- **Not yet implemented:** the virtual lab, traffic capture (Zeek/Suricata), the detection engine, and the shared event database. Until those exist, the dashboard cannot show real alerts and the 40 official attacks cannot be run.

## Known issues and open decisions

- The proposal defines false-positive rate as false alerts ÷ total alerts. That is technically the false discovery rate, so the team needs to settle the definition.
- The team needs to agree on what counts as "attack start" and "alert created", since that determines the latency numbers.
- The dashboard loads data on page load or refresh and is not yet live-updating.

## Ethics and safety

All attacks are to be run only inside the team's isolated virtual lab, against systems the team owns. The scripts in this repository do not target any outside systems.
