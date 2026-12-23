import os
import sqlite3
import tempfile
import unittest
from unittest import mock

os.environ.setdefault("PII_HMAC_KEY", "test-pii-key")
os.environ.setdefault("DEVICE_AUTH_SECRET", "test-device-key")

import main
from pii import customer_hmac, payment_row_customer_key, sanitize_payment_row


class PiiHashingTest(unittest.TestCase):
    def test_payment_save_hashes_customer_name(self):
        fd, db_path = tempfile.mkstemp(suffix=".db")
        os.close(fd)
        try:
            setup = sqlite3.connect(db_path)
            setup.execute(
                "CREATE TABLE payment_records (id INTEGER PRIMARY KEY AUTOINCREMENT, pay_date TEXT, snapshot_slot TEXT, "
                "pay_datetime TEXT, branch_name TEXT, customer_name TEXT, customer_name_hash TEXT, pay_type TEXT, "
                "approve_amount INTEGER, card_company_raw TEXT, card_company TEXT, approval_no TEXT, card_no_masked TEXT, "
                "pay_status TEXT, receipt_no TEXT, created_at TEXT)")
            setup.execute(
                "CREATE TABLE payment_slot_state (pay_date TEXT, snapshot_slot TEXT, payload_hash TEXT, rows_count INTEGER, applied_at TEXT)")
            setup.commit()
            setup.close()

            def connect():
                conn = sqlite3.connect(db_path)
                conn.row_factory = sqlite3.Row
                return conn

            row = ("2026-12-15", "2026-12-15 12:00", "테스트지점", "김철수", "카드", 10000,
                   "KB", "KB국민카드", "A1", "1234", "정상", "R1")
            with mock.patch.object(main, "get_conn", side_effect=connect):
                self.assertEqual(main._save_payment_rows([row], "2026-12-15", "L", "2026-12-15T13:00:00"), "applied")

            conn = connect()
            saved = conn.execute("SELECT customer_name, customer_name_hash FROM payment_records").fetchone()
            conn.close()
            self.assertEqual(saved["customer_name"], "")
            self.assertEqual(saved["customer_name_hash"], customer_hmac("김철수"))
        finally:
            os.unlink(db_path)

    def test_plaintext_and_hashed_rows_compare_equal(self):
        before = {"pay_datetime": "2026-12-15 10:00", "customer_name": "김철수", "pay_type": "카드",
                  "approve_amount": 10000, "card_company": "KB국민카드", "approval_no": "A1",
                  "card_no_masked": "1234", "pay_status": "정상", "receipt_no": ""}
        after = sanitize_payment_row(before)
        self.assertEqual(after["customer_name"], "")
        self.assertEqual(payment_row_customer_key(before), payment_row_customer_key(after))
        self.assertEqual(main._closing_payment_diff_rows([before], [after]), [])


