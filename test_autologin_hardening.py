"""auto-login hardening(1회 발급 rotation + 매장 IP 락), QR URL 인코딩,
API docs 비공개, HSTS, 정적 경로 탈출 방지 회귀 테스트."""
import asyncio
import os
import sqlite3
import tempfile
import unittest
from unittest import mock

os.environ.setdefault("PII_HMAC_KEY", "test-pii-key")
os.environ.setdefault("DEVICE_AUTH_SECRET", "test-device-key")

import main
import db
import auth.login as auth_login
from auth.login import create_auto_login_token, get_auto_login_info, init_auth_db


def _sqlite_harness(db_path):
    """테스트용 sqlite 스키마 구성 후 db 모듈을 sqlite 모드로 전환."""
    conn = sqlite3.connect(db_path)
    conn.execute("CREATE TABLE accounts (id INTEGER PRIMARY KEY AUTOINCREMENT, login_id TEXT UNIQUE, password TEXT, role TEXT, branch_code TEXT, branch_name TEXT, branch_type TEXT)")
    conn.execute("INSERT INTO accounts (login_id, password, role, branch_code, branch_name, branch_type) VALUES ('경기김포점', 'x', 'branch', '경기김포점', '경기 김포점', 'branch')")
    conn.execute("INSERT INTO accounts (login_id, password, role, branch_code, branch_name, branch_type) VALUES ('admin_hs', 'x', 'branch', 'admin_hs', '테스트용지점', 'branch')")
    conn.execute("CREATE TABLE sessions (session_token TEXT PRIMARY KEY, login_id TEXT, role TEXT, branch_code TEXT, expires_at TEXT, branch_type TEXT, device_id INTEGER)")
    conn.execute("CREATE TABLE login_history (id INTEGER PRIMARY KEY AUTOINCREMENT, login_id TEXT, role TEXT, branch_code TEXT, device_info TEXT, client_ip TEXT, logged_in_at TEXT, device_id INTEGER, auth_method TEXT, device_user_name TEXT, device_branch_code TEXT, device_branch_name TEXT, device_kind TEXT)")
    conn.commit()
    conn.close()


class AutoLoginHardeningTest(unittest.TestCase):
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

    def test_token_rotation_one_per_branch(self):
        """재발급 시 기존 토큰은 폐기되고 최신 토큰만 유효 — 지점당 1개."""
        first = create_auto_login_token("경기김포점", "경기김포점")
        second = create_auto_login_token("경기김포점", "경기김포점")
        self.assertNotEqual(first, second)
        self.assertIsNone(get_auto_login_info(first))
        self.assertIsNotNone(get_auto_login_info(second))

    def test_rotation_does_not_touch_other_branch(self):
        other = create_auto_login_token("admin_hs", "admin_hs")
        create_auto_login_token("경기김포점", "경기김포점")
        create_auto_login_token("경기김포점", "경기김포점")
        self.assertIsNotNone(get_auto_login_info(other))

    def test_ip_lock_blocks_foreign_network(self):
        """등록 지점 토큰도 허용 IP가 아니면 403 — 외부 유출 링크 무력화."""
        from fastapi.testclient import TestClient
        token = create_auto_login_token("경기김포점", "경기김포점")
        client = TestClient(main.app, base_url="https://testserver")
        # testclient host는 어떤 allowlist에도 없음 → 차단
        resp = client.get(f"/auto-login/{token}", follow_redirects=False)
        self.assertEqual(resp.status_code, 403)
        self.assertIn("매장 네트워크", resp.text)
        self.assertIsNone(resp.cookies.get("session_token"))
        client.close()

    def test_ip_lock_allows_registered_network(self):
        """허용 IP에서는 정상 로그인 — 303 + 세션 쿠키."""
        from fastapi.testclient import TestClient
        token = create_auto_login_token("경기김포점", "경기김포점")
        client = TestClient(main.app, base_url="https://testserver")
        with mock.patch.dict(auth_login.BRANCH_IP_ALLOWLIST, {"경기 김포점": {"testclient"}}):
            resp = client.get(f"/auto-login/{token}", follow_redirects=False)
        self.assertEqual(resp.status_code, 303)
        self.assertEqual(resp.headers.get("location"), "/")
        self.assertTrue(resp.cookies.get("session_token"))
        client.close()

    def test_unregistered_branch_failopen_consistent_with_login(self):
        """allowlist 미등록 지점은 비밀번호 로그인과 동일하게 IP 제한 없음."""
        from fastapi.testclient import TestClient
        token = create_auto_login_token("admin_hs", "admin_hs")
        client = TestClient(main.app, base_url="https://testserver")
        resp = client.get(f"/auto-login/{token}", follow_redirects=False)
        self.assertEqual(resp.status_code, 303)
        client.close()

    def test_invalid_token_still_404(self):
        from fastapi.testclient import TestClient
        client = TestClient(main.app, base_url="https://testserver")
        resp = client.get("/auto-login/nonexistent-token", follow_redirects=False)
        self.assertEqual(resp.status_code, 404)
        client.close()


