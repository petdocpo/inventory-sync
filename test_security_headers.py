import unittest
from fastapi.testclient import TestClient

import main


class SecurityHeadersTest(unittest.TestCase):
    def test_security_headers_present_on_app_response(self):
        client = TestClient(main.app)
        resp = client.post("/api/ocr/receipt/claim", json={})
        self.assertEqual(resp.status_code, 401)
        self.assertEqual(resp.headers.get("x-content-type-options"), "nosniff")
        self.assertEqual(resp.headers.get("referrer-policy"), "strict-origin-when-cross-origin")
        self.assertEqual(resp.headers.get("x-frame-options"), "SAMEORIGIN")
        self.assertIn("camera=(self)", resp.headers.get("permissions-policy", ""))

    def test_csp_report_only_header_baseline(self):
        client = TestClient(main.app)
        resp = client.post("/api/ocr/receipt/claim", json={})
        policy = resp.headers.get("content-security-policy-report-only", "")
        self.assertIn("default-src 'self'", policy)
        self.assertIn("script-src 'self' 'unsafe-inline' https:", policy)
        self.assertIn("object-src 'none'", policy)
        self.assertIn("base-uri 'self'", policy)
        self.assertIn("frame-ancestors 'self'", policy)
        self.assertIn("report-uri /api/security/csp-report", policy)

    def test_csp_report_endpoint_stores_redacted_report(self):
        client = TestClient(main.app)
        payload = {"csp-report": {
            "document-uri": "https://inventory.example/master?session=PRIVATE_MARKER#frag",
            "blocked-uri": "https://static.example/app.js?session=PRIVATE_MARKER#frag",
            "effective-directive": "script-src",
            "violated-directive": "script-src 'self'",
            "source-file": "https://static.example/app.js?session=PRIVATE_MARKER#frag",
            "line-number": 12,
            "column-number": 34,
            "status-code": 200,
            "disposition": "report",
        }}
        resp = client.post("/api/security/csp-report", json=payload)
        self.assertEqual(resp.status_code, 204)
        conn = main.get_conn()
        row = conn.execute(
            "SELECT * FROM security_csp_reports WHERE effective_directive=? ORDER BY id DESC LIMIT 1",
            ("script-src",)
        ).fetchone()
        conn.close()
        self.assertIsNotNone(row)
        self.assertEqual(row["document_uri"], "https://inventory.example/master")
        self.assertEqual(row["blocked_uri"], "https://static.example/app.js")
        self.assertEqual(row["source_file"], "https://static.example/app.js")
        self.assertNotIn("PRIVATE_MARKER", row["document_uri"])
        self.assertNotIn("PRIVATE_MARKER", row["blocked_uri"])
        self.assertNotIn("PRIVATE_MARKER", row["source_file"])
        self.assertEqual(row["line_number"], 12)
        self.assertEqual(row["column_number"], 34)
        self.assertEqual(row["status_code"], 200)

    def test_csp_report_endpoint_rejects_non_report_json(self):
        client = TestClient(main.app)
        resp = client.post("/api/security/csp-report", json={"unexpected": True})
        self.assertEqual(resp.status_code, 400)


if __name__ == "__main__":
    unittest.main()
