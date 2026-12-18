"""hq 메뉴 정책 회귀 테스트 (2026-12-18).

배경: master 전용 /master 메뉴는 본사(hq) 계정에 계정별 권한 부여(menu_permission enabled=1
행)가 있을 때만 접근/표시돼야 한다. 이전에는 엔드포인트가 role strict 검사로 hq를 무조건
차단해 권한 부여가 실제로는 작동하지 않았고, 메뉴 카드는 부여되지 않은 항목도 보였다.

검증 범위:
- _master_menu_user: master 항상 허용 / hq 명시적 부여 시만 허용 / 지점 차단
- 엔드포인트: 부여 없는 hq는 리다이렉트, 부여된 hq는 가드 통과
- 권한 편집 UI 표시: master 전용 메뉴는 행 없으면 enabled=False (대량 부여 방지)
"""
import os
import sqlite3
import tempfile
import unittest
from unittest import mock

os.environ.setdefault("PII_HMAC_KEY", "test-pii-key")
os.environ.setdefault("DEVICE_AUTH_SECRET", "test-device-key")

import main
import db
from auth.login import init_auth_db, create_session


def _sqlite_harness(db_path):
    conn = sqlite3.connect(db_path)
    conn.execute("CREATE TABLE accounts (id INTEGER PRIMARY KEY AUTOINCREMENT, login_id TEXT UNIQUE, password TEXT, role TEXT, branch_code TEXT, branch_name TEXT, branch_type TEXT)")
    conn.execute("INSERT INTO accounts (login_id, password, role, branch_code, branch_name, branch_type) VALUES ('admin_hq', 'x', 'master', 'admin_hq', '본사', 'hq')")
    conn.execute("INSERT INTO accounts (login_id, password, role, branch_code, branch_name, branch_type) VALUES ('admin_ops', 'x', 'branch', 'admin_ops', '운영팀', 'hq')")
    conn.execute("INSERT INTO accounts (login_id, password, role, branch_code, branch_name, branch_type) VALUES ('김해점', 'x', 'branch', '김해점', '김해점', 'branch')")
    conn.execute("CREATE TABLE sessions (session_token TEXT PRIMARY KEY, login_id TEXT, role TEXT, branch_code TEXT, expires_at TEXT, branch_type TEXT, device_id INTEGER)")
    conn.execute("CREATE TABLE login_history (id INTEGER PRIMARY KEY AUTOINCREMENT, login_id TEXT, role TEXT, branch_code TEXT, device_info TEXT, client_ip TEXT, logged_in_at TEXT, device_id INTEGER, auth_method TEXT, device_user_name TEXT, device_branch_code TEXT, device_branch_name TEXT, device_kind TEXT)")
    conn.execute("CREATE TABLE menu_permission (id INTEGER PRIMARY KEY AUTOINCREMENT, login_id TEXT, menu_key TEXT, enabled INTEGER, updated_at TEXT)")
    conn.commit()
    conn.close()

def set_menu_permission(login_id, menu_key, enabled):
    """테스트용 — sqlite는 NOW() 미지원이라 upsert 대신 직접 insert."""
    conn = db.get_conn()
    conn.execute("DELETE FROM menu_permission WHERE login_id=? AND menu_key=?", (login_id, menu_key))
    conn.execute("INSERT INTO menu_permission (login_id, menu_key, enabled, updated_at) VALUES (?, ?, ?, ?)",
                 (login_id, menu_key, 1 if enabled else 0, "2026-12-18T00:00:00"))
    conn.commit()
    conn.close()