class DeviceAuthTest(unittest.TestCase):
    def test_registration_code_and_device_lifecycle(self):
        import db
        from auth.device import (init_device_auth_db, create_registration_code, verify_registration_code,
                                 create_trusted_device, get_device_by_token, revoke_device)

        fd, db_path = tempfile.mkstemp(suffix=".db")
        os.close(fd)
        old_pg = db.USE_POSTGRES
        old_url = db.DATABASE_URL
        try:
            db.USE_POSTGRES = False
            db.DATABASE_URL = None
            with mock.patch.dict(os.environ, {"QR_DB_PATH": db_path}, clear=False):
                conn = sqlite3.connect(db_path)
                conn.execute("CREATE TABLE sessions (session_token TEXT PRIMARY KEY, login_id TEXT, role TEXT, branch_code TEXT, expires_at TEXT, branch_type TEXT)")
                conn.execute("CREATE TABLE login_history (id INTEGER PRIMARY KEY AUTOINCREMENT, login_id TEXT, role TEXT, branch_code TEXT, device_info TEXT, client_ip TEXT, logged_in_at TEXT)")
                conn.commit()
                conn.close()

                init_device_auth_db()
                code = create_registration_code("admin_hq", "tester")
                self.assertFalse(verify_registration_code("admin_hq", "000000", "127.0.0.1"))
                self.assertTrue(verify_registration_code("admin_hq", code, "127.0.0.1"))
                # 초기 세팅 운영 방침(2026-12-23): 유효기간 내 같은 계정 여러 기기에 재사용 허용
                self.assertTrue(verify_registration_code("admin_hq", code, "127.0.0.1"))

                token, device_id = create_trusted_device("admin_hq", "master", "", "테스트 기기", "ua", "127.0.0.1")
                self.assertIsNotNone(get_device_by_token(token, "admin_hq"))
                self.assertIsNone(get_device_by_token(token, "other"))
                revoke_device(device_id, "tester")
                self.assertIsNone(get_device_by_token(token, "admin_hq"))
        finally:
            db.USE_POSTGRES = old_pg
            db.DATABASE_URL = old_url
            os.unlink(db_path)

    def test_device_user_name_counts_and_auto_login_history(self):
        import db
        from auth.device import (init_device_auth_db, create_trusted_device, get_device_by_token,
                                 device_counts_by_login)

        fd, db_path = tempfile.mkstemp(suffix=".db")
        os.close(fd)
        old_pg = db.USE_POSTGRES
        old_url = db.DATABASE_URL
        try:
            db.USE_POSTGRES = False
            db.DATABASE_URL = None
            with mock.patch.dict(os.environ, {"QR_DB_PATH": db_path}, clear=False):
                conn = sqlite3.connect(db_path)
                conn.execute("CREATE TABLE accounts (id INTEGER PRIMARY KEY AUTOINCREMENT, login_id TEXT UNIQUE, password TEXT, role TEXT, branch_code TEXT, branch_name TEXT, branch_type TEXT)")
                conn.execute("INSERT INTO accounts (login_id, password, role, branch_code, branch_name, branch_type) VALUES ('admin_hq', 'x', 'master', NULL, NULL, NULL)")
                conn.execute("CREATE TABLE sessions (session_token TEXT PRIMARY KEY, login_id TEXT, role TEXT, branch_code TEXT, expires_at TEXT, branch_type TEXT)")
                conn.execute("CREATE TABLE login_history (id INTEGER PRIMARY KEY AUTOINCREMENT, login_id TEXT, role TEXT, branch_code TEXT, device_info TEXT, client_ip TEXT, logged_in_at TEXT)")
                conn.commit()
                conn.close()

                init_device_auth_db()
                token, device_id = create_trusted_device(
                    "admin_hq", "master", "", "테스트 기기", "ua", "127.0.0.1", "김철수 아이폰"
                )
                dev = get_device_by_token(token)
                self.assertEqual(dev["device_user_name"], "김철수 아이폰")
                counts = device_counts_by_login()
                self.assertEqual(counts["admin_hq"]["active"], 1)
                self.assertEqual(counts["admin_hq"]["total"], 1)

                auto_token = main._create_device_auto_session(dev, "127.0.0.1", "auto-test-agent")
                self.assertTrue(auto_token)

                conn = sqlite3.connect(db_path)
                conn.row_factory = sqlite3.Row
                hist = conn.execute("SELECT * FROM login_history ORDER BY id DESC LIMIT 1").fetchone()
                sess = conn.execute("SELECT * FROM sessions WHERE session_token=?", (auto_token,)).fetchone()
                conn.close()
                self.assertEqual(hist["auth_method"], "device-auto")
                self.assertEqual(hist["device_user_name"], "김철수 아이폰")
                self.assertEqual(hist["device_id"], device_id)
                self.assertIsNotNone(sess)
        finally:
            db.USE_POSTGRES = old_pg
            db.DATABASE_URL = old_url
            os.unlink(db_path)

    def test_device_verify_then_trusted_device_auto_login_flow(self):
        import db
        from fastapi.testclient import TestClient
        from auth.device import (init_device_auth_db, create_registration_code, create_pending_login,
                                 DEVICE_COOKIE_NAME)

        fd, db_path = tempfile.mkstemp(suffix=".db")
        os.close(fd)
        old_pg = db.USE_POSTGRES
        old_url = db.DATABASE_URL
        try:
            db.USE_POSTGRES = False
            db.DATABASE_URL = None
            with mock.patch.dict(os.environ, {"QR_DB_PATH": db_path}, clear=False):
                conn = sqlite3.connect(db_path)
                conn.execute("CREATE TABLE accounts (id INTEGER PRIMARY KEY AUTOINCREMENT, login_id TEXT UNIQUE, password TEXT, role TEXT, branch_code TEXT, branch_name TEXT, branch_type TEXT)")
                conn.execute("INSERT INTO accounts (login_id, password, role, branch_code, branch_name, branch_type) VALUES ('admin_hq', 'x', 'master', NULL, NULL, NULL)")
                conn.execute("CREATE TABLE sessions (session_token TEXT PRIMARY KEY, login_id TEXT, role TEXT, branch_code TEXT, expires_at TEXT, branch_type TEXT)")
                conn.execute("CREATE TABLE login_history (id INTEGER PRIMARY KEY AUTOINCREMENT, login_id TEXT, role TEXT, branch_code TEXT, device_info TEXT, client_ip TEXT, logged_in_at TEXT)")
                conn.commit()
                conn.close()

                init_device_auth_db()
                code = create_registration_code("admin_hq", "tester")
                pending = create_pending_login("admin_hq", "master", "", "", "127.0.0.1", "test-agent")

                client = TestClient(main.app, base_url="https://testserver")
                page = client.get("/device-verify", params={"pending": pending})
                self.assertEqual(page.status_code, 200)
                self.assertIn("기기 구분", page.text)
                self.assertIn("지점 PC 1", page.text)
                self.assertIn("기기 사용자명", page.text)

                missing_name = client.post("/device-verify", data={
                    "pending": pending,
                    "code": code,
                    "device_kind": "personal",
                    "device_user_name": "",
                }, follow_redirects=False)
                self.assertEqual(missing_name.status_code, 400)

                resp = client.post("/device-verify", data={
                    "pending": pending,
                    "code": code,
                    "device_kind": "personal",
                    "device_user_name": "김철수 아이폰",
                }, follow_redirects=False)
                self.assertEqual(resp.status_code, 303)
                device_cookie = resp.cookies.get(DEVICE_COOKIE_NAME)
                self.assertTrue(device_cookie)

                client2 = TestClient(main.app, base_url="https://testserver")
                client2.cookies.set(DEVICE_COOKIE_NAME, device_cookie)
                resp2 = client2.get("/login", follow_redirects=False)
                self.assertEqual(resp2.status_code, 303)
                self.assertEqual(resp2.headers.get("location"), "/")
                self.assertTrue(resp2.cookies.get("session_token"))

                conn = sqlite3.connect(db_path)
                conn.row_factory = sqlite3.Row
                hist = conn.execute("SELECT * FROM login_history ORDER BY id DESC LIMIT 1").fetchone()
                device = conn.execute("SELECT * FROM trusted_devices ORDER BY id DESC LIMIT 1").fetchone()
                conn.close()
                self.assertEqual(device["device_user_name"], "김철수 아이폰")
                self.assertEqual(device["device_branch_code"], "HQ")
                self.assertEqual(device["device_branch_name"], "본사/본부")
                self.assertEqual(device["device_kind"], "personal")
                self.assertEqual(hist["auth_method"], "device-auto")
                self.assertEqual(hist["device_user_name"], "김철수 아이폰")
                self.assertEqual(hist["device_branch_name"], "본사/본부")
                self.assertEqual(hist["device_kind"], "personal")

                shared_code = create_registration_code("admin_hq", "tester")
                shared_pending = create_pending_login("admin_hq", "master", "", "", "127.0.0.1", "test-agent")
                shared_resp = client.post("/device-verify", data={
                    "pending": shared_pending,
                    "code": shared_code,
                    "device_kind": "shared",
                    "device_user_name": "",
                    "shared_pc_no": "1",
                }, follow_redirects=False)
                self.assertEqual(shared_resp.status_code, 303)
                conn = sqlite3.connect(db_path)
                conn.row_factory = sqlite3.Row
                shared_device = conn.execute("SELECT * FROM trusted_devices ORDER BY id DESC LIMIT 1").fetchone()
                conn.close()
                self.assertEqual(shared_device["device_kind"], "shared")
                self.assertEqual(shared_device["device_user_name"], "지점 PC 1")
                self.assertEqual(shared_device["device_name"], "지점 PC 1")
                self.assertEqual(main._device_actor_label(shared_device["device_user_name"], shared_device["device_kind"], shared_device["device_branch_name"]), "[공용] 지점 PC 1")
                client.close()
                client2.close()
        finally:
            db.USE_POSTGRES = old_pg
            db.DATABASE_URL = old_url
            import gc
            gc.collect()
            os.unlink(db_path)

    def test_branch_login_requires_device_registration(self):
        """전 계정 기기등록 강제(2026-12-23) — 지점 계정도 등록기기 없이는 비밀번호만으로 세션을 받지 못한다."""
        import db
        from fastapi.testclient import TestClient
        from auth.device import init_device_auth_db, create_registration_code, DEVICE_COOKIE_NAME

        fd, db_path = tempfile.mkstemp(suffix=".db")
        os.close(fd)
        old_pg = db.USE_POSTGRES
        old_url = db.DATABASE_URL
        try:
            db.USE_POSTGRES = False
            db.DATABASE_URL = None
            with mock.patch.dict(os.environ, {"QR_DB_PATH": db_path}, clear=False):
                from auth.login import init_auth_db
                init_auth_db()
                init_device_auth_db()
                conn = sqlite3.connect(db_path)
                conn.execute("CREATE TABLE IF NOT EXISTS login_history (id INTEGER PRIMARY KEY AUTOINCREMENT, login_id TEXT, role TEXT, branch_code TEXT, device_info TEXT, client_ip TEXT, logged_in_at TEXT, device_id INTEGER, auth_method TEXT, device_user_name TEXT, device_branch_code TEXT, device_branch_name TEXT, device_kind TEXT)")
                conn.execute("INSERT OR REPLACE INTO accounts (login_id, password, role, branch_code, branch_name, branch_type) VALUES ('김해점', 'pw', 'branch', 'GH', '김해점', 'branch')")
                conn.commit()
                conn.close()

                client = TestClient(main.app, base_url="https://testserver")

                # IP 제한은 별도 테스트(test_autologin_hardening)가 담당 — 여기서는 기기 강제만 본다
                import auth.login as auth_login
                ip_patch = mock.patch.object(auth_login, "branch_ip_blocked", return_value=False)
                ip_patch.start()
                self.addCleanup(ip_patch.stop)

                # 기기 미등록 — 비밀번호가 맞아도 device-verify로만 간다 (세션 쿠키 없음)
                resp = client.post("/login", data={"login_id": "김해점", "password": "pw"}, follow_redirects=False)
                self.assertEqual(resp.status_code, 303)
                self.assertTrue((resp.headers.get("location") or "").startswith("/device-verify"))
                self.assertFalse(resp.cookies.get("session_token"))

                # 등록 기기 쿠키가 있으면 정상 로그인 — 세션 발급
                from auth.device import create_pending_login
                pending = create_pending_login("김해점", "branch", "GH", "branch", "127.0.0.1", "test-agent")
                code = create_registration_code("김해점", "tester")
                enr = client.post("/device-verify", data={
                    "pending": pending, "code": code,
                    "device_kind": "shared", "device_user_name": "", "shared_pc_no": "1",
                }, follow_redirects=False)
                self.assertEqual(enr.status_code, 303)
                device_cookie = enr.cookies.get(DEVICE_COOKIE_NAME)
                self.assertTrue(device_cookie)
                client.cookies.set(DEVICE_COOKIE_NAME, device_cookie)
                resp2 = client.post("/login", data={"login_id": "김해점", "password": "pw"}, follow_redirects=False)
                self.assertEqual(resp2.status_code, 303)
                self.assertEqual(resp2.headers.get("location"), "/")
                self.assertTrue(resp2.cookies.get("session_token"))
                client.close()
        finally:
            db.USE_POSTGRES = old_pg
            db.DATABASE_URL = old_url
            import gc
            gc.collect()
            os.unlink(db_path)


