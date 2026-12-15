import os
import sqlite3
import tempfile
import unittest

import main


class PaymentChangesLiveReadTest(unittest.TestCase):
    def setUp(self):
        fd, self.db_path = tempfile.mkstemp(suffix=".db")
        os.close(fd)
        conn = sqlite3.connect(self.db_path)
        conn.execute(
            "CREATE TABLE payment_records (id INTEGER PRIMARY KEY AUTOINCREMENT, pay_date TEXT, snapshot_slot TEXT, "
            "pay_datetime TEXT, branch_name TEXT, customer_name TEXT, customer_name_hash TEXT, pay_type TEXT, approve_amount INTEGER, "
            "card_company TEXT, approval_no TEXT, card_no_masked TEXT, pay_status TEXT, receipt_no TEXT)")
        conn.execute(
            "CREATE TABLE payment_day_snapshots (id INTEGER PRIMARY KEY AUTOINCREMENT, branch_key TEXT, branch_name TEXT, "
            "pay_date TEXT, snapshot_kind TEXT, source_slot TEXT, payload_json TEXT, row_count INTEGER, "
            "total_amount INTEGER, created_at TEXT, version INTEGER)")
        for i in range(2):
            conn.execute(
                "INSERT INTO payment_records (pay_date, snapshot_slot, pay_datetime, branch_name, customer_name, "
                "pay_type, approve_amount, card_company, approval_no, card_no_masked, pay_status, receipt_no) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                ("2026-12-10", "L", "2026-12-10 10:0%d:00" % i, "경기 화성1호점", "고객%d" % i,
                 "카드", 10000, "테스트카드", "A00%d" % i, "1234", "정상", "R00%d" % i))
        conn.execute(
            "INSERT INTO payment_day_snapshots (branch_key, branch_name, pay_date, snapshot_kind, source_slot, "
            "payload_json, row_count, total_amount, created_at, version) VALUES "
            "('경기화성1호점','경기 화성1호점','2026-12-10','final','L',"
            "'[{\"pay_datetime\":\"2026-12-10 10:00:00\",\"branch_name\":\"경기 화성1호점\",\"customer_name\":\"고객0\","
            "\"pay_type\":\"카드\",\"approve_amount\":10000,\"card_company\":\"테스트카드\",\"approval_no\":\"A000\","
            "\"card_no_masked\":\"1234\",\"pay_status\":\"정상\",\"receipt_no\":\"R000\"}]',1,10000,'2026-12-11T00:00:00',1)")
        conn.commit()
        conn.close()

    def tearDown(self):
        os.unlink(self.db_path)

    def connect(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def test_default_reads_snapshot_and_live_only_reads_live_rows(self):
        conn = self.connect()
        try:
            snap_rows = main._closing_payment_detail_rows(conn, "2026-12-10", "L", "경기화성1호점")
            live_rows = main._closing_payment_detail_rows(conn, "2026-12-10", "L", "경기화성1호점", live_only=True)
            self.assertEqual(len(snap_rows), 1)
            self.assertEqual(len(live_rows), 2)

            snap_groups = main._closing_payment_groups_for_slot(conn, "2026-12-10", "L", "경기화성1호점")
            live_groups = main._closing_payment_groups_for_slot(conn, "2026-12-10", "L", "경기화성1호점", live_only=True)
            self.assertEqual(snap_groups.get("테스트카드"), (1, 10000))
            self.assertEqual(live_groups.get("테스트카드"), (2, 20000))
        finally:
            conn.close()


if __name__ == "__main__":
    unittest.main()
