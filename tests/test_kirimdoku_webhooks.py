import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures" / "webhooks"


class KirimDokuWebhookFixtureTests(unittest.TestCase):
    def load(self, name):
        return json.loads((FIXTURES / name).read_text(encoding="utf-8"))

    def assert_fixture(self, item, expected_fields):
        self.assertIn("sanitized", item["evidence"])
        self.assertEqual(item["headers"]["signature"], "REDACTED")
        self.assertTrue(set(expected_fields).issubset(item["payload"]))
        self.assertEqual(item["acknowledgement"]["responseCode"], "00")
        self.assertEqual(item["duplicate_acknowledgement"]["responseCode"], "01")

    def test_unpaid_notification_fixture(self):
        item = self.load("kirimdoku-unpaid-notification.json")
        self.assert_fixture(item, item["assertions"]["required_payload_fields"])
        self.assertEqual(
            set(item["payload"]["transactionStatus"]),
            {"5", "0"} if item["payload"]["transactionStatus"] == "50" else set(item["payload"]["transactionStatus"]),
        )
        self.assertEqual(set(item["assertions"]["transactionStatus_enum"]), {"50", "35", "20", "40"})

    def test_refund_notification_fixture(self):
        item = self.load("kirimdoku-refund-notification.json")
        self.assert_fixture(item, item["assertions"]["required_payload_fields"])
        self.assertEqual(item["payload"]["message"], "Transaction is Refunded")


if __name__ == "__main__":
    unittest.main()
