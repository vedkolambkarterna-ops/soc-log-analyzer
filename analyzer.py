"""Detect repeated failed authentication events and subsequent successes."""
import argparse
import json
from collections import defaultdict, deque
from datetime import datetime, timedelta

def detect(events, threshold=5, window_minutes=10):
    if threshold < 1 or window_minutes < 1:
        raise ValueError("Threshold and window must be positive")
    def timestamp(event):
        value = datetime.fromisoformat(event["timestamp"].replace("Z", "+00:00"))
        if value.tzinfo is None:
            raise ValueError("Timestamp must include a timezone")
        return value
    failures = defaultdict(deque)
    alerts = []
    for event in sorted(events, key=timestamp):
        now = timestamp(event)
        key = (event["source_ip"], event["username"])
        if any(not isinstance(field, str) or not field.strip() for field in key):
            raise ValueError("Source IP and username must be nonblank strings")
        queue = failures[key]
        while queue and now - queue[0] > timedelta(minutes=window_minutes):
            queue.popleft()
        if event["outcome"] == "failure":
            queue.append(now)
            if len(queue) == threshold:
                alerts.append({"rule": "repeated_auth_failures", "severity": "medium",
                               "timestamp": event["timestamp"], "source_ip": key[0],
                               "username": key[1], "failures": len(queue)})
        elif event["outcome"] == "success":
            if len(queue) >= threshold:
                alerts.append({"rule": "success_after_failures", "severity": "high",
                               "timestamp": event["timestamp"], "source_ip": key[0],
                               "username": key[1], "failures": len(queue)})
            queue.clear()
        else:
            raise ValueError("Unexpected authentication outcome")
    return alerts

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON Lines authentication events")
    parser.add_argument("--threshold", type=int, default=5)
    parser.add_argument("--window", type=int, default=10)
    args = parser.parse_args()
    with open(args.input, encoding="utf-8") as handle:
        events = [json.loads(line) for line in handle if line.strip()]
    print(json.dumps(detect(events, args.threshold, args.window), indent=2))

if __name__ == "__main__":
    main()
