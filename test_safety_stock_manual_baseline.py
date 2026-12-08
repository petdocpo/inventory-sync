# test_safety_stock_manual_baseline.py — 수동 안전재고 기준값(manual_qty_prev) 최신화 테스트
import asyncio
import io
import unittest
from unittest import mock

import main
import openpyxl


class FakeConn:
    def __init__(self):
        self.queries = []
        self.committed = False

    def execute(self, query, params=None):
        self.queries.append((" ".join(str(query).split()), list(params or [])))
        return self

    def commit(self):
        self.committed = True

    def close(self):
        pass


class FakeUpload:
    def __init__(self, content):
        self.content = content

    async def read(self):
        return self.content


class FakeRequest:
    def __init__(self, json_body=None, form=None):
        self._json_body = json_body
        self._form = form or {}

    async def json(self):
        return self._json_body

    async def form(self):
        return self._form


def workbook_bytes(qty=7):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(["안전재고 목록"])
    ws.append(["", "지점", "", "상품명", "품번", "", "", "", "", "지점설정재고"])
    ws.append(["", "경기 광주점", "", "테스트상품", "TEST-001", "", "", "", "", qty])
    out = io.BytesIO()
    wb.save(out)
    return out.getvalue()


class SafetyStockManualBaselineTest(unittest.TestCase):
    def test_manual_save_updates_manual_qty_prev(self):
        conn = FakeConn()
        req = FakeRequest(json_body={"id": 123, "qty": 9})
        with mock.patch.object(main, "get_session", return_value={"role": "master", "login_id": "admin"}), \
             mock.patch.object(main, "get_conn", return_value=conn):
            res = asyncio.run(main.safety_stock_save(req, session_token="x"))
        self.assertEqual(res.status_code, 200)
        q, params = conn.queries[0]
        self.assertIn("manual_qty_prev=?", q)
        self.assertEqual(params[0], 9)
        self.assertEqual(params[1], 9)
        self.assertEqual(params[-1], 123)
        self.assertTrue(conn.committed)

    def test_excel_upload_updates_manual_qty_prev(self):
        conn = FakeConn()
        req = FakeRequest(form={"file": FakeUpload(workbook_bytes(7))})
        with mock.patch.object(main, "get_session", return_value={"role": "master", "login_id": "admin"}), \
             mock.patch.object(main, "get_conn", return_value=conn):
            res = asyncio.run(main.safety_stock_upload(req, session_token="x"))
        self.assertEqual(res.status_code, 200)
        self.assertEqual(len(conn.queries), 1)
        q, params = conn.queries[0]
        self.assertIn("manual_qty_prev", q)
        self.assertIn("manual_qty_prev=excluded.manual_qty_prev", q)
        self.assertEqual(params[0], "경기 광주점")
        self.assertEqual(params[1], "테스트상품")
        self.assertEqual(params[2], "TEST-001")
        self.assertEqual(params[3:6], [7, 7, 7])
        self.assertTrue(conn.committed)


if __name__ == "__main__":
    unittest.main()