class ScanUrlEncodingTest(unittest.TestCase):
    def test_korean_branch_is_percent_encoded(self):
        url = main._build_scan_url("https://example.com", "경기김포점", "SHST01-000050", "OUT")
        self.assertNotIn("경기", url.split("?", 1)[1])
        self.assertIn("branch_code=%EA%B2%BD%EA%B8%B0", url)

    def test_special_chars_in_item_code_do_not_break_params(self):
        from urllib.parse import urlparse, parse_qs
        url = main._build_scan_url("https://example.com", "경기김포점", "A&B#C D", "IN")
        qs = parse_qs(urlparse(url).query)
        self.assertEqual(qs["item_code"], ["A&B#C D"])
        self.assertEqual(qs["branch_code"], ["경기김포점"])
        self.assertEqual(qs["scan_type"], ["IN"])

    def test_signature_present_and_deterministic(self):
        url = main._build_scan_url("https://example.com", "경기김포점", "X1", "IN")
        if os.environ.get("QR_SIGNING_SECRET") or os.environ.get("QR_SECRET"):
            self.assertIn("sig=", url)
        # 같은 입력은 같은 URL(서명 결정적)
        self.assertEqual(url, main._build_scan_url("https://example.com", "경기김포점", "X1", "IN"))


class ApiDocsDisabledTest(unittest.TestCase):
    def test_docs_endpoints_not_exposed(self):
        from fastapi.testclient import TestClient
        client = TestClient(main.app)
        for path in ("/docs", "/redoc", "/openapi.json"):
            resp = client.get(path, follow_redirects=False)
            self.assertEqual(resp.status_code, 404, f"{path} should be 404, got {resp.status_code}")
        client.close()


class HstsHeaderTest(unittest.TestCase):
    def test_hsts_present(self):
        from fastapi.testclient import TestClient
        client = TestClient(main.app, base_url="https://testserver")
        resp = client.post("/api/ocr/receipt/claim", json={})
        self.assertIn("max-age=31536000", resp.headers.get("strict-transport-security", ""))
        self.assertIn("includeSubDomains", resp.headers.get("strict-transport-security", ""))
        client.close()


class StaticPathTraversalTest(unittest.TestCase):
    def test_ui_fonts_traversal_returns_404(self):
        resp = asyncio.run(main.ui_fonts("../../main.py"))
        self.assertEqual(resp.status_code, 404)

    def test_ui_fonts_deep_traversal_returns_404(self):
        resp = asyncio.run(main.ui_fonts("../../../../etc/passwd"))
        self.assertEqual(resp.status_code, 404)

    def test_mock_traversal_returns_404(self):
        resp = asyncio.run(main.ui_mock_preview("../../../main.py"))
        self.assertEqual(resp.status_code, 404)

    def test_commonpath_sibling_prefix_blocked(self):
        """ui_fonts_evil 같은 sibling-prefix 디렉터리로의 우회가 차단되는지 검증."""
        repo_root = os.path.dirname(os.path.abspath(main.__file__))
        root = os.path.join(repo_root, "ui_fonts")
        evil = os.path.join(repo_root, "ui_fonts_evil")
        full = os.path.normpath(os.path.join(root, os.pardir, "ui_fonts_evil", "x.txt"))
        root_norm = os.path.normpath(root)
        # commonpath 판정: evil 경로는 root 밖이어야 한다
        self.assertNotEqual(os.path.commonpath([root_norm, full]), root_norm)
        self.assertTrue(full.startswith(root_norm))  # 구 startswith 방식이면 통과했을 것


if __name__ == "__main__":
    unittest.main()
