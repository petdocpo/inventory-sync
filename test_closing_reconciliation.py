# test_closing_reconciliation.py — 결제 15분 최신본/마감 후 비교 기능 단위 테스트
import asyncio
import unittest
from unittest import mock

import main


class ClosingReconciliationTest(unittest.TestCase):
    def test_payment_latest_saves_replaceable_live_slot(self):
        row = ("2026-12-07", "2026-12-07 12:00", "지점", "고객", "카드", "정상",
               10000, "KB국민카드", "12345678")
        with mock.patch.object(main, "_cron_source_url", return_value=main.PAYMENT_S3_BASE_URL), \
             mock.patch.object(main, "_payment_http_get_meta", return_value=(b"csv", {"last_modified": ""})), \
             mock.patch.object(main, "_parse_payment_csv", return_value=([row], [], set())), \
             mock.patch.object(main, "_save_payment_rows") as save_rows, \
             mock.patch.object(main, "_payment_log_insert"):
            result = asyncio.run(main._sync_payment_latest("20261207"))
        self.assertEqual(result["status"], "ok")
        self.assertEqual(save_rows.call_count, 1)
        self.assertEqual(save_rows.call_args[0][1], "2026-12-07")
        self.assertEqual(save_rows.call_args[0][2], main.PAYMENT_LIVE_SLOT)
        self.assertEqual(result["results"][0]["inserted"], 1)

    def test_payment_latest_missing_file_is_not_cron_failure(self):
        import urllib.error
        err = urllib.error.HTTPError("https://example.test/payment.csv", 403, "Forbidden", {}, None)
        with mock.patch.object(main, "_cron_source_url", return_value=main.PAYMENT_S3_BASE_URL), \
             mock.patch.object(main, "_payment_http_get_meta", side_effect=err), \
             mock.patch.object(main, "_save_payment_rows") as save_rows, \
             mock.patch.object(main, "_payment_log_insert") as log_insert:
            result = asyncio.run(main._sync_payment_latest("20261208"))
        self.assertEqual(result["results"][0]["status"], "missing")
        self.assertEqual(save_rows.call_count, 0)
        self.assertEqual(log_insert.call_count, 1)

    def test_payment_fingerprint_changes_only_when_content_changes(self):
        class Conn:
            def __init__(self, rows):
                self.rows = rows
            def execute(self, sql, params=None):
                class Cur:
                    def __init__(self, rows):
                        self._rows = rows
                    def fetchall(self):
                        return self._rows
                return Cur(self.rows)

        base = [{
            "branch_name": "경기 화성1호점", "pay_datetime": "2026-12-07 12:00",
            "customer_name": "고객", "pay_type": "카드", "card_company": "KB국민카드",
            "approve_amount": 10000, "pay_status": "정상", "approval_no": "1234",
        }]
        fp1 = main._closing_payment_fingerprint(Conn(base), "2026-12-07", "L", "경기화성1호점")
        fp2 = main._closing_payment_fingerprint(Conn([dict(base[0])]), "2026-12-07", "L", "경기화성1호점")
        changed = dict(base[0], approve_amount=20000)
        fp3 = main._closing_payment_fingerprint(Conn([changed]), "2026-12-07", "L", "경기화성1호점")
        self.assertEqual(fp1, fp2)
        self.assertNotEqual(fp1, fp3)

    def test_payment_diff_compares_point_in_time_rows(self):
        before = [
            {"pay_datetime": "2026-12-07 10:00", "customer_name": "김철수", "pay_type": "카드",
             "approve_amount": 100000, "card_company": "BC카드", "approval_no": "A1",
             "card_no_masked": "1", "pay_status": "정상", "receipt_no": "R1"},
            {"pay_datetime": "2026-12-07 11:00", "customer_name": "이영희", "pay_type": "카드",
             "approve_amount": 200000, "card_company": "신한카드", "approval_no": "A2",
             "card_no_masked": "2", "pay_status": "정상", "receipt_no": "R2"},
        ]
        unchanged = [dict(r) for r in before]
        self.assertEqual(main._closing_payment_diff_rows(before, unchanged), [])

        after = [dict(r) for r in before]
        after[1]["pay_status"] = "취소"
        after.append({"pay_datetime": "2026-12-07 12:00", "customer_name": "박민수", "pay_type": "카드",
                      "approve_amount": 50000, "card_company": "KB국민카드", "approval_no": "A3",
                      "card_no_masked": "3", "pay_status": "정상", "receipt_no": "R3"})
        diffs = main._closing_payment_diff_rows(before, after)
        self.assertEqual([d["kind"] for d in diffs], ["changed", "added"])
        self.assertEqual(diffs[0]["changes"][0]["field"], "pay_status")

    def test_live_slot_label(self):
        self.assertEqual(main.CLOSING_SLOT_LABELS[main.PAYMENT_LIVE_SLOT], "최신(15분)")


if __name__ == "__main__":
    unittest.main()
