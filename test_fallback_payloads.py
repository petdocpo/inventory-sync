"""fallback_payloads 1회성 전송 수단 정책 회귀 테스트 (2026-12-11).
소비 즉시 삭제 / 폐기도 삭제 / 1일 경과 고아 청소를 검증한다."""
import os
import sqlite3
import tempfile
import unittest
from datetime import datetime, timedelta

import main


class FallbackPayloadsTest(unittest.TestCase):
    def setUp(self):
        fd, self.db_path = tempfile.mkstemp(suffix=".db")
        os.close(fd)
        conn = sqlite3.connect(self.db_path)
        conn.execute(
            "CREATE TABLE fallback_payloads (id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "job TEXT NOT NULL, target_key TEXT NOT NULL DEFAULT 'latest', "
            "payload TEXT NOT NULL, created_at TEXT, consumed_at TEXT, "
            "sha256 TEXT, etag TEXT, upstream_last_modified TEXT, received_at TEXT)")
        conn.commit()
        conn.close()
        self._orig_get_conn = main.get_conn

        def _conn():
            c = sqlite3.connect(self.db_path)
            c.row_factory = sqlite3.Row
            return c
        main.get_conn = _conn

    def tearDown(self):
        main.get_conn = self._orig_get_conn
        os.unlink(self.db_path)

    def rows(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        out = conn.execute("SELECT * FROM fallback_payloads").fetchall()
        conn.close()
        return [dict(r) for r in out]

    def seed(self, job, key, payload, created_at, consumed_at=None):
        conn = sqlite3.connect(self.db_path)
        conn.execute(
            "INSERT INTO fallback_payloads (job, target_key, payload, created_at, consumed_at) "
            "VALUES (?, ?, ?, ?, ?)", (job, key, payload, created_at, consumed_at))
        conn.commit()
        conn.close()

    def test_take_returns_payload_and_deletes_row(self):
        self.seed("sync-raw-inventory", "latest", "CSV1", "2026-12-11 10:00:00")
        got = main._fallback_take("sync-raw-inventory", "latest")
        self.assertEqual(got, "CSV1")
        self.assertEqual(self.rows(), [], "소비된 페이로드는 consumed 표기가 아니라 행 자체가 삭제되어야 한다")

    def test_take_ignores_legacy_consumed_rows(self):
        self.seed("sync-raw-inventory", "latest", "OLD", "2026-12-11 10:00:00",
                  consumed_at="2026-12-11 10:01:00")
        got = main._fallback_take("sync-raw-inventory", "latest")
        self.assertIsNone(got, "레거시 consumed 행은 절대 다시 소비되면 안 된다")
        self.assertEqual(len(self.rows()), 1)

    def test_put_replaces_unconsumed_same_key(self):
        self.seed("sync-payment-records", "20261211:L", "V1", "2026-12-11 10:00:00")
        main._fallback_put("sync-payment-records", "20261211:L", "V2")
        rows = self.rows()
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["payload"], "V2", "미소비 페이로드는 최신 것으로 교체")

    def test_discard_deletes_rows(self):
        self.seed("sync-payment-records", "20261211:L", "V1", "2026-12-11 10:00:00")
        self.assertTrue(main._fallback_discard("sync-payment-records", "20261211:L"))
        self.assertEqual(self.rows(), [], "미사용 처리도 consumed 표기가 아니라 삭제여야 한다")

    def test_sweep_deletes_only_stale_rows(self):
        now = datetime.now()
        fresh = now.strftime("%Y-%m-%d %H:%M:%S")
        stale = (now - timedelta(days=2)).strftime("%Y-%m-%d %H:%M:%S")
        self.seed("sync-payment-records", "20261210:21", "STALE", stale)
        self.seed("sync-payment-records", "20261211:L", "FRESH", fresh)
        self.seed("sync-payment-records", "20261209:L", "LEGACY-CONSUMED", stale,
                  consumed_at=stale)
        deleted = main._fallback_sweep_stale(1)
        self.assertEqual(deleted, 2, "1일 지난 행은 미소비/레거시 consumed 무관하게 전부 삭제")
        rows = self.rows()
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["payload"], "FRESH", "최근 대기 페이로드는 살아있어야 한다")

    def test_sweep_zero_when_nothing_stale(self):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.seed("sync-sales-records", "rolling14:20261210", "R", now)
        self.assertEqual(main._fallback_sweep_stale(1), 0)
        self.assertEqual(len(self.rows()), 1)


if __name__ == "__main__":
    unittest.main()
