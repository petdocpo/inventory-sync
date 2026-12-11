# test_purchase_migration_step1.py — purchase 통합 1단계(메일 파싱 중지/링크·정리 크론 제거) 구조 테스트
import asyncio
import json
import os
import unittest

import main


class PurchaseMigrationStep1Test(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.src = open("main.py", encoding="utf-8").read()

    def test_mail_parse_cron_is_permanently_retired(self):
        self.assertIn('@app.get("/api/cron/parse-order-mails")', self.src)
        self.assertIn('"status": "retired"', self.src)
        self.assertIn("purchase_records를 발주 원천으로 사용합니다", self.src)
        self.assertNotIn("from order_mail_parse import scan_order_mails", self.src)
        self.assertNotIn("INSERT INTO purchase_history", self.src)

    def test_mail_parse_endpoint_returns_retired_without_scanning(self):
        old_secret = os.environ.get("CRON_SECRET")
        os.environ["CRON_SECRET"] = "test-secret"
        try:
            response = asyncio.run(main.cron_parse_order_mails(authorization="Bearer test-secret"))
        finally:
            if old_secret is None:
                os.environ.pop("CRON_SECRET", None)
            else:
                os.environ["CRON_SECRET"] = old_secret
        self.assertEqual(response.status_code, 200)
        body = json.loads(response.body.decode("utf-8"))
        self.assertEqual(body["status"], "retired")
        self.assertIn("purchase_records", body["detail"])

    def test_purchase_link_and_history_cleanup_crons_are_removed(self):
        self.assertNotIn('/api/cron/sync-purchase-links', self.src)
        self.assertNotIn('/api/cron/cleanup-purchase-history', self.src)
        self.assertNotIn('def _sync_purchase_links', self.src)
        self.assertNotIn('def delete_old_purchase_history', self.src)
        self.assertNotIn('("sync-purchase-links"', self.src)
        self.assertNotIn('("cleanup-purchase-history"', self.src)
        self.assertNotIn('job == "sync-purchase-links"', self.src)

    def test_purchase_records_sync_no_longer_mutates_purchase_history(self):
        start = self.src.index('async def _fetch_and_process_purchase_records_csv')
        end = self.src.index('@app.get("/api/cron/sync-purchase-records")', start)
        body = self.src[start:end]
        self.assertNotIn('_sync_purchase_links', body)
        self.assertNotIn('delete_purchase_history_rows', body)


if __name__ == "__main__":
    unittest.main()
