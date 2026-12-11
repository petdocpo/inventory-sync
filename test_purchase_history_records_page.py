# test_purchase_history_records_page.py — /purchase-history의 purchase_records 전환 테스트
import asyncio
import os
import sqlite3
import tempfile
import unittest

import main


class PurchaseRecordsQueryTest(unittest.TestCase):
    def setUp(self):
        fd, self.db_path = tempfile.mkstemp(suffix=".db")
        os.close(fd)
        conn = sqlite3.connect(self.db_path)
        conn.execute(
            "CREATE TABLE purchase_records ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, purchase_datetime TEXT, branch_name TEXT, "
            "vendor TEXT, item_name TEXT, item_code TEXT, quantity REAL, inventory_qty REAL, "
            "purchase_unit_qty INTEGER, unit_price REAL, total_price REAL, status TEXT, created_at TEXT)"
        )
        conn.execute("CREATE TABLE system_settings (key TEXT PRIMARY KEY, value TEXT)")
        conn.execute(
            "INSERT INTO purchase_records (purchase_datetime, branch_name, vendor, item_name, item_code, quantity, status) VALUES "
            "('2026-12-10 09:00:00', '경기 일산점', '타라그래픽스', '발주 박스', 'IC-1', 2, '접수'),"
            "('2026-12-11 09:00:00', '경기 일산점', '타라그래픽스', '발주 박스', 'IC-1', 3, '승인'),"
            "('2026-12-11 10:00:00', '경기 일산점', '아모리펫', '키링 액자', 'IC-2', 1, '입고'),"
            "('2026-12-11 11:00:00', '세종점', '타라그래픽스', '발주 박스', 'IC-1', 4, '반려')"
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

    def test_query_filters_branch_status_vendor_product_and_dates(self):
        rows, err, total = main.fetch_purchase_records(
            branch_name="경기 일산점", vendor_filter="타라", product_filter="박스",
            status_filter="접수", date_from="2026-12-10", date_to="2026-12-10",
        )
        self.assertIsNone(err)
        self.assertEqual(total, 1)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["status"], "접수")
        self.assertEqual(rows[0]["quantity"], 2)

    def test_query_orders_latest_first_and_reports_filtered_total(self):
        rows, err, total = main.fetch_purchase_records(branch_name="경기 일산점", limit=2)
        self.assertIsNone(err)
        self.assertEqual(total, 3)
        self.assertEqual(len(rows), 2)
        self.assertEqual([r["status"] for r in rows], ["입고", "승인"])

    def test_branch_user_page_is_forced_to_own_branch_and_read_only(self):
        old_get_session = main.get_session
        old_get_branches = main.get_branches
        try:
            main.get_session = lambda token: {"role": "branch", "branch_code": "GJILSAN"}
            main.get_branches = lambda branch_type=None: [
                {"branch_code": "GJILSAN", "branch_name": "경기 일산점"},
                {"branch_code": "SEJONG", "branch_name": "세종점"},
            ]
            response = asyncio.run(main.purchase_history_page(
                session_token="token", branch_filter="세종점", status_filter="접수"
            ))
            html = response.body.decode("utf-8")
            self.assertIn("접수", html)
            self.assertIn('value="접수" selected', html)
            self.assertIn("purchase_records", html)
            self.assertIn("발주 박스", html)
            self.assertNotIn("세종점", html)
            self.assertNotIn("phDeleteBtn", html)
            self.assertNotIn("/purchase-history/delete", html)
        finally:
            main.get_session = old_get_session
            main.get_branches = old_get_branches


class PurchaseHistoryPageStructureTest(unittest.TestCase):
    def test_page_uses_purchase_records_and_shows_raw_status(self):
        src = open("main.py", encoding="utf-8").read()
        start = src.index("async def purchase_history_page")
        end = src.index("def init_db", start)
        body = src[start:end]
        self.assertIn("fetch_purchase_records", body)
        self.assertIn("status_filter", body)
        self.assertNotIn("fetch_purchase_history", body)
        self.assertNotIn("send_status", body)
        self.assertNotIn("phDeleteBtn", body)
        self.assertNotIn("/purchase-history/delete", body)
        self.assertNotIn("async def delete_purchase_history_rows", src)
        self.assertNotIn("async def update_purchase_history_quantity", src)

    def test_status_badge_preserves_ubiplus_status_text(self):
        self.assertIn("접수", main._purchase_record_status_badge("접수"))
        self.assertIn("승인", main._purchase_record_status_badge("승인"))
        self.assertIn("입고", main._purchase_record_status_badge("입고"))
        self.assertIn("반려", main._purchase_record_status_badge("반려"))
        self.assertNotIn("완료", main._purchase_record_status_badge("입고"))
        self.assertNotIn("대기", main._purchase_record_status_badge("접수"))

    def test_legacy_purchase_history_mutation_endpoints_are_retired(self):
        old_get_session = main.get_session
        try:
            main.get_session = lambda token: {"role": "master", "branch_code": "MASTER"}
            delete_resp = asyncio.run(main.purchase_history_delete(None, session_token="token"))
            update_resp = asyncio.run(main.purchase_history_update_quantity(None, session_token="token"))
        finally:
            main.get_session = old_get_session
        self.assertEqual(delete_resp.status_code, 410)
        self.assertEqual(update_resp.status_code, 410)


if __name__ == "__main__":
    unittest.main()
