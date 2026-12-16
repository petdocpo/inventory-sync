import json
import unittest

import main


class FakeCursor:
    def __init__(self, rows):
        self.rows = rows
    def fetchall(self):
        return self.rows


class FakeConn:
    def __init__(self, rows):
        self.rows = rows
        self.queries = []
    def execute(self, q, params=()):
        self.queries.append((q, params))
        return FakeCursor(self.rows)


class ReceiptOcrIntegrationTest(unittest.TestCase):
    def test_clean_payload_rejects_unknown_and_masks_evidence(self):
        fields, warnings, lines = main._receipt_ocr_clean_payload(
            {
                "KB국민카드": {"count": 2, "amount": 50000, "confidence": .9, "evidence": "카드 1234-5678-9012-3456"},
                "알수없음": {"count": 9, "amount": 999},
            },
            ["경고 010-1234-5678"],
            ["line"],
        )
        self.assertIn("KB국민카드", fields)
        self.assertNotIn("알수없음", fields)
        self.assertNotIn("5678-9012", fields["KB국민카드"]["evidence"])
        self.assertNotIn("010-1234", warnings[0])

    def test_prefill_merges_disjoint_and_drops_conflict(self):
        rows = [
            {"fields_json": json.dumps({"KB국민카드": {"count": 1, "amount": 10000}, "신한카드": {"count": 1, "amount": 20000}}), "warnings_json": "[]", "confidence": .9},
            {"fields_json": json.dumps({"현대카드": {"count": 2, "amount": 30000}, "신한카드": {"count": 2, "amount": 99999}}), "warnings_json": "[]", "confidence": .8},
        ]
        fields, notes = main._closing_receipt_ocr_prefill(FakeConn(rows), "경기김포점", "2026-12-17")
        self.assertEqual(fields["KB국민카드"]["amount"], 10000)
        self.assertEqual(fields["현대카드"]["amount"], 30000)
        self.assertNotIn("신한카드", fields)
        self.assertTrue(any("신한카드" in n for n in notes))

    def test_prefill_duplicate_same_value_not_double_counted(self):
        row = {"fields_json": json.dumps({"BC카드": {"count": 1, "amount": 10000}}), "warnings_json": "[]", "confidence": .9}
        fields, notes = main._closing_receipt_ocr_prefill(FakeConn([row, dict(row)]), "경기김포점", "2026-12-17")
        self.assertEqual(fields["BC카드"]["count"], 1)
        self.assertEqual(fields["BC카드"]["amount"], 10000)

    def test_claim_endpoint_claims_pending_job(self):
        import os
        from unittest import mock
        from fastapi.testclient import TestClient
        conn = EndpointConn()
        old = os.environ.get("CRON_SECRET")
        os.environ["CRON_SECRET"] = "test-secret"
        try:
            with mock.patch.object(main, "get_conn", return_value=conn):
                client = TestClient(main.app)
                resp = client.post("/api/ocr/receipt/claim",
                    headers={"Authorization": "Bearer test-secret"},
                    json={"worker_id": "test-worker", "limit": 1})
        finally:
            if old is None:
                os.environ.pop("CRON_SECRET", None)
            else:
                os.environ["CRON_SECRET"] = old
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(len(data["jobs"]), 1)
        self.assertTrue(any("UPDATE receipt_ocr_jobs SET status='processing'" in q for q, _ in conn.queries))


if __name__ == "__main__":
    unittest.main()

class EndpointCursor:
    def __init__(self, row=None, rows=None, rowcount=1):
        self.row = row
        self.rows = rows or []
        self.rowcount = rowcount
    def fetchone(self):
        return self.row
    def fetchall(self):
        return self.rows


class EndpointConn:
    def __init__(self):
        self.job = {"id": 7, "receipt_image_id": 3, "branch_key": "경기김포점", "pay_date": "2026-12-17", "attempts": 1}
        self.queries = []
    def execute(self, q, params=()):
        self.queries.append((q, params))
        if "SELECT * FROM receipt_ocr_jobs WHERE id=?" in q:
            return EndpointCursor(row=self.job)
        if "WHERE status='pending'" in q and q.strip().startswith("SELECT"):
            return EndpointCursor(rows=[{"id": 7, "receipt_image_id": 3, "branch_key": "경기김포점", "pay_date": "2026-12-17", "status": "pending"}])
        return EndpointCursor()
    def commit(self):
        pass
    def rollback(self):
        pass
    def close(self):
        pass


class ReceiptOcrEndpointTest(unittest.TestCase):
    def test_result_endpoint_requires_auth(self):
        from fastapi.testclient import TestClient
        client = TestClient(main.app)
        resp = client.post("/api/ocr/receipt/result", json={"job_id": 7, "ok": True})
        self.assertEqual(resp.status_code, 401)

    def test_result_endpoint_stores_cleaned_payload(self):
        import os
        from unittest import mock
        from fastapi.testclient import TestClient
        conn = EndpointConn()
        old = os.environ.get("CRON_SECRET")
        os.environ["CRON_SECRET"] = "test-secret"
        try:
            with mock.patch.object(main, "get_conn", return_value=conn):
                client = TestClient(main.app)
                resp = client.post("/api/ocr/receipt/result",
                    headers={"Authorization": "Bearer test-secret"},
                    json={"job_id": 7, "ok": True, "confidence": .8,
                          "fields": {"KB국민카드": {"count": 1, "amount": 10000, "evidence": "1234-5678-9012-3456"}},
                          "warnings": [], "lines": []})
        finally:
            if old is None:
                os.environ.pop("CRON_SECRET", None)
            else:
                os.environ["CRON_SECRET"] = old
        self.assertEqual(resp.status_code, 200)
        self.assertTrue(any("INSERT INTO receipt_ocr_results" in q for q, _ in conn.queries))
        self.assertTrue(any("status='done'" in q for q, _ in conn.queries))
