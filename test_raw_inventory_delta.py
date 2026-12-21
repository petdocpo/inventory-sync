import os
import sqlite3
import tempfile
import unittest
from unittest import mock

import main


class LiteConn:
    def __init__(self, path):
        self.raw = sqlite3.connect(path)
        self.raw.row_factory = sqlite3.Row

    def execute(self, query, params=None):
        cur = self.raw.execute(query, params or [])
        self._cursor = cur
        return cur

    def commit(self):
        self.raw.commit()

    def rollback(self):
        self.raw.rollback()

    def close(self):
        self.raw.close()


def make_csv(rows):
    lines = ["지점,상품명,품번,기말수량,증가수량,감소수량,재고조정"]
    for qty, item in rows:
        lines.append(f"경기 김포점,테스트사료{item},{item},{qty},0,0,0")
    return "\n".join(lines) + "\n"


class RawInventoryDeltaTest(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.db_path = os.path.join(self.tmp.name, "test.db")
        con = sqlite3.connect(self.db_path)
        con.executescript("""
        CREATE TABLE raw_inventory (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          branch_code TEXT NOT NULL, branch_name TEXT NOT NULL,
          item_name TEXT NOT NULL, item_code TEXT NOT NULL,
          quantity INTEGER DEFAULT 0, source TEXT DEFAULT 'branch', uploaded_at TEXT,
          UNIQUE(branch_code,item_code)
        );
        CREATE TABLE raw_inventory_history (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          branch_code TEXT NOT NULL, item_code TEXT NOT NULL,
          quantity INTEGER, synced_at TEXT
        );
        CREATE TABLE raw_inventory_sync_state (
          branch_code TEXT PRIMARY KEY, last_synced_at TEXT, source TEXT,
          row_count INTEGER DEFAULT 0, payload_hash TEXT, updated_at TEXT,
          receipt_id INTEGER, upstream_last_modified TEXT, etag TEXT, receipt_status TEXT
        );
        CREATE TABLE external_ingest_receipts (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          job TEXT NOT NULL, target_key TEXT NOT NULL DEFAULT 'latest',
          source TEXT NOT NULL, status TEXT NOT NULL, received_at TEXT,
          upstream_last_modified TEXT, etag TEXT, sha256 TEXT,
          row_count INTEGER DEFAULT 0, payload_bytes INTEGER DEFAULT 0,
          detail TEXT, created_at TEXT
        );
        CREATE TABLE items (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          branch_code TEXT, branch_name TEXT, item_name TEXT, item_code TEXT, created_at TEXT,
          UNIQUE(branch_code,item_code)
        );
        CREATE TABLE inventory (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          branch_code TEXT, item_name TEXT, item_code TEXT, quantity INTEGER, last_updated TEXT,
          UNIQUE(branch_code,item_code)
        );
        """)
        con.commit(); con.close()
        self.csv_text = make_csv([(10, "A1"), (20, "A2")])

    def tearDown(self):
        self.tmp.cleanup()

    def conn(self):
        return LiteConn(self.db_path)

    def scalar(self, sql, params=()):
        con = sqlite3.connect(self.db_path)
        try:
            return con.execute(sql, params).fetchone()[0]
        finally:
            con.close()

    async def run_sync(self):
        patches = [
            mock.patch.object(main, "get_conn", side_effect=self.conn),
            mock.patch.object(main, "_fallback_take_with_meta", return_value={
                "payload": self.csv_text, "created_at": "2026-12-21 21:00:00",
                "received_at": "2026-12-21T12:00:00", "etag": "", "upstream_last_modified": "",
            }),
            mock.patch.object(main, "get_branches", return_value=[{"branch_name": "경기 김포점", "branch_code": "경기김포점"}]),
            mock.patch.object(main, "_today_scan_out_map", return_value={}),
            mock.patch.object(main, "is_item_consumable", return_value=False),
            mock.patch.object(main, "_apply_hq_targets", return_value={"applied": 0}),
            mock.patch.object(main, "_sync_item_names_by_code", return_value={}),
            mock.patch.object(main, "_cleanup_orphan_inventory", return_value={}),
        ]
        for p in patches:
            p.start()
            self.addCleanup(p.stop)
        return await main._fetch_and_process_s3_csv()

    async def test_unchanged_rows_are_not_rewritten_and_duplicate_receipt_is_not_new_data(self):
        first = await self.run_sync()
        self.assertEqual(first["raw_delta"]["inserted"], 2)
        self.assertEqual(first["ingest_status"], "applied")
        first_ts = self.scalar("SELECT uploaded_at FROM raw_inventory WHERE item_code='A1'")
        first_state_ts = self.scalar("SELECT last_synced_at FROM raw_inventory_sync_state WHERE branch_code='경기김포점'")
        self.assertEqual(self.scalar("SELECT COUNT(*) FROM raw_inventory_history"), 2)

        second = await self.run_sync()
        self.assertEqual(second["raw_delta"]["unchanged"], 2)
        self.assertEqual(second["raw_delta"]["inserted"], 0)
        self.assertEqual(second["raw_delta"]["updated"], 0)
        self.assertEqual(second["ingest_status"], "no_new_data")
        self.assertIn("신규 데이터 없음", second["provenance_warning"])
        self.assertEqual(self.scalar("SELECT COUNT(*) FROM raw_inventory"), 2)
        self.assertEqual(self.scalar("SELECT COUNT(*) FROM raw_inventory_history"), 2)
        self.assertEqual(first_ts, self.scalar("SELECT uploaded_at FROM raw_inventory WHERE item_code='A1'"))
        self.assertEqual(first_state_ts, self.scalar("SELECT last_synced_at FROM raw_inventory_sync_state WHERE branch_code='경기김포점'"))
        self.assertEqual(self.scalar("SELECT COUNT(*) FROM external_ingest_receipts"), 2)
        self.assertEqual(self.scalar("SELECT COUNT(*) FROM external_ingest_receipts WHERE status='no_new_data'"), 1)
        self.assertEqual(self.scalar("SELECT source FROM external_ingest_receipts ORDER BY id DESC LIMIT 1"), "fallback")

    async def test_changed_row_updated_and_missing_row_deleted(self):
        await self.run_sync()
        self.csv_text = make_csv([(11, "A1")])
        result = await self.run_sync()
        self.assertEqual(result["raw_delta"]["updated"], 1)
        self.assertEqual(result["raw_delta"]["deleted"], 1)
        self.assertEqual(self.scalar("SELECT quantity FROM raw_inventory WHERE item_code='A1'"), 11)
        self.assertEqual(self.scalar("SELECT COUNT(*) FROM raw_inventory WHERE item_code='A2'"), 0)
        self.assertEqual(self.scalar("SELECT COUNT(*) FROM raw_inventory_history"), 3)


if __name__ == "__main__":
    unittest.main()
