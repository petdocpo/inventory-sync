"""유령 스캔 방어 회귀 테스트 (2026-12-18).

배경: 마감 후 심야 시간대에 브라우저 탭 복원/미리보기가 /scan 주소를 재요청해
재고가 저절로 빠지는 유령 스캔이 운영에서 다수 관측됐다.
또한 동시 재요청이 1분 중복창을 함께 통과하는 레이스로 0.0초 간격 이중 반영이 있었다.

검증 범위:
- 1분 내 중복 스캔은 확인 화면으로만 넘기고 재고/scan_log를 바꾸지 않는다
- 심야 게이트(활성 시) 스캔은 확인 화면으로만 넘기고 재고/scan_log를 바꾸지 않는다
- 정상 스캔은 반영되고 /scan/done으로 리다이렉트한다
- 확인 화면 문구가 reason(dup/night)에 따라 분기한다
"""
import os
import sqlite3
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from unittest import mock

import main


def _make_scan_db(db_path):
    conn = sqlite3.connect(db_path)
    conn.execute("CREATE TABLE items (id INTEGER PRIMARY KEY AUTOINCREMENT, branch_code TEXT, branch_name TEXT, item_name TEXT, item_code TEXT)")
    conn.execute("CREATE TABLE inventory (id INTEGER PRIMARY KEY AUTOINCREMENT, branch_code TEXT, item_name TEXT, item_code TEXT, quantity INTEGER, last_updated TEXT)")
    conn.execute("CREATE TABLE scan_log (id INTEGER PRIMARY KEY AUTOINCREMENT, branch_code TEXT, branch_name TEXT, item_name TEXT, item_code TEXT, scan_type TEXT, result_quantity INTEGER, scanned_at TEXT, device_info TEXT, client_ip TEXT, request_id TEXT)")
    conn.execute("CREATE TABLE scan_pending_confirm (id INTEGER PRIMARY KEY AUTOINCREMENT, token TEXT UNIQUE, branch_code TEXT, item_code TEXT, scan_type TEXT, reason TEXT DEFAULT 'dup', created_at TEXT DEFAULT CURRENT_TIMESTAMP)")
    conn.execute("CREATE TABLE scan_view_log (id INTEGER PRIMARY KEY AUTOINCREMENT, viewed_at TEXT, request_id TEXT, branch_code TEXT, item_code TEXT, scan_type TEXT, client_ip TEXT, user_agent TEXT, headers_json TEXT, outcome TEXT, scan_cid TEXT)")
    conn.execute("INSERT INTO items (branch_code, branch_name, item_name, item_code) VALUES ('김해점', '김해점', '테스트수의', 'TEST01-000001')")
    conn.execute("INSERT INTO inventory (branch_code, item_name, item_code, quantity, last_updated) VALUES ('김해점', '테스트수의', 'TEST01-000001', 10, '2026-12-18T00:00:00')")
    conn.commit()
    conn.close()