def _authz_session_patch():
    users = {
        "branch-a": {"role": "branch", "branch_code": "BRA", "branch_type": "branch", "login_id": "branch-a"},
        "master": {"role": "master", "branch_code": None, "branch_type": None, "login_id": "admin_hq"},
        "hq": {"role": "branch", "branch_code": "HQUSER", "branch_type": "hq", "login_id": "hq-user"},
    }
    return mock.patch.object(main, "get_session", side_effect=lambda token: users.get(token))


class QrAuthorizationTest(unittest.TestCase):
    def _session_patch(self):
        return _authz_session_patch()

    def test_qr_download_requires_login_and_branch_scope(self):
        from fastapi.testclient import TestClient

        with self._session_patch(), \
                mock.patch.object(main, "generate_qr_bytes", return_value=b"png") as gen, \
                mock.patch.object(main, "get_conn", side_effect=Exception("no db")):
            client = TestClient(main.app, base_url="https://testserver")
            try:
                anon = client.get("/qr/download/BRA_ITEM_OUT.png")
                self.assertEqual(anon.status_code, 401)

                client.cookies.set("session_token", "branch-a")
                wrong_branch = client.get("/qr/download/BRB_ITEM_OUT.png")
                self.assertEqual(wrong_branch.status_code, 403)
                self.assertEqual(gen.call_count, 0)

                own_branch = client.get("/qr/download/BRA_ITEM_OUT.png")
                self.assertEqual(own_branch.status_code, 200)
                self.assertEqual(own_branch.content, b"png")

                client.cookies.set("session_token", "master")
                master_resp = client.get("/qr/download/BRB_ITEM_OUT.png")
                self.assertEqual(master_resp.status_code, 200)

                client.cookies.set("session_token", "hq")
                hq_resp = client.get("/qr/download/BRB_ITEM_OUT.png")
                self.assertEqual(hq_resp.status_code, 200)
            finally:
                client.close()

    def test_qr_generate_rejects_other_branch(self):
        import asyncio

        with self._session_patch(), \
                mock.patch.object(main, "generate_qr_image", return_value=(None, "BRB_ITEM_OUT.png")) as gen:
            resp = asyncio.run(main.qr_generate(session_token="branch-a", item_key="BRB|상품|ITEM"))
            self.assertEqual(resp.status_code, 403)
            gen.assert_not_called()

    def test_qr_print_rejects_other_branch(self):
        import asyncio

        with self._session_patch(), \
                mock.patch.object(main, "generate_qr_bytes", return_value=b"png") as gen:
            resp = asyncio.run(main.qr_print_page(
                session_token="branch-a", print_items=["BRB|상품|ITEM"],
                scan_type_filter="OUT", cols=4, rows=6
            ))
            self.assertEqual(resp.status_code, 403)
            gen.assert_not_called()


