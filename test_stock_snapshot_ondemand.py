import importlib
import os
import sys
import types
import unittest


class _FakeConn:
    """쿼리 실행을 기록하는 페이크 커넥션 — exist_row를 주입하면 SELECT 1 ... LIMIT 1이 행을 반환"""

    def __init__(self, exist_row=None, count_rows=0):
        self.exist_row = exist_row
        self.count_rows = count_rows
        self.queries = []
        self.committed = False

    def execute(self, query, params=None):
        self.queries.append((query, params))
        self._last = query
        return self

    def fetchone(self):
        if "LIMIT 1" in self._last and "stock_daily_snapshot" in self._last:
            return self.exist_row
        if "COUNT(*)" in self._last:
            return {"cnt": self.count_rows, "ups_cnt": self.count_rows}
        return None

    def fetchall(self):
        return []

    def commit(self):
        self.committed = True

    def rollback(self):
        pass

    def close(self):
        pass


def _install_fake_db_module(conn_holder):
    fake_db = types.ModuleType("db")
    fake_db.USE_POSTGRES = True
    fake_db.get_conn = lambda: conn_holder["conn"]
    fake_db.pk_column = lambda: "id SERIAL PRIMARY KEY"
    fake_db.upsert_suffix = lambda conflict_cols, update_clause: (
        f"ON CONFLICT({conflict_cols}) DO UPDATE SET {update_clause}"
    )
    sys.modules["db"] = fake_db


class StockSnapshotOndemandTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        os.environ["DATABASE_URL"] = ""
        cls.holder = {"conn": _FakeConn()}
        if "main" in sys.modules:
            cls.main = sys.modules["main"]
        else:
            _install_fake_db_module(cls.holder)
            cls.main = importlib.import_module("main")

    def setUp(self):
        self.main_mod = self.__class__.main
        self.__class__.holder["conn"] = _FakeConn()
        self.main_mod.get_conn = lambda: self.__class__.holder["conn"]

    def _conn(self):
        return self.__class__.holder["conn"]

    # 1) 이미 스냅샷이 있으면 INSERT하지 않는다 (기준 고정 — 덮어쓰기 금지)
    def test_capture_skips_when_snapshot_exists(self):
        conn = _FakeConn(exist_row={"x": 1})
        self.__class__.holder["conn"] = conn
        from datetime import date
        result = self.main_mod._capture_stock_snapshot_on_input("경기용인점", date(2026, 12, 9))
        inserts = [q for q, _ in conn.queries if q.strip().upper().startswith("INSERT INTO STOCK_DAILY_SNAPSHOT")
                   or "INSERT INTO stock_daily_snapshot" in q]
        self.assertEqual(inserts, [], "스냅샷이 있으면 INSERT가 없어야 함")
        self.assertFalse(result["created"])

    # 2) 스냅샷이 없으면 slot='M'·불일치만 캡처하고 절대 덮어쓰지 않는다
    def test_capture_inserts_mismatch_only_when_absent(self):
        conn = _FakeConn(exist_row=None, count_rows=3)
        self.__class__.holder["conn"] = conn
        from datetime import date
        result = self.main_mod._capture_stock_snapshot_on_input("경기용인점", date(2026, 12, 9))
        inserts = [q for q, _ in conn.queries if "INSERT INTO stock_daily_snapshot" in q]
        self.assertEqual(len(inserts), 1)
        sql = inserts[0]
        self.assertIn("'M'", sql, "슬롯은 M이어야 함")
        self.assertIn("i.quantity <> r.quantity", sql, "불일치 행만 캡처해야 함")
        self.assertIn("DO NOTHING", sql, "충돌 시 덮어쓰기 금지")
        self.assertTrue(conn.committed)
        self.assertTrue(result["created"])

    # 3) 00:06 fallback은 항상 불일치만 + 기존 스냅샷 지점 건너뜀 + 절대 덮어쓰지 않음
    def test_fallback_snapshot_is_mismatch_only_and_never_overwrites(self):
        conn = _FakeConn()
        self.__class__.holder["conn"] = conn
        self.main_mod._take_stock_snapshot("24")
        inserts = [q for q, _ in conn.queries if "INSERT INTO stock_daily_snapshot" in q]
        self.assertEqual(len(inserts), 1)
        sql = inserts[0]
        self.assertIn("i.quantity <> r.quantity", sql, "24시 슬롯도 불일치만 저장해야 함")
        self.assertIn("NOT EXISTS", sql, "이미 스냅샷 있는 지점은 건너뛰어야 함")
        self.assertIn("DO NOTHING", sql)
        self.assertNotIn("DO UPDATE", sql, "fallback은 절대 덮어쓰지 않음")

    # 4) 미마감 스냅샷 정리 — 수정 가능 기간(당일+전일) 기준으로 삭제한다
    def test_fallback_deletes_snapshots_past_editable_window(self):
        conn = _FakeConn()
        self.__class__.holder["conn"] = conn
        self.main_mod._take_stock_snapshot("24")
        deletes = [(q, p) for q, p in conn.queries
                   if "DELETE FROM stock_daily_snapshot" in q and "snap_date <" in q]
        self.assertEqual(len(deletes), 1)
        from datetime import datetime as dt, timedelta as td, timezone as tz
        expected = (dt.now(tz(td(hours=9))).date() - td(days=1)).strftime("%Y-%m-%d")
        self.assertEqual(deletes[0][1][0], expected, "당일+전일 이전 날짜만 삭제해야 함")

    # 5) 크론은 slot 24에서만 스냅샷을 찍는다 (21/22 폐지)
    def test_cron_skips_snapshot_for_slots_21_22(self):
        import inspect
        src = inspect.getsource(self.main_mod.cron_sync_payment_records)
        self.assertIn('slot == "24"', src, "크론은 24시 슬롯에서만 스냅샷 실행")
        self.assertIn("21/22시 슬롯 스냅샷은 폐지", src)

    # 6) 마감 확정 시에만 스냅샷 삭제 로직이 저장 경로에 있다
    def test_close_deletes_snapshot_after_freezing_lines(self):
        import inspect
        src = inspect.getsource(self.main_mod.stock_closing_save)
        del_idx = src.find("DELETE FROM stock_daily_snapshot")
        freeze_idx = src.find("INSERT INTO stock_closing_lines")
        self.assertTrue(freeze_idx != -1 and del_idx != -1)
        self.assertLess(freeze_idx, del_idx, "동결 라인 저장 후에 스냅샷 삭제가 와야 함")
        self.assertIn('mode == "close"', src)


if __name__ == "__main__":
    unittest.main()
