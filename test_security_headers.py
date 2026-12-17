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


if __name__ == "__main__":
    unittest.main()