class MasterMenuPolicyTest(unittest.TestCase):
    def setUp(self):
        fd, self.db_path = tempfile.mkstemp(suffix=".db")
        os.close(fd)
        self._old_pg = db.USE_POSTGRES
        self._old_url = db.DATABASE_URL
        db.USE_POSTGRES = False
        db.DATABASE_URL = None
        self._env = mock.patch.dict(os.environ, {"QR_DB_PATH": self.db_path}, clear=False)
        self._env.start()
        _sqlite_harness(self.db_path)
        init_auth_db()
        from fastapi.testclient import TestClient
        self.client = TestClient(main.app, base_url="https://testserver")
        self.addCleanup(self.client.close)

    def tearDown(self):
        self._env.stop()
        db.USE_POSTGRES = self._old_pg
        db.DATABASE_URL = self._old_url
        import gc
        gc.collect()
        try:
            os.unlink(self.db_path)
        except OSError:
            pass

    # ---- 단위 테스트 ----
    def test_master_always_allowed(self):
        user = {"role": "master", "branch_type": "hq", "login_id": "admin_hq"}
        self.assertTrue(main._master_menu_user(user, "data"))
        self.assertTrue(main._master_menu_user(user, "db-admin"))

    def test_hq_without_grant_denied(self):
        user = {"role": "branch", "branch_type": "hq", "login_id": "admin_ops"}
        self.assertFalse(main._master_menu_user(user, "data"))

    def test_hq_with_grant_allowed(self):
        set_menu_permission("admin_ops", "data", True)
        user = {"role": "branch", "branch_type": "hq", "login_id": "admin_ops"}
        self.assertTrue(main._master_menu_user(user, "data"))
        # 다른 메뉴는 여전히 차단
        self.assertFalse(main._master_menu_user(user, "db-admin"))

    def test_hq_disabled_row_denied(self):
        set_menu_permission("admin_ops", "data", False)
        user = {"role": "branch", "branch_type": "hq", "login_id": "admin_ops"}
        self.assertFalse(main._master_menu_user(user, "data"))

    def test_branch_never_allowed(self):
        set_menu_permission("김해점", "data", True)  # 지점에 행이 있어도
        user = {"role": "branch", "branch_type": "branch", "login_id": "김해점"}
        self.assertFalse(main._master_menu_user(user, "data"))

    def test_no_user_denied(self):
        self.assertFalse(main._master_menu_user(None, "data"))

    # ---- 엔드포인트 테스트 ----
    def test_endpoint_redirects_ungranted_hq(self):
        token = create_session("admin_ops", "branch", "admin_ops", branch_type="hq")
        resp = self.client.get("/master/login-history", cookies={"session_token": token}, follow_redirects=False)
        self.assertEqual(resp.status_code, 303)

    def test_endpoint_passes_granted_hq(self):
        set_menu_permission("admin_ops", "login-history", True)
        token = create_session("admin_ops", "branch", "admin_ops", branch_type="hq")
        resp = self.client.get("/master/login-history", cookies={"session_token": token}, follow_redirects=False)
        # 가드를 통과하면 페이지가 렌더링된다 (login_history 테이블이 비어 있어도 200)
        self.assertEqual(resp.status_code, 200)

    def test_endpoint_passes_master(self):
        token = create_session("admin_hq", "master", "admin_hq", branch_type="hq")
        resp = self.client.get("/master/login-history", cookies={"session_token": token}, follow_redirects=False)
        self.assertEqual(resp.status_code, 200)

    def test_permissions_editor_stays_master_only(self):
        """권한 편집 API는 부여 불가 — branch-manage 권한이 있어도 hq는 차단."""
        set_menu_permission("admin_ops", "branch-manage", True)
        token = create_session("admin_ops", "branch", "admin_ops", branch_type="hq")
        resp = self.client.get("/master/branch-manage/permissions/admin_ops", cookies={"session_token": token}, follow_redirects=False)
        self.assertEqual(resp.status_code, 403)

    def test_security_issue_code_stays_master_only(self):
        """기기 등록코드 발급은 master 전용 유지."""
        token = create_session("admin_ops", "branch", "admin_ops", branch_type="hq")
        resp = self.client.post("/master/security/issue-code", data={"login_id": "admin_ops"},
                                cookies={"session_token": token}, follow_redirects=False,
                                headers={"host": "testserver", "origin": "https://testserver"})
        self.assertEqual(resp.status_code, 303)


if __name__ == "__main__":
    unittest.main()
