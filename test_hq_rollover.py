import os
import sqlite3
import tempfile
import unittest
from unittest import mock

import main


class HqRolloverTest(unittest.TestCase):
    def setUp(self):
        fd, self.db_path = tempfile.mkstemp(suffix=".db")
        os.close(fd)
        conn = sqlite3.connect(self.db_path)
        conn.execute("CREATE TABLE items (branch_code TEXT, item_code TEXT, item_name TEXT)")
        conn.execute("CREATE TABLE inventory (branch_code TEXT, item_name TEXT, item_code TEXT, quantity INTEGER, last_updated TEXT)")
        conn.execute("CREATE TABLE hq_bonus_log (branch_code TEXT, item_code TEXT, last_hq_total INTEGER, hq_date TEXT, updated_at TEXT, PRIMARY KEY(branch_code, item_code))")
        conn.execute("CREATE TABLE adjustment_log (branch_code TEXT, item_name TEXT, item_code TEXT, delta INTEGER, result_quantity INTEGER, adjusted_at TEXT)")
        conn.execute("CREATE TABLE system_settings (key TEXT PRIMARY KEY, value TEXT)")
        conn.execute("INSERT INTO system_settings (key, value) VALUES ('hq_filter_baseline_done', 'done')")
        conn.execute("INSERT INTO items VALUES ('경기양주점', 'CSAS01-000145', '[펫네스트] 쓰담쓰담유골함_사각_소형(S)')")
        conn.execute("INSERT INTO inventory VALUES ('경기양주점', '[펫네스트] 쓰담쓰담유골함_사각_소형(S)', 'CSAS01-000145', 13, 'before')")
        conn.execute("INSERT INTO hq_bonus_log VALUES ('경기양주점', 'CSAS01-000145', 7, '2026-12-10', 'before')")
        conn.commit()
        conn.close()

    def tearDown(self):
        os.unlink(self.db_path)

    def connect(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def apply_targets(self, target_total):
        rows = [("경기양주점", "[펫네스트] 쓰담쓰담유골함_사각_소형(S)", "CSAS01-000145", target_total)]
        with mock.patch.object(main, "get_conn", side_effect=self.connect), \
             mock.patch.object(main, "_hq_today", return_value="2026-12-11"):
            return main._apply_hq_targets(rows, "2026-12-11T00:00:00")

    def scalar(self, sql):
        conn = self.connect()
        value = conn.execute(sql).fetchone()[0]
        conn.close()
        return value

    def test_rollover_first_file_is_not_applied_and_zero_reset_does_not_reverse(self):
        first = self.apply_targets(7)
        self.assertEqual(first["applied"], 0)
        self.assertEqual(first["rollover_baseline"], 1)
        self.assertEqual(self.scalar("SELECT quantity FROM inventory"), 13)
        self.assertEqual(self.scalar("SELECT COUNT(*) FROM adjustment_log"), 0)
        self.assertEqual(self.scalar("SELECT last_hq_total FROM hq_bonus_log"), 0)
        self.assertEqual(self.scalar("SELECT hq_date FROM hq_bonus_log"), "2026-12-11")

        second = self.apply_targets(0)
        self.assertEqual(second["applied"], 0)
        self.assertEqual(self.scalar("SELECT quantity FROM inventory"), 13)
        self.assertEqual(self.scalar("SELECT COUNT(*) FROM adjustment_log"), 0)

    def test_persistent_movement_after_rollover_is_applied_once_on_next_sync(self):
        self.apply_targets(7)
        second = self.apply_targets(7)
        self.assertEqual(second["applied"], 1)
        self.assertEqual(self.scalar("SELECT quantity FROM inventory"), 20)
        self.assertEqual(self.scalar("SELECT COUNT(*) FROM adjustment_log"), 1)
        self.assertEqual(self.scalar("SELECT delta FROM adjustment_log"), 7)

        third = self.apply_targets(7)
        self.assertEqual(third["applied"], 0)
        self.assertEqual(self.scalar("SELECT quantity FROM inventory"), 20)
        self.assertEqual(self.scalar("SELECT COUNT(*) FROM adjustment_log"), 1)

    def test_item_without_prior_state_is_also_protected_on_first_daily_file(self):
        conn = self.connect()
        conn.execute("DELETE FROM hq_bonus_log")
        conn.commit()
        conn.close()

        first = self.apply_targets(7)
        self.assertEqual(first["applied"], 0)
        self.assertEqual(first["rollover_baseline"], 1)
        self.assertEqual(self.scalar("SELECT quantity FROM inventory"), 13)
        self.assertEqual(self.scalar("SELECT COUNT(*) FROM adjustment_log"), 0)
        self.assertEqual(self.scalar("SELECT COUNT(*) FROM hq_bonus_log"), 1)

    def test_first_deployed_run_preserves_same_day_state_without_reapplying_it(self):
        conn = self.connect()
        conn.execute("UPDATE hq_bonus_log SET last_hq_total=5, hq_date='2026-12-11'")
        conn.commit()
        conn.close()

        first = self.apply_targets(5)
        self.assertEqual(first["applied"], 0)
        self.assertEqual(self.scalar("SELECT last_hq_total FROM hq_bonus_log"), 5)
        self.assertEqual(self.scalar("SELECT quantity FROM inventory"), 13)
        self.assertEqual(self.scalar("SELECT COUNT(*) FROM adjustment_log"), 0)

        second = self.apply_targets(6)
        self.assertEqual(second["applied"], 1)
        self.assertEqual(self.scalar("SELECT delta FROM adjustment_log"), 1)
        self.assertEqual(self.scalar("SELECT quantity FROM inventory"), 14)


if __name__ == "__main__":
    unittest.main()