class ScanGhostGuardTest(unittest.TestCase):
    def setUp(self):
        fd, self.db_path = tempfile.mkstemp(suffix=".db")
        os.close(fd)
        _make_scan_db(self.db_path)

        def connect():
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            return conn

        self._connect = connect
        self.patcher = mock.patch.object(main, "get_conn", side_effect=connect)
        self.patcher.start()
        self.addCleanup(self.patcher.stop)
        self.addCleanup(self._cleanup_db)
        from fastapi.testclient import TestClient
        self.client = TestClient(main.app)

    def _cleanup_db(self):
        try:
            os.unlink(self.db_path)
        except OSError:
            pass

    def _scan(self):
        return self.client.get(
            "/scan?branch_code=김해점&item_code=TEST01-000001&scan_type=OUT",
            follow_redirects=False,
        )

    def _token_from_redirect(self, resp):
        loc = resp.headers.get("location", "")
        assert loc.startswith("/scan/dup?token="), loc
        return loc.split("token=")[1].split("&")[0]

    def _confirm(self, token, auto="1"):
        return self.client.post(
            "/scan/confirm",
            data={"token": token, "auto": auto},
            follow_redirects=False,
        )

    def _full_scan(self, auto="1"):
        """새 2단계 플로우 전체 — GET /scan(토큰 발급) → POST /scan/confirm(실제 반영)."""
        resp = self._scan()
        token = self._token_from_redirect(resp)
        return self._confirm(token, auto)

    def _query(self, sql, params=()):
        conn = self._connect()
        rows = conn.execute(sql, params).fetchall()
        conn.close()
        return rows


    def test_scan_get_rate_limit_blocks_repeat_token_minting(self):
        """같은 IP의 과도한 GET /scan은 토큰 발급 전에 429로 제한한다."""
        with mock.patch.object(main, "SCAN_GET_RATE_LIMIT_PER_IP", 2),              mock.patch.object(main, "_scan_night_gate_active", return_value=False):
            first = self._scan()
            second = self._scan()
            third = self._scan()
        self.assertEqual(first.status_code, 302)
        self.assertEqual(second.status_code, 302)
        self.assertEqual(third.status_code, 429)
        self.assertEqual(len(self._query("SELECT * FROM scan_pending_confirm")), 2)
        outcomes = [r["outcome"] for r in self._query("SELECT outcome FROM scan_view_log ORDER BY id")]
        self.assertEqual(outcomes[-1], "RATE_LIMIT")

    def test_normal_scan_get_is_harmless(self):
        """GET /scan은 재고를 바꾸지 않고 확인 토큰만 발급한다 — 미리보기/탭 복원 무해화의 핵심."""
        with mock.patch.object(main, "_scan_night_gate_active", return_value=False):
            resp = self._scan()
        self.assertEqual(resp.status_code, 302)
        self.assertTrue(resp.headers.get("location", "").startswith("/scan/dup?token="), resp.headers.get("location"))
        qty = self._query("SELECT quantity FROM inventory WHERE branch_code='김해점' AND item_code='TEST01-000001'")[0]["quantity"]
        self.assertEqual(qty, 10)  # 불변
        self.assertEqual(len(self._query("SELECT * FROM scan_log WHERE branch_code='김해점'")), 0)
        pendings = self._query("SELECT * FROM scan_pending_confirm")
        self.assertEqual(len(pendings), 1)
        self.assertEqual(pendings[0]["reason"], "apply")

    def test_full_scan_flow_applies_once(self):
        """전체 플로우 — GET(토큰) → POST confirm → done 리다이렉트 + 재고 1 감소."""
        with mock.patch.object(main, "_scan_night_gate_active", return_value=False):
            resp = self._full_scan()
        self.assertEqual(resp.status_code, 302)
        self.assertTrue(resp.headers.get("location", "").startswith("/scan/done?rid="), resp.headers.get("location"))
        qty = self._query("SELECT quantity FROM inventory WHERE branch_code='김해점' AND item_code='TEST01-000001'")[0]["quantity"]
        self.assertEqual(qty, 9)
        self.assertEqual(len(self._query("SELECT * FROM scan_log WHERE branch_code='김해점'")), 1)

    def test_confirm_token_is_one_time(self):
        """토큰 재사용/이중 제출 — 두 번째 confirm은 반영하지 않는다."""
        with mock.patch.object(main, "_scan_night_gate_active", return_value=False):
            resp = self._scan()
            token = self._token_from_redirect(resp)
            first = self._confirm(token)
            self.assertTrue(first.headers.get("location", "").startswith("/scan/done?rid="))
            second = self._confirm(token)
        self.assertNotIn("/scan/done", second.headers.get("location", "") or second.text)
        self.assertIn("만료된 요청", second.text)
        self.assertEqual(len(self._query("SELECT * FROM scan_log WHERE branch_code='김해점'")), 1)

    def test_prefetch_rejected_without_side_effects(self):
        """Sec-Purpose prefetch 요청 — 503, 토큰 발급도 재고 변경도 없다."""
        with mock.patch.object(main, "_scan_night_gate_active", return_value=False):
            resp = self.client.get(
                "/scan?branch_code=김해점&item_code=TEST01-000001&scan_type=OUT",
                headers={"Sec-Purpose": "prefetch;prerender"},
                follow_redirects=False,
            )
        self.assertEqual(resp.status_code, 503)
        self.assertEqual(len(self._query("SELECT * FROM scan_pending_confirm")), 0)
        self.assertEqual(len(self._query("SELECT * FROM scan_log WHERE branch_code='김해점'")), 0)

    def test_confirm_auto_skips_when_raced(self):
        """토큰 발급 후 다른 스캔이 먼저 반영되면 auto confirm은 반영하지 않는다(레이스 유령 차단)."""
        with mock.patch.object(main, "_scan_night_gate_active", return_value=False):
            resp = self._scan()
            token = self._token_from_redirect(resp)
            conn = self._connect()
            conn.execute(
                "INSERT INTO scan_log (branch_code, branch_name, item_name, item_code, scan_type, result_quantity, scanned_at, request_id) VALUES (?, ?, ?, ?, 'OUT', 9, ?, ?)",
                ("김해점", "김해점", "테스트수의", "TEST01-000001", datetime.now().isoformat(), "e" * 32),
            )
            conn.commit()
            conn.close()
            resp2 = self._confirm(token, auto="1")
        self.assertIn("이미 반영된 스캔", resp2.text)
        self.assertEqual(len(self._query("SELECT * FROM scan_log WHERE branch_code='김해점'")), 1)
        qty = self._query("SELECT quantity FROM inventory WHERE branch_code='김해점'")[0]["quantity"]
        self.assertEqual(qty, 10)

    def test_confirm_manual_applies_despite_race(self):
        """사람이 직접 확인(auto=0)하면 중복이어도 반영 — 기존 확인 플로우와 동일."""
        with mock.patch.object(main, "_scan_night_gate_active", return_value=False):
            resp = self._scan()
            token = self._token_from_redirect(resp)
            conn = self._connect()
            conn.execute(
                "INSERT INTO scan_log (branch_code, branch_name, item_name, item_code, scan_type, result_quantity, scanned_at, request_id) VALUES (?, ?, ?, ?, 'OUT', 9, ?, ?)",
                ("김해점", "김해점", "테스트수의", "TEST01-000001", datetime.now().isoformat(), "f" * 32),
            )
            conn.commit()
            conn.close()
            resp2 = self._confirm(token, auto="0")
        self.assertTrue(resp2.headers.get("location", "").startswith("/scan/done?rid="), resp2.headers.get("location"))
        self.assertEqual(len(self._query("SELECT * FROM scan_log WHERE branch_code='김해점'")), 2)

    def test_confirm_auto_reprompts_at_night(self):
        """낮에 발급된 토큰이 심야에 실행되면 수동 확인으로 전환하고 토큰은 살아 있다."""
        with mock.patch.object(main, "_scan_night_gate_active", return_value=False):
            resp = self._scan()
            token = self._token_from_redirect(resp)
        with mock.patch.object(main, "_scan_night_gate_active", return_value=True):
            resp2 = self._confirm(token, auto="1")
        loc = resp2.headers.get("location", "")
        self.assertIn("/scan/dup?token=", loc)
        self.assertIn("manual=night", loc)
        self.assertEqual(len(self._query("SELECT * FROM scan_pending_confirm")), 1)
        self.assertEqual(len(self._query("SELECT * FROM scan_log WHERE branch_code='김해점'")), 0)

    def test_dup_within_minute_prompts_without_apply(self):
        # 30초 전 같은 품목 OUT 스캔이 이미 있으면 중복 확인으로만 넘기고 반영하지 않는다
        recent = (datetime.now() - timedelta(seconds=30)).isoformat()
        conn = self._connect()
        conn.execute(
            "INSERT INTO scan_log (branch_code, branch_name, item_name, item_code, scan_type, result_quantity, scanned_at, request_id) VALUES (?, ?, ?, ?, 'OUT', 10, ?, ?)",
            ("김해점", "김해점", "테스트수의", "TEST01-000001", recent, "a" * 32),
        )
        conn.commit()
        conn.close()

        with mock.patch.object(main, "_scan_night_gate_active", return_value=False):
            resp = self._scan()
        self.assertEqual(resp.status_code, 302)
        self.assertTrue(resp.headers.get("location", "").startswith("/scan/dup?token="), resp.headers.get("location"))
        # 재고 불변, scan_log 추가 없음
        qty = self._query("SELECT quantity FROM inventory WHERE branch_code='김해점'")[0]["quantity"]
        self.assertEqual(qty, 10)
        self.assertEqual(len(self._query("SELECT * FROM scan_log WHERE branch_code='김해점'")), 1)
        pendings = self._query("SELECT * FROM scan_pending_confirm")
        self.assertEqual(len(pendings), 1)
        self.assertEqual(pendings[0]["reason"], "dup")

    def test_old_scan_is_not_dup(self):
        # 5분 전 스캔은 1분 중복창 밖 — 정상 반영되어야 한다
        old = (datetime.now() - timedelta(minutes=5)).isoformat()
        conn = self._connect()
        conn.execute(
            "INSERT INTO scan_log (branch_code, branch_name, item_name, item_code, scan_type, result_quantity, scanned_at, request_id) VALUES (?, ?, ?, ?, 'OUT', 10, ?, ?)",
            ("김해점", "김해점", "테스트수의", "TEST01-000001", old, "b" * 32),
        )
        conn.commit()
        conn.close()

        with mock.patch.object(main, "_scan_night_gate_active", return_value=False):
            resp = self._full_scan()
        self.assertTrue(resp.headers.get("location", "").startswith("/scan/done?rid="), resp.headers.get("location"))
        self.assertEqual(len(self._query("SELECT * FROM scan_log WHERE branch_code='김해점'")), 2)

    def test_night_gate_prompts_without_apply(self):
        with mock.patch.object(main, "_scan_night_gate_active", return_value=True):
            resp = self._scan()
        self.assertEqual(resp.status_code, 302)
        self.assertTrue(resp.headers.get("location", "").startswith("/scan/dup?token="), resp.headers.get("location"))
        # 유령 스캔 차단의 핵심: 아무것도 반영되지 않는다
        qty = self._query("SELECT quantity FROM inventory WHERE branch_code='김해점'")[0]["quantity"]
        self.assertEqual(qty, 10)
        self.assertEqual(len(self._query("SELECT * FROM scan_log WHERE branch_code='김해점'")), 0)
        pendings = self._query("SELECT * FROM scan_pending_confirm")
        self.assertEqual(len(pendings), 1)
        self.assertEqual(pendings[0]["reason"], "night")

    def test_night_gate_window(self):
        # KST 00~05시는 게이트 활성, 06시/23시는 비활성
        for hour, expected in ((0, True), (3, True), (5, True), (6, False), (23, False), (12, False)):
            fake = datetime(2026, 12, 18, hour, 30, tzinfo=timezone(timedelta(hours=9)))
            with mock.patch.object(main, "_kst_now", return_value=fake):
                self.assertEqual(main._scan_night_gate_active(), expected, f"hour={hour}")


    # ---- 연속 스캔 속도 제한 (2026-12-18) ----
    # 유령 실측 근거: 김해점 05:56 서로 다른 4개 품목이 1초 간격 연속 OUT — 사람은 물리적으로 불가능.

    def _insert_other_item(self):
        conn = self._connect()
        conn.execute("INSERT INTO items (branch_code, branch_name, item_name, item_code) VALUES ('김해점', '김해점', '다른수의', 'TEST01-000002')")
        conn.execute("INSERT INTO inventory (branch_code, item_name, item_code, quantity, last_updated) VALUES ('김해점', '다른수의', 'TEST01-000002', 5, '2026-12-18T00:00:00')")
        conn.commit()
        conn.close()

    def _insert_scan_log_row(self, item_code, seconds_ago, client_ip="testclient"):
        conn = self._connect()
        conn.execute(
            "INSERT INTO scan_log (branch_code, branch_name, item_name, item_code, scan_type, result_quantity, scanned_at, client_ip, request_id) VALUES (?, ?, ?, ?, 'OUT', 9, ?, ?, ?)",
            ("김해점", "김해점", "수의", item_code, (datetime.now() - timedelta(seconds=seconds_ago)).isoformat(), client_ip, "g" * 32),
        )
        conn.commit()
        conn.close()

    def test_speed_burst_prompts_without_apply(self):
        """다른 품목이 1초 전 같은 IP에서 반영됐으면 속도 확인으로만 넘기고 반영하지 않는다."""
        self._insert_other_item()
        self._insert_scan_log_row("TEST01-000002", seconds_ago=1)
        with mock.patch.object(main, "_scan_night_gate_active", return_value=False):
            resp = self._scan()
        self.assertEqual(resp.status_code, 302)
        self.assertTrue(resp.headers.get("location", "").startswith("/scan/dup?token="), resp.headers.get("location"))
        pendings = self._query("SELECT * FROM scan_pending_confirm")
        self.assertEqual(len(pendings), 1)
        self.assertEqual(pendings[0]["reason"], "speed")
        self.assertEqual(len(self._query("SELECT * FROM scan_log WHERE item_code='TEST01-000001'")), 0)

    def test_normal_pace_is_not_speed(self):
        """다른 품목이라도 5초 전이면 정상 반영 — 속도 제한은 정상 작업 속도를 막지 않는다."""
        self._insert_other_item()
        self._insert_scan_log_row("TEST01-000002", seconds_ago=5)
        with mock.patch.object(main, "_scan_night_gate_active", return_value=False):
            resp = self._scan()
            token = self._token_from_redirect(resp)
        pendings = self._query("SELECT * FROM scan_pending_confirm")
        self.assertEqual(pendings[0]["reason"], "apply")

    def test_same_item_rapid_is_dup_not_speed(self):
        """같은 품목 빠른 연속은 속도가 아니라 중복 사유가 우선 — 문구가 정확해야 운영자가 판단 가능."""
        self._insert_scan_log_row("TEST01-000001", seconds_ago=1)
        with mock.patch.object(main, "_scan_night_gate_active", return_value=False):
            resp = self._scan()
        pendings = self._query("SELECT * FROM scan_pending_confirm")
        self.assertEqual(pendings[0]["reason"], "dup")

    def test_speed_not_triggered_by_other_ip(self):
        """다른 IP의 빠른 스캔은 속도 제한에 걸리지 않는다 — 같은 매장 여러 직원 폰 오탐 방지."""
        self._insert_other_item()
        self._insert_scan_log_row("TEST01-000002", seconds_ago=1, client_ip="1.2.3.4")
        with mock.patch.object(main, "_scan_night_gate_active", return_value=False):
            resp = self._scan()
        pendings = self._query("SELECT * FROM scan_pending_confirm")
        self.assertEqual(pendings[0]["reason"], "apply")

    def test_confirm_auto_skips_speed_race(self):
        """토큰 발급 후 다른 품목이 먼저 반영되면 auto confirm은 반영하지 않는다(버스트 유령 차단)."""
        self._insert_other_item()
        with mock.patch.object(main, "_scan_night_gate_active", return_value=False):
            resp = self._scan()
            token = self._token_from_redirect(resp)
            self._insert_scan_log_row("TEST01-000002", seconds_ago=0)
            resp2 = self._confirm(token, auto="1")
        self.assertIn("연속 스캔 건너뜀", resp2.text)
        self.assertEqual(len(self._query("SELECT * FROM scan_log WHERE item_code='TEST01-000001'")), 0)
        # 토큰은 소진 — 재시도 루프 방지
        self.assertEqual(len(self._query("SELECT * FROM scan_pending_confirm")), 0)

    def test_confirm_manual_speed_applies(self):
        """사람이 직접 확인(auto=0)하면 속도 사유여도 반영 — 빠른 정상 작업은 계속 가능."""
        self._insert_other_item()
        self._insert_scan_log_row("TEST01-000002", seconds_ago=1)
        with mock.patch.object(main, "_scan_night_gate_active", return_value=False):
            resp = self._scan()
            token = self._token_from_redirect(resp)
            resp2 = self._confirm(token, auto="0")
        self.assertTrue(resp2.headers.get("location", "").startswith("/scan/done?rid="), resp2.headers.get("location"))
        self.assertEqual(len(self._query("SELECT * FROM scan_log WHERE item_code='TEST01-000001'")), 1)


