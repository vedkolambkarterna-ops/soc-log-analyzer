import unittest

from analyzer import detect


class CorrelationTests(unittest.TestCase):
    def test_success_only_consumes_its_own_ip_history(self):
        first, second = "192.0.2.10", "192.0.2.11"

        def login(minute, ip, outcome):
            return {
                "timestamp": f"2026-01-01T10:{minute:02d}:00Z",
                "username": "demo",
                "source_ip": ip,
                "outcome": outcome,
            }

        events = [
            login(0, first, "failure"),
            login(1, second, "failure"),
            login(2, first, "failure"),
            login(3, second, "success"),
            login(4, first, "success"),
        ]
        alerts = detect(events, threshold=2)
        self.assertEqual(
            [(a["rule"], a["source_ip"], a["timestamp"], a["failures"]) for a in alerts],
            [
                ("repeated_auth_failures", first, events[2]["timestamp"], 2),
                ("success_after_failures", first, events[4]["timestamp"], 2),
            ],
        )