class InventoryAuthorizationTest(unittest.TestCase):
    def _fake_conn(self):
        conn = mock.MagicMock()
        conn.execute.return_value.fetchone.return_value = {"item_name": "상품"}
        return conn

    def test_adjust_post_rejects_other_branch(self):
        import asyncio

        conn = self._fake_conn()
        with _authz_session_patch(), \
                mock.patch.object(main, "adjust_quantity", return_value=5) as adjust, \
                mock.patch.object(main, "get_conn", return_value=conn):
            resp = asyncio.run(main.adjust_post(session_token="branch-a", item_key="BRB|ITEM", delta=5))
            self.assertEqual(resp.status_code, 403)
            adjust.assert_not_called()

    def test_api_qty_rejects_other_branch(self):
        import asyncio
        from fastapi.responses import JSONResponse

        conn = self._fake_conn()
        with _authz_session_patch(), \
                mock.patch.object(main, "get_conn", return_value=conn), \
                mock.patch.object(main, "fetch_raw_inventory", return_value=[]):
            resp = asyncio.run(main.api_qty(branch_code="BRB", item_code="ITEM", session_token="branch-a"))
            self.assertIsInstance(resp, JSONResponse)
            self.assertEqual(resp.status_code, 403)

    def test_purchase_order_preview_rejects_branch_account(self):
        import asyncio

        compute = mock.AsyncMock(return_value={"weekly": [], "monthly": [], "pending_report": [], "excluded_with_sales": []})
        with _authz_session_patch(), \
                mock.patch.object(main, "_compute_purchase_order_candidates", compute), \
                mock.patch.object(main, "render_page", return_value="<html></html>"):
            resp = asyncio.run(main.purchase_order_preview_page(session_token="branch-a"))
            self.assertEqual(resp.status_code, 303)
            compute.assert_not_called()

    def test_purchase_order_preview_allows_hq_with_menu_permission(self):
        import asyncio

        compute = mock.AsyncMock(return_value={"weekly": [], "monthly": [], "pending_report": [], "excluded_with_sales": []})
        with _authz_session_patch(), \
                mock.patch.object(main, "_compute_purchase_order_candidates", compute), \
                mock.patch.object(main, "has_menu_permission", return_value=True), \
                mock.patch.object(main, "render_page", return_value="<html></html>"):
            resp = asyncio.run(main.purchase_order_preview_page(session_token="hq"))
            self.assertEqual(resp.status_code, 200)
            compute.assert_called_once()

    def test_purchase_order_preview_rejects_hq_without_menu_permission(self):
        import asyncio

        compute = mock.AsyncMock(return_value={"weekly": [], "monthly": [], "pending_report": [], "excluded_with_sales": []})
        with _authz_session_patch(), \
                mock.patch.object(main, "_compute_purchase_order_candidates", compute), \
                mock.patch.object(main, "has_menu_permission", return_value=False):
            resp = asyncio.run(main.purchase_order_preview_page(session_token="hq"))
            self.assertEqual(resp.status_code, 303)
            compute.assert_not_called()

    def test_purchase_order_export_rejects_branch_account(self):
        import asyncio

        compute = mock.AsyncMock(return_value={"weekly": [], "monthly": [], "pending_report": [], "excluded_with_sales": []})
        with _authz_session_patch(), \
                mock.patch.object(main, "_compute_purchase_order_candidates", compute), \
                mock.patch.object(main, "render_page", return_value="<html></html>"):
            resp = asyncio.run(main.purchase_order_preview_export(session_token="branch-a"))
            self.assertEqual(resp.status_code, 303)
            compute.assert_not_called()


