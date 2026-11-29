import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable


class KnowledgeBaseTests(unittest.TestCase):
    def run_tool(self, *args):
        return subprocess.run(
            [PYTHON, str(ROOT / "tools" / "build_context.py"), *args],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )

    def test_audit_passes(self):
        result = subprocess.run(
            [PYTHON, str(ROOT / "tools" / "audit_kb.py")],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Knowledge-base audit PASSED", result.stdout)

    def test_qris_code_context_is_scoped(self):
        with tempfile.TemporaryDirectory() as temp:
            output = str(Path(temp) / "qris-context.md")
            result = self.run_tool(
                "--task", "snap.qris.generate", "--for-code", "--output", output
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            packed = Path(output).read_text(encoding="utf-8")
            self.assertIn("snap.qris.generate", packed)
            self.assertIn("/snap-adapter/b2b/v1.0/qr/qr-mpm-generate", packed)
            self.assertIn("SNAP symmetric transactional signature", packed)
            self.assertIn("pub fn sign_snap_symmetric", packed)
            self.assertNotIn("checkout.create_payment", packed)
            self.assertNotIn("DOKU Checkout - product guide", packed)

    def test_qris_minimal_context_uses_quickref_not_full_guide(self):
        with tempfile.TemporaryDirectory() as temp:
            output = str(Path(temp) / "qris-context.md")
            result = self.run_tool(
                "--task", "snap.qris.generate", "--output", output
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            packed = Path(output).read_text(encoding="utf-8")
            self.assertIn("SNAP QRIS — quick reference", packed)
            self.assertIn("snap.qris.generate", packed)
            self.assertNotIn("SNAP QRIS - extracted product specification", packed)
            self.assertNotIn("Refund Service", packed)

    def test_max_token_limit_fails_without_truncating(self):
        result = self.run_tool(
            "--task", "snap.qris.generate", "--max-tokens", "1"
        )
        self.assertEqual(result.returncode, 3)
        self.assertIn("no content was silently truncated", result.stderr)

    def test_unknown_task_fails_clearly(self):
        result = self.run_tool("--task", "does.not.exist")
        self.assertEqual(result.returncode, 2)
        self.assertIn("Unknown task ID", result.stderr)

    def test_va_check_status_context_is_scoped(self):
        with tempfile.TemporaryDirectory() as temp:
            output = str(Path(temp) / "va-status.md")
            result = self.run_tool(
                "--task", "snap.va.check_status", "--for-code", "--output", output
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            packed = Path(output).read_text(encoding="utf-8")
            self.assertIn("/orders/v1.0/transfer-va/status", packed)
            self.assertIn("SNAP Virtual Account", packed)
            self.assertNotIn("/snap-adapter/b2b/v1.0/qr/qr-mpm-generate", packed)

    def test_direct_debit_check_status_context_is_scoped(self):
        with tempfile.TemporaryDirectory() as temp:
            output = str(Path(temp) / "debit-status.md")
            result = self.run_tool(
                "--task", "snap.direct_debit.check_status", "--output", output
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            packed = Path(output).read_text(encoding="utf-8")
            self.assertIn("/orders/v1.0/debit/status", packed)
            self.assertIn('"03": "Pending"', packed)
            self.assertNotIn("checkout.create_payment", packed)

    def test_non_snap_check_status_context_is_scoped(self):
        with tempfile.TemporaryDirectory() as temp:
            output = str(Path(temp) / "non-snap-status.md")
            result = self.run_tool(
                "--task", "non_snap.check_status", "--for-code", "--output", output
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            packed = Path(output).read_text(encoding="utf-8")
            self.assertIn("/orders/v1/status/{order.invoice_number_or_request_id}", packed)
            self.assertIn("Non-SNAP", packed)
            self.assertNotIn('"id": "snap.debit.check_status"', packed)

    def test_kirimdoku_status_context_keeps_schema_blocked(self):
        with tempfile.TemporaryDirectory() as temp:
            output = str(Path(temp) / "kirimdoku-status.md")
            result = self.run_tool(
                "--task", "payout.kirim_doku.check_status", "--output", output
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            packed = Path(output).read_text(encoding="utf-8")
            self.assertIn("/snap/v1.1/qr/qr-mpm-status", packed)
            self.assertIn("SRC-006", packed)
            self.assertIn("NEEDS_CONFIRMATION", packed)

    def test_kirimdoku_unpaid_notification_route_is_scoped(self):
        with tempfile.TemporaryDirectory() as temp:
            output = str(Path(temp) / "unpaid-notification.md")
            result = self.run_tool(
                "--task", "payout.kirim_doku.unpaid_notification", "--output", output
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            packed = Path(output).read_text(encoding="utf-8")
            self.assertIn("Kirim DOKU Unpaid Notification", packed)
            self.assertIn("transactionStatus", packed)
            self.assertNotIn('"id": "payout.kirim_doku.refund_notification"', packed)

    def test_checkout_cancel_order_context_is_scoped(self):
        with tempfile.TemporaryDirectory() as temp:
            output = str(Path(temp) / "checkout-cancel.md")
            result = self.run_tool(
                "--task", "checkout.cancel_order", "--for-code", "--output", output
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            packed = Path(output).read_text(encoding="utf-8")
            self.assertIn("/checkout/v3/cancellations", packed)
            self.assertIn("not enabled by default", packed)
            self.assertIn("QRIS", packed)
            self.assertNotIn('"id": "checkout.create_payment"', packed)

    def test_non_snap_card_refund_context_is_scoped(self):
        with tempfile.TemporaryDirectory() as temp:
            output = str(Path(temp) / "card-refund.md")
            result = self.run_tool(
                "--task", "non_snap.card.refund", "--for-code", "--output", output
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            packed = Path(output).read_text(encoding="utf-8")
            self.assertIn("/cancellation/credit-card/refund", packed)
            self.assertIn("Capture Request-Id", packed)
            self.assertIn("PARTIAL_REFUND", packed)
            self.assertNotIn('"id": "non_snap.card.payment_page"', packed)

    def test_list_tasks(self):
        result = self.run_tool("--list")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("snap.qris.generate", result.stdout)
        self.assertIn("non_snap.alfa.dipc", result.stdout)


if __name__ == "__main__":
    unittest.main()
