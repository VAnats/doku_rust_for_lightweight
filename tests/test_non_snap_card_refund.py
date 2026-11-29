import json
import unittest
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE_DIR = ROOT / "tests" / "fixtures" / "cards"


def dotted_get(value, path):
    current = value
    for part in path.split("."):
        current = current[part]
    return current


class NonSnapCardRefundFixtureTests(unittest.TestCase):
    def load(self, name):
        return json.loads((FIXTURE_DIR / name).read_text(encoding="utf-8"))

    def test_partial_refund_success_shape_and_amount(self):
        item = self.load("non-snap-card-refund-success.json")
        self.assertIn("synthetic", item["_evidence"]["classification"])
        for field in item["assertions"]["required_request_fields"]:
            self.assertIsNotNone(dotted_get(item["request"], field))
        refund = item["response"]["refund"]
        self.assertIn(refund["type"], item["assertions"]["refund_types"])
        self.assertIn(refund["status"], item["assertions"]["response_status"])
        self.assertEqual(Decimal(str(refund["amount"])), Decimal("25000.0"))
        self.assertTrue(item["assertions"]["cumulative_refund_must_not_exceed_order_amount"])

    def test_business_error_shape(self):
        item = self.load("non-snap-card-refund-error.json")
        for field in item["assertions"]["required_error_fields"]:
            self.assertIsNotNone(dotted_get(item["response"], field))
        self.assertIn(item["response"]["error"]["code"], item["assertions"]["known_error_examples"])


if __name__ == "__main__":
    unittest.main()
