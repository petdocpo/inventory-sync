# test_manual_safety_override.py — 수동 안전재고 우선 설정 단위 테스트
import unittest

import main


class FakeConn:
    def __init__(self):
        self.queries = []
        self.rows = []

    def execute(self, query, params=None):
        q = " ".join(str(query).split())
        self.queries.append((q, list(params or [])))
        if q.startswith("SELECT id, item_code"):
            self.rows = [
                {"id": 1, "item_code": "IC-1"},
                {"id": 2, "item_code": "IC-1"},
            ]
        return self

    def fetchall(self):
        return self.rows


class ManualSafetyOverrideTest(unittest.TestCase):
    def test_set_manual_safety_override_applies_item_code_wide(self):
        conn = FakeConn()
        main._set_manual_safety_override(conn, [1], True, "2026-12-08T00:00:00")
        updates = [(q, p) for q, p in conn.queries if q.startswith("UPDATE product_master")]
        self.assertEqual(len(updates), 1)
        q, params = updates[0]
        self.assertIn("manual_safety_override=?", q)
        self.assertIn("item_code IN", q)
        self.assertEqual(params[0], True)
        self.assertEqual(params[-1], "IC-1")

    def test_purchase_order_query_reads_manual_override(self):
        src = open("main.py", encoding="utf-8").read()
        self.assertIn("manual_safety_override", src)
        self.assertIn('"manual_override": manual_override', src)


if __name__ == "__main__":
    unittest.main()
