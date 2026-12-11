# test_purchase_legacy_readers.py — purchase_history 레거시 reader의 purchase_records 전환 테스트
import os
import sqlite3
import tempfile
import unittest

import main


class PurchaseLegacyReaderTest(unittest.TestCase):
    def setUp(self):
        fd, self.db_path = tempfile.mkstemp(suffix=".db")
        os.close(fd)
        conn = sqlite3.connect(self.db_path)
        conn.execute(
            "CREATE TABLE purchase_records ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, purchase_datetime TEXT, branch_name TEXT, "
            "vendor TEXT, item_name TEXT, item_code TEXT, quantity REAL, status TEXT, created_at TEXT)"
        )
        conn.execute(
            "INSERT INTO purchase_records (purchase_datetime, branch_name, vendor, item_name, item_code, quantity, status, created_at) VALUES "
            "('2026-12-01 09:00:00', '경기 일산점', '타라그래픽스', '발주 박스', 'IC-1', 2, '승인', '2026-12-01T09:01:00'),"
            "('2026-12-02 09:00:00', '경기 일산점', '타라그래픽스', '발주 박스', 'IC-1', 3, '입고', '2026-12-02T09:01:00'),"
            "('2026-12-03 09:00:00', '경기 일산점', '타라그래픽스', '발주 박스', 'IC-1', 4, '접수', '2026-12-03T09:01:00'),"
            "('2026-12-04 09:00:00', '경기 일산점', '타라그래픽스', '발주 박스', 'IC-1', 5, '반려', '2026-12-04T09:01:00'),"
            "('2026-11-30 09:00:00', '경기 일산점', '타라그래픽스', '발주 박스', 'IC-1', 6, '입고', '2026-11-30T09:01:00')"
        )
        conn.commit()
        conn.close()
        self.old_get_conn = main.get_conn

        def connect():
            c = sqlite3.connect(self.db_path)
            c.row_factory = sqlite3.Row
            return c

        main.get_conn = connect

    def tearDown(self):
        main.get_conn = self.old_get_conn
        os.unlink(self.db_path)

    def test_statement_orders_use_purchase_records_approved_received_only(self):
        rows, err, fallback = main._stmt_fetch_orders("2026-12", "")
        self.assertIsNone(err)
        self.assertFalse(fallback)
        self.assertEqual(len(rows), 2)
        self.assertEqual([r["quantity"] for r in rows], [2.0, 3.0])
        self.assertEqual(rows[0]["product_name"], "발주 박스")
        self.assertEqual(rows[0]["branch"], "경기 일산점")
        self.assertEqual(rows[0]["order_datetime"], "2026-12-01 09:00:00")

    def test_new_purchase_records_use_created_at_watermark(self):
        rows, err = main.fetch_new_purchase_records_since("2026-12-02T00:00:00")
        self.assertIsNone(err)
        self.assertEqual([r["status"] for r in rows], ["입고", "접수", "반려"])
        self.assertEqual(rows[0]["item_name"], "발주 박스")


class PurchaseLegacyReaderStructureTest(unittest.TestCase):
    def test_cron_and_statement_no_longer_read_purchase_history(self):
        src = open("main.py", encoding="utf-8").read()
        start = src.index("async def cron_check_new_purchase")
        end = src.index("EOD_ALERT_DEDUP_DAYS", start)
        cron_body = src[start:end]
        self.assertIn("fetch_new_purchase_records_since", cron_body)
        self.assertIn("branch_name", cron_body)
        self.assertIn("item_name", cron_body)
        self.assertNotIn("fetch_purchase_history", cron_body)

        start = src.index("def _stmt_fetch_orders")
        end = src.index("def _stmt_order_item_code", start)
        stmt_body = src[start:end]
        self.assertIn("purchase_records", stmt_body)
        self.assertIn("승인", stmt_body)
        self.assertIn("입고", stmt_body)
        self.assertNotIn("fetch_purchase_history", stmt_body)

        start = src.index("async def _stmt_detail_html")
        end = src.index("def _stmt_list_html", start)
        detail_body = src[start:end]
        self.assertNotIn("po-qty", detail_body)
        self.assertNotIn("/purchase-history/update-quantity", detail_body)
        self.assertIn("유비플러스에서 정정", detail_body)


if __name__ == "__main__":
    unittest.main()
