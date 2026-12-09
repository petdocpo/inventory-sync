import asyncio
import importlib
import json
import os
import sys
import types
import unittest


class _FakeConn:
    def execute(self, query, params=None):
        return self

    def fetchone(self):
        return None

    def fetchall(self):
        return []

    def commit(self):
        pass

    def rollback(self):
        pass

    def close(self):
        pass


def _install_fake_db_module():
    fake_db = types.ModuleType("db")
    fake_db.USE_POSTGRES = True
    fake_db.get_conn = lambda: _FakeConn()
    fake_db.pk_column = lambda: "id SERIAL PRIMARY KEY"
    fake_db.upsert_suffix = lambda conflict_cols, update_clause: (
        f"ON CONFLICT({conflict_cols}) DO UPDATE SET {update_clause}"
    )
    sys.modules["db"] = fake_db


class EodAlertTestModeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        os.environ["DATABASE_URL"] = ""
        if "main" in sys.modules:
            cls.main = sys.modules["main"]
        else:
            _install_fake_db_module()
            cls.main = importlib.import_module("main")

    def setUp(self):
        self.main_mod = self.__class__.main
        self.old_send_email = self.main_mod.send_email
        self.sent = []

        def fake_send_email(to_addr, subject, body, attachment_bytes=None, attachment_filename=None):
            self.sent.append({"to": to_addr, "subject": subject, "body": body})
            return True, ""

        self.main_mod.send_email = fake_send_email

    def tearDown(self):
        self.main_mod.send_email = self.old_send_email

    def _result(self):
        return {
            "today": "2026-12-10",
            "arrival": "2026-12-17",
            "days_left": 7,
            "items": [
                {
                    "branch_name": "테스트지점",
                    "item_name": "테스트상품",
                    "stock": 1,
                    "need": 8,
                    "safety": 2,
                    "suggest_qty": 10,
                }
            ],
        }

    def test_test_mode_email_uses_test_recipient_and_warning(self):
        old_to = getattr(self.main_mod, "EOD_ALERT_TEST_EMAIL_TO", None)
        self.main_mod.EOD_ALERT_TEST_EMAIL_TO = "test-channel@example.com"
        try:
            ok, err = self.main_mod._send_eod_alert_email(self._result(), test_mode=True)
        finally:
            self.main_mod.EOD_ALERT_TEST_EMAIL_TO = old_to

        self.assertTrue(ok)
        self.assertEqual(err, "")
        self.assertEqual(len(self.sent), 1)
        mail = self.sent[0]
        self.assertEqual(mail["to"], "test-channel@example.com")
        self.assertIn("🧪[테스트]", mail["subject"])
        self.assertIn("실제 지점 채널에는 발송되지 않습니다", mail["body"])

    def test_normal_mode_email_uses_operational_env_recipient(self):
        old_env = os.environ.get("EOD_ALERT_EMAIL_TO")
        os.environ["EOD_ALERT_EMAIL_TO"] = "ops@example.com"
        try:
            ok, err = self.main_mod._send_eod_alert_email(self._result(), test_mode=False)
        finally:
            if old_env is None:
                os.environ.pop("EOD_ALERT_EMAIL_TO", None)
            else:
                os.environ["EOD_ALERT_EMAIL_TO"] = old_env

        self.assertTrue(ok)
        self.assertEqual(err, "")
        self.assertEqual(self.sent[0]["to"], "ops@example.com")
        self.assertNotIn("🧪[테스트]", self.sent[0]["subject"])

    def test_cron_test_mode_never_calls_branch_teams_channels(self):
        main_mod = self.main_mod

        class SettingsConn:
            def execute(self, query, params=None):
                self.query = str(query)
                return self

            def fetchone(self):
                if "eod_alert_enabled" in self.query:
                    return {"value": "true"}
                if "eod_alert_test_enabled" in self.query:
                    return {"value": "true"}
                return None

            def close(self):
                pass

        result = self._result()
        result["items"].append({
            "branch_name": "다른지점",
            "item_name": "다른상품",
            "stock": 0,
            "need": 4,
            "safety": 1,
            "suggest_qty": 5,
        })
        teams_calls = []
        email_calls = []

        class FakeNow:
            def weekday(self):
                return 3

        old_get_conn = main_mod.get_conn
        old_candidates = main_mod._eod_alert_candidates
        old_teams = main_mod.send_teams_notification
        old_eod_email = main_mod._send_eod_alert_email
        old_cron_enabled = main_mod._cron_job_enabled
        old_kst_now = main_mod._kst_now
        old_secret = os.environ.get("CRON_SECRET")
        os.environ["CRON_SECRET"] = "test-secret"
        try:
            main_mod.get_conn = lambda: SettingsConn()
            main_mod._eod_alert_candidates = lambda: result
            main_mod.send_teams_notification = lambda branch_code, title, message, **kwargs: (
                teams_calls.append({"branch_code": branch_code, "title": title, "message": message}) or (True, "")
            )
            main_mod._send_eod_alert_email = lambda r, test_mode=False: (
                email_calls.append({"result": r, "test_mode": test_mode}) or (True, "")
            )
            main_mod._cron_job_enabled = lambda job: True
            main_mod._kst_now = lambda: FakeNow()

            resp = asyncio.run(main_mod.cron_send_eod_alert(authorization="Bearer test-secret"))
            payload = json.loads(resp.body.decode("utf-8"))
        finally:
            main_mod.get_conn = old_get_conn
            main_mod._eod_alert_candidates = old_candidates
            main_mod.send_teams_notification = old_teams
            main_mod._send_eod_alert_email = old_eod_email
            main_mod._cron_job_enabled = old_cron_enabled
            main_mod._kst_now = old_kst_now
            if old_secret is None:
                os.environ.pop("CRON_SECRET", None)
            else:
                os.environ["CRON_SECRET"] = old_secret

        self.assertEqual(len(teams_calls), 1)
        self.assertEqual(teams_calls[0]["branch_code"], main_mod.STOCK_CLOSING_TEST_BRANCH_CODE)
        self.assertNotIn(teams_calls[0]["branch_code"], {"테스트지점", "다른지점"})
        self.assertEqual(len(email_calls), 1)
        self.assertTrue(email_calls[0]["test_mode"])
        self.assertTrue(payload["test_mode"])
        self.assertTrue(payload["email_sent"])

    def test_cron_test_mode_sends_teams_and_email_before_returning(self):
        with open("main.py", encoding="utf-8") as f:
            src = f.read()
        start = src.index("        # 테스트 모드: 전체 대상을 테스트 채널 1곳으로만 발송")
        end = src.index("        by_branch: Dict[str, list] = {}", start)
        block = src[start:end]
        self.assertIn("STOCK_CLOSING_TEST_BRANCH_CODE", block)
        self.assertIn("_send_eod_alert_email(result, test_mode=True)", block)
        self.assertNotIn("for bc, its in by_branch.items()", block)

    def test_manual_test_send_also_sends_test_email(self):
        with open("main.py", encoding="utf-8") as f:
            src = f.read()
        start = src.index("async def master_test_eod_alert")
        end = src.index("@app.post(\"/master/teams-webhook/test-stocktake-announce\")", start)
        block = src[start:end]
        self.assertIn("_send_eod_alert_email(result, test_mode=True)", block)

    def test_manual_test_send_forces_test_channel_in_test_mode(self):
        with open("main.py", encoding="utf-8") as f:
            src = f.read()
        start = src.index("async def master_test_eod_alert")
        end = src.index("@app.post(\"/master/teams-webhook/test-stocktake-announce\")", start)
        block = src[start:end]
        self.assertIn("eod_alert_test_enabled", block)
        self.assertIn("STOCK_CLOSING_TEST_BRANCH_CODE if test_mode_forced else requested_branch_code", block)


if __name__ == "__main__":
    unittest.main()
