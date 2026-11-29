import base64
import hashlib
import hmac
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures" / "signatures" / "hmac-vectors.json"


class InteroperabilityFixtureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(FIXTURES.read_text(encoding="utf-8"))

    def test_fixture_is_explicitly_synthetic(self):
        self.assertIn("synthetic", self.data["evidence"])
        self.assertIn("synthetic", self.data["warning"])
        self.assertIn("not_doku_issued", self.data["evidence"])

    def test_non_snap_hmac_sha256_vector(self):
        item = next(v for v in self.data["vectors"] if v["protocol"] == "non_snap_hmac_sha256")
        body = item["body_utf8"].encode()
        digest = base64.b64encode(hashlib.sha256(body).digest()).decode()
        self.assertEqual(digest, item["digest_sha256_base64"])
        signature = base64.b64encode(
            hmac.new(item["secret"].encode(), item["canonical_string"].encode(), hashlib.sha256).digest()
        ).decode()
        self.assertEqual(signature, item["expected_signature_base64"])

    def test_snap_symmetric_hmac_sha512_vector(self):
        item = next(v for v in self.data["vectors"] if v["protocol"] == "snap_symmetric")
        body_hash = hashlib.sha256(item["body_utf8"].encode()).hexdigest()
        self.assertEqual(body_hash, item["body_sha256_hex_lower"])
        signature = base64.b64encode(
            hmac.new(item["secret"].encode(), item["canonical_string"].encode(), hashlib.sha512).digest()
        ).decode()
        self.assertEqual(signature, item["expected_signature_base64"])


if __name__ == "__main__":
    unittest.main()
