import unittest
from analyzer import detect

def event(minute, outcome="failure", user="demo"):
    return {"timestamp": f"2026-01-01T10:{minute:02d}:00Z",
            "source_ip": "192.0.2.10", "username": user, "outcome": outcome}

class DetectionTests(unittest.TestCase):
    def test_missing_correlation_values(self):
        for field in ("source_ip", "username"):
            with self.subTest(field=field), self.assertRaises(ValueError):
                detect([{**event(1), field: " "}])

    def test_inclusive_window_and_reset(self):
        events = [event(0), event(10), event(10, "success"), event(10)]
        self.assertEqual([a["severity"] for a in detect(events, threshold=2)], ["medium", "high"])

    def test_alert_and_escalation(self):
        alerts = detect([event(i) for i in range(5)] + [event(5, "success")])
        self.assertEqual([a["severity"] for a in alerts], ["medium", "high"])

    def test_expired_window(self):
        self.assertEqual(detect([event(0), event(20)], threshold=2), [])

    def test_separate_users(self):
        self.assertEqual(detect([event(0), event(1, user="other")], threshold=2), [])

if __name__ == "__main__":
    unittest.main()