class ScanDupPageTest(unittest.TestCase):
    """확인 화면(/scan/dup)의 사유별 문구 분기 — 토큰을 직접 심고 화면을 열어 검증."""

    def setUp(self):
        fd, self.db_path = tempfile.mkstemp(suffix=".db")
        os.close(fd)
        _make_scan_db(self.db_path)

        def connect():
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            return conn

        self._connect = connect
        self.patcher = mock.patch.object(main, "get_conn", side_effect=connect)
        self.patcher.start()
        self.addCleanup(self.patcher.stop)
        self.addCleanup(self._cleanup_db)
        from fastapi.testclient import TestClient
        self.client = TestClient(main.app)

    def _cleanup_db(self):
        try:
            os.unlink(self.db_path)
        except OSError:
            pass

    def _make_token(self, reason):
        token = "c" * 32
        conn = self._connect()
        conn.execute(
            "INSERT INTO scan_pending_confirm (token, branch_code, item_code, scan_type, reason, created_at) VALUES (?, ?, ?, ?, ?, ?)",
            (token, "김해점", "TEST01-000001", "OUT", reason, datetime.now().isoformat()),
        )
        conn.commit()
        conn.close()
        return token

    def test_dup_reason_shows_duplicate_wording(self):
        token = self._make_token("dup")
        resp = self.client.get(f"/scan/dup?token={token}")
        self.assertEqual(resp.status_code, 200)
        self.assertIn("중복 제출 의심", resp.text)
        self.assertIn("1분 이내 같은 상품을", resp.text)

    def test_night_reason_shows_night_wording(self):
        token = self._make_token("night")
        resp = self.client.get(f"/scan/dup?token={token}")
        self.assertEqual(resp.status_code, 200)
        self.assertIn("심야 시간 스캔 확인", resp.text)
        self.assertIn("심야 시간대", resp.text)
        self.assertNotIn("1분 이내 같은 상품을", resp.text)

    def test_expired_token_rejected(self):
        token = "d" * 32
        conn = self._connect()
        conn.execute(
            "INSERT INTO scan_pending_confirm (token, branch_code, item_code, scan_type, reason, created_at) VALUES (?, ?, ?, ?, ?, ?)",
            (token, "김해점", "TEST01-000001", "OUT", "night", (datetime.now() - timedelta(minutes=11)).isoformat()),
        )
        conn.commit()
        conn.close()
        resp = self.client.get(f"/scan/dup?token={token}")
        self.assertEqual(resp.status_code, 400)
        self.assertIn("만료된 요청", resp.text)



    def test_speed_reason_shows_speed_wording(self):
        """속도 사유 확인 화면은 연속 스캔 문구를 보여준다."""
        conn = self._connect()
        conn.execute(
            "INSERT INTO scan_pending_confirm (token, branch_code, item_code, scan_type, reason, created_at) VALUES (?, ?, ?, ?, ?, ?)",
            ("s" * 32, "김해점", "TEST01-000001", "OUT", "speed", datetime.now().isoformat()),
        )
        conn.commit()
        conn.close()
        resp = self.client.get("/scan/dup?token=" + "s" * 32)
        self.assertIn("연속 스캔 확인", resp.text)


if __name__ == "__main__":
    unittest.main()
