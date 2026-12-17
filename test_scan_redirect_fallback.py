import unittest

import main


class ScanRedirectFallbackTest(unittest.TestCase):
    def test_redirect_has_location_cache_headers_and_safe_fallback(self):
        url = "/scan/done?rid=abc123&sv=2"
        resp = main._scan_redirect_with_fallback(url)
        self.assertEqual(resp.status_code, 302)
        self.assertEqual(resp.headers.get("location"), url)
        self.assertIn("no-store", resp.headers.get("cache-control", ""))
        body = resp.body.decode("utf-8")
        self.assertIn("화면이 열리지 않으면", body)
        self.assertIn('href="/scan/done?rid=abc123&amp;sv=2"', body)
        self.assertIn('window.location.replace("/scan/done?rid=abc123&sv=2")', body)

    def test_service_worker_bypasses_scan_urls(self):
        from fastapi.testclient import TestClient
        resp = TestClient(main.app).get("/sw.js")
        self.assertEqual(resp.status_code, 200)
        self.assertIn("url.pathname.indexOf('/scan') === 0", resp.text)
        self.assertIn("no-store", resp.headers.get("cache-control", ""))


if __name__ == "__main__":
    unittest.main()
