# test_purchase_unit_conversion.py — 발주 입력단위/재고개수 환산 단위 테스트
import unittest

import main


class PurchaseUnitConversionTest(unittest.TestCase):
    def test_confirmed_unit_overrides(self):
        self.assertEqual(main._purchase_unit_qty({"item_code": "CMAM01-000004"}), 100)
        self.assertEqual(main._purchase_unit_qty({"item_code": "CMFN01-000002"}), 20)
        self.assertEqual(main._purchase_unit_qty({"item_code": "CMFN01-000003"}), 20)
        self.assertEqual(main._purchase_unit_qty({"item_code": "CMET01-000003"}), 1)

    def test_db_value_wins_when_configured(self):
        row = {"item_code": "CMAM01-000004", "purchase_unit_qty": 100}
        self.assertEqual(main._purchase_unit_qty(row), 100)
        row = {"item_code": "X-1", "purchase_unit_qty": 12}
        self.assertEqual(main._purchase_unit_qty(row), 12)

    def test_order_unit_conversion(self):
        self.assertEqual(main._order_unit_qty(300, 100), 3)
        self.assertEqual(main._order_unit_qty(301, 100), 4)
        self.assertEqual(main._order_unit_qty(96, 1), 96)
        self.assertEqual(main._order_unit_qty(0, 100), 0)

    def test_purchase_inventory_qty_converts_bundle_entries(self):
        # 유비 입력 수량은 묶음 단위이므로 항상 재고개수로 환산한다
        self.assertEqual(main._purchase_inventory_qty("CMAM01-000004", 1, 100), 100)
        self.assertEqual(main._purchase_inventory_qty("CMAM01-000004", 14, 100), 1400)
        self.assertEqual(main._purchase_inventory_qty("CMAM01-000004", 100, 100), 10000)
        self.assertEqual(main._purchase_inventory_qty("CMAM01-000004", 1000, 100), 100000)
        self.assertEqual(main._purchase_inventory_qty("CMFN01-000002", 2, 20), 40)

    def test_package_history_qty_converts_only_small_entries(self):
        # 쇼핑백/엽서처럼 통상 개별 개수로 입력하는 품목은 1·2만 묶음 수로 해석
        self.assertEqual(main._purchase_inventory_qty("CMAM01-000001", 1, 1), 1000)
        self.assertEqual(main._purchase_inventory_qty("CMAM01-000001", 2, 1), 2000)
        self.assertEqual(main._purchase_inventory_qty("CMAM01-000001", 1000, 1), 1000)
        self.assertEqual(main._purchase_inventory_qty("CMAM01-000005", 1, 1), 2000)
        self.assertEqual(main._purchase_inventory_qty("CMAM01-000005", 2000, 1), 2000)
        # 350처럼 부분입고/정정일 수 있는 중간 수량은 묶음 수로 보지 않는다
        self.assertEqual(main._purchase_inventory_qty("CMAM01-000009", 350, 1), 350)

    def test_lumi_branch_restriction(self):
        self.assertTrue(main._item_branch_allowed("CMAM01-000008", "경기 양주점"))
        self.assertTrue(main._item_branch_allowed("CMAM01-000008", "경기 화성2호점"))
        self.assertFalse(main._item_branch_allowed("CMAM01-000008", "세종점"))
        self.assertTrue(main._item_branch_allowed("CMAM01-000001", "세종점"))

    def test_order_pipeline_uses_purchase_unit_fields(self):
        src = open("main.py", encoding="utf-8").read()
        self.assertIn("purchase_unit_qty INTEGER DEFAULT 1", src)
        self.assertIn('"purchase_unit_qty": purchase_unit_qty', src)
        self.assertIn('"order_unit_qty": order_unit_qty', src)
        self.assertIn('qty = num(c.get("order_unit_qty") or inventory_qty)', src)
        self.assertIn('system_order_qty = it.get("order_unit_qty") or it["final_qty"]', src)
        self.assertIn('"품목별 지점 제한"', src)


if __name__ == "__main__":
    unittest.main()