class QrSigningTest(unittest.TestCase):
    def test_signature_check_generates_and_accepts_signature(self):
        with mock.patch.dict(os.environ, {"QR_SIGNING_SECRET": "test-qr-secret"}, clear=False):
            sig = main._qr_signature("BRANCH", "ITEM", "OUT")
            self.assertEqual(len(sig), 16)
            self.assertEqual(main._qr_sig_check("BRANCH", "ITEM", "OUT", sig), "signed")
            self.assertEqual(main._qr_sig_check("BRANCH", "ITEM", "OUT", sig + "0"), "bad_sig")


if __name__ == "__main__":
    unittest.main()


class _FakeCur:
    def __init__(self, rows):
        self.rows = rows

    def fetchall(self):
        return self.rows

    def fetchone(self):
        return self.rows[0] if self.rows else None


class _FakeConn:
    """쿼리 문자열로 라우팅하는 최소 fake conn — rows_spec은 {쿼리포함문자열: rows}"""

    def __init__(self, rows_spec):
        self.rows_spec = rows_spec

    def execute(self, query, params=None):
        for key in sorted(self.rows_spec, key=len, reverse=True):
            if key in query:
                return _FakeCur(self.rows_spec[key])
        return _FakeCur([])

    def commit(self):
        pass

    def close(self):
        pass


