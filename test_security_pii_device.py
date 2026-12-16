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
                self.assertFalse(verify_registration_code("admin_hq", code, "127.0.0.1"))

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
