# SOC Log Analyzer

A defensive authentication-log triage prototype. It correlates events by source IP and username, detects repeated failures inside a configurable rolling window, and escalates a subsequent successful login.

## Run

```sh
python analyzer.py sample.jsonl
python -m unittest -v
```

The synthetic sample should produce one medium and one high severity alert. IP addresses use the documentation-only TEST-NET range. The input is JSON Lines with timezone-aware ISO timestamps, source_ip, username, and outcome (success or failure).

## Analyst workflow

Review alert context, confirm whether the login was legitimate, check MFA and related activity, and document the incident. Alerts are leads, not proof of compromise.

## Limitations

This rule-based prototype does not ingest live SIEM data, detect distributed attempts, account for trusted VPNs, or persist state. Future work: add Sigma mappings, replay a larger synthetic dataset and measure false positives.