class XssEscapingTest(unittest.TestCase):
    XSS = '\"><script>alert(1)</script>'

    def _user(self, role="master", branch_code="admin_hq"):
        return {"role": role, "branch_code": branch_code, "branch_type": "branch", "login_id": "admin_hq"}

    def test_scan_log_escapes_device_info_and_item_fields(self):
        import asyncio

        rows = [{
            "id": 1, "scanned_at": "2026-12-16T10:00:00", "branch_name": self.XSS, "branch_code": "B1",
            "item_name": self.XSS, "item_code": self.XSS, "scan_type": "OUT", "result_quantity": 3,
            "device_info": self.XSS, "client_ip": self.XSS,
        }]
        conn = _FakeConn({"FROM scan_log": rows})
        with mock.patch.object(main, "get_session", return_value=self._user()), \
                mock.patch.object(main, "get_conn", return_value=conn), \
                mock.patch.object(main, "get_branches", return_value=[]), \
                mock.patch.object(main, "render_page", side_effect=lambda body, user, active: body):
            html = asyncio.run(main.scan_log_page(session_token="x")).body.decode()
        self.assertNotIn("<script>alert(1)</script>", html)
        self.assertIn("&lt;script&gt;", html)

    def test_scan_log_escapes_reflected_search_input(self):
        import asyncio

        conn = _FakeConn({"FROM scan_log": []})
        with mock.patch.object(main, "get_session", return_value=self._user()), \
                mock.patch.object(main, "get_conn", return_value=conn), \
                mock.patch.object(main, "get_branches", return_value=[]), \
                mock.patch.object(main, "render_page", side_effect=lambda body, user, active: body):
            html = asyncio.run(main.scan_log_page(
                session_token="x", search=self.XSS, date_filter="2026-12-16")).body.decode()
        self.assertNotIn('value="' + self.XSS + '"', html)
        self.assertIn("&quot;&gt;&lt;script&gt;", html)

    def test_qna_detail_escapes_post_and_answer(self):
        import asyncio

        post = {"id": 1, "branch_code": "B1", "author": self.XSS, "title": self.XSS,
                "content": self.XSS, "status": "new", "created_at": "2026-12-16", "is_secret": False}
        answer = {"answered_by": "admin", "content": self.XSS, "answered_at": "2026-12-16"}
        conn = _FakeConn({"FROM qna_post": [post], "FROM qna_answer": [answer]})
        with mock.patch.object(main, "get_session", return_value=self._user(role="branch", branch_code="B1")), \
                mock.patch.object(main, "get_conn", return_value=conn), \
                mock.patch.object(main, "render_page", side_effect=lambda body, user, active: body):
            req = mock.MagicMock()
            html = asyncio.run(main.qna_detail_page(1, req, session_token="x")).body.decode()
        self.assertNotIn("<script>alert(1)</script>", html)
        self.assertIn("&lt;script&gt;", html)

    def test_qna_list_escapes_title_author(self):
        import asyncio

        post = {"id": 1, "branch_code": "B1", "author": self.XSS, "title": self.XSS,
                "status": "new", "created_at": "2026-12-16", "is_secret": False}
        conn = _FakeConn({"FROM qna_post": [post]})
        with mock.patch.object(main, "get_session", return_value=self._user(role="branch", branch_code="B1")), \
                mock.patch.object(main, "get_conn", return_value=conn), \
                mock.patch.object(main, "render_page", side_effect=lambda body, user, active: body):
            req = mock.MagicMock()
            html = asyncio.run(main.qna_list_page(req, session_token="x")).body.decode()
        self.assertNotIn("<script>alert(1)</script>", html)
        self.assertIn("&lt;script&gt;", html)

    def test_survey_responses_escape_writer_and_answer_text(self):
        import asyncio

        survey = {"id": 1, "is_anonymous": False, "title": "t"}
        resp = {"id": 5, "survey_id": 1, "branch_code": "B1", "branch_name": self.XSS,
                "writer_name": self.XSS, "status": "completed", "created_at": "2026-12-16", "is_pass": None}
        ans = {"response_id": 5, "question_id": 9, "selected_option": None, "answer_text": self.XSS}
        question = {"id": 9, "question_text": "q", "has_answer_key": False}
        conn = _FakeConn({
            "FROM survey WHERE id": [survey],
            "FROM survey_response WHERE survey_id": [resp],
            "SELECT DISTINCT branch_code, branch_name FROM survey_response": [],
            "FROM survey_target_list": [],
            "SELECT DISTINCT branch_code, writer_name FROM survey_response": [],
            "FROM survey_answer": [ans],
            "FROM survey_question WHERE survey_id": [question],
            "FROM survey_question_option": [],
        })
        with mock.patch.object(main, "get_session", return_value=self._user()), \
                mock.patch.object(main, "get_conn", return_value=conn), \
                mock.patch.object(main, "has_menu_permission", return_value=True), \
                mock.patch.object(main, "render_page", side_effect=lambda body, user, active: body):
            html = asyncio.run(main.master_survey_responses_page(1, session_token="x")).body.decode()
        self.assertNotIn("<script>alert(1)</script>", html)
        self.assertIn("&lt;script&gt;", html)


    def test_webhook_send_log_escapes_message_title(self):
        import asyncio

        rows = [{
            "sent_at": "2026-12-16T10:00:00", "sent_by": self.XSS, "branch_code": "B1",
            "title": self.XSS, "message": self.XSS, "success": True, "detail": "",
        }]
        conn = _FakeConn({"FROM teams_send_log": rows})
        with mock.patch.object(main, "get_session", return_value=self._user()),                 mock.patch.object(main, "get_conn", return_value=conn),                 mock.patch.object(main, "get_branches", return_value=[]),                 mock.patch.object(main, "has_menu_permission", return_value=True),                 mock.patch.object(main, "render_page", side_effect=lambda body, user, active: body):
            html = asyncio.run(main.master_webhook_send_log_page(session_token="x")).body.decode()
        self.assertNotIn("<script>alert(1)</script>", html)
        self.assertIn("&lt;script&gt;", html)

    def test_vendor_eval_escapes_comment(self):
        import asyncio

        ev = {"id": 1, "branch_name": self.XSS, "vendor_name": self.XSS, "eval_month": "2026-12",
              "total_score": 4.0, "evaluated_by": self.XSS, "created_at": "2026-12-16", "branch_code": "B1"}
        ans = {"score": 5, "comment": self.XSS, "label": "품질"}
        conn = _FakeConn({
            "SELECT DISTINCT eval_month as ym": [],
            "FROM vendor_evaluation_v2": [ev],
            "FROM vendor_evaluation_answer": [ans],
        })
        with mock.patch.object(main, "get_session", return_value=self._user()),                 mock.patch.object(main, "get_conn", return_value=conn),                 mock.patch.object(main, "get_branches", return_value=[]),                 mock.patch.object(main, "_vendor_eval_target_vendor_count", return_value=1),                 mock.patch.object(main, "_vendor_eval_completed_target_count", return_value=0),                 mock.patch.object(main, "render_page", side_effect=lambda body, user, active: body):
            html = asyncio.run(main.master_vendor_eval_page(session_token="x")).body.decode()
        self.assertNotIn("<script>alert(1)</script>", html)
        self.assertIn("&lt;script&gt;", html)
