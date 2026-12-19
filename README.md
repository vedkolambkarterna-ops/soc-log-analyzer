# SOC Log Analyzer

A defensive authentication-log triage prototype. It correlates events by source IP and username, detects repeated failures inside a configurable rolling window, and escalates a subsequent successful login.

## Run

```sh
python analyzer.py sample.jsonl
python -m unittest -v
```

The synthetic sample should produce one medium and one high severity alert. IP addresses use the documentation-only TEST-NET range. The input is JSON Lines with timezone-aware ISO timestamps, source_ip, username, and outcome (success or failure).

## Sample output excerpt

At 10:04 UTC the fifth failure triggers the first alert. A success for the same IP and user then triggers the second alert and clears the failure history. Both identifiers must be nonblank strings.

```json
{
  "rule": "repeated_auth_failures",
  "severity": "medium",
  "timestamp": "2026-01-01T10:04:00Z",
  "source_ip": "192.0.2.10",
  "username": "demo-user",
  "failures": 5
}
```

## Check the rolling window boundary

The first five failures span exactly four minutes. A four-minute window includes all five, while a three-minute window drops the first failure before the fifth arrives.

Run from the repository root in Bash or Zsh.

```sh
python <<'PY'
import json
from analyzer import detect

with open("sample.jsonl", encoding="utf-8") as source:
    data = [json.loads(line) for line in source if line.strip()]

for minutes in (4, 3):
    alerts = detect(data, window_minutes=minutes)
    print(minutes, [a["rule"] for a in alerts])
PY
```

Expected output

```text
4 ['repeated_auth_failures']
3 []
```

## Analyst workflow

Review alert context, confirm whether the login was legitimate, check MFA and related activity, and document the incident. Alerts are leads, not proof of compromise.

## Limitations

This rule-based prototype does not ingest live SIEM data, detect distributed attempts, account for trusted VPNs, or persist state. Future work: add Sigma mappings, replay a larger synthetic dataset and measure false positives.
