# Alert Schema

Every alert stored in the event database, and read by the dashboard, uses these fields. This is the same schema used by `src/alerts.db`.

| Field | Type | Description |
|---|---|---|
| alert_id | TEXT | Unique ID for the alert (UUID) |
| detected_ts | TEXT | ISO 8601 time the alert was created |
| event_start_ts | TEXT | ISO 8601 time the suspicious activity started |
| src_ip | TEXT | Source IP address (the attacker) |
| dst_ip | TEXT | Destination IP address (the target) |
| protocol | TEXT | Protocol, for example TCP |
| attack_type | TEXT | `Port scan`, `SSH brute force`, or `High volume traffic` |
| severity | TEXT | `Medium` or `High` |
| details | TEXT | Extra information, such as scanned port range or attempt count |

## SQL definition

```sql
CREATE TABLE IF NOT EXISTS alerts(
  alert_id TEXT, detected_ts TEXT, event_start_ts TEXT,
  src_ip TEXT, dst_ip TEXT, protocol TEXT,
  attack_type TEXT, severity TEXT, details TEXT);
```

## Severity by attack type (from the proposal)

| Attack type | Severity |
|---|---|
| Port scan | Medium |
| SSH/web brute force | High |
| Abnormal / high-volume traffic | Medium |

## Status

This schema is the dashboard's working assumption. It still needs to be confirmed with the team member who owns the database, so that the detection engine writes alerts in exactly this format.
