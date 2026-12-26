"""Reproduce the sample triage timeline with three different lookback windows."""
import json
from pathlib import Path
from analyzer import detect


def scenarios():
    lines = Path(__file__).with_name("sample.jsonl").read_text(encoding="utf-8").splitlines()
    events = [json.loads(line) for line in lines]
    return {f"{minutes} minutes": detect(events, window_minutes=minutes)
            for minutes in (10, 4, 3)}


if __name__ == "__main__":
    print(json.dumps(scenarios(), indent=2))
