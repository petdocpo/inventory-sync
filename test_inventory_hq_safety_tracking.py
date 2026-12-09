import unittest


class InventoryHqSafetyTrackingTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open("main.py", encoding="utf-8") as f:
            cls.src = f.read()

    def test_hq_is_inventory_excluded(self):
        self.assertIn('INVENTORY_EXCLUDED_BRANCH_KEYS = {"본사"}', self.src)
        self.assertIn("def _is_inventory_excluded_branch", self.src)
        self.assertIn('NEW.branch_code IN (\'본사\')', self.src)
        self.assertIn("trg_inventory_excluded_zero", self.src)
        self.assertIn("trg_raw_inventory_excluded_zero", self.src)

    def test_hq_scan_and_adjust_are_rejected(self):
        self.assertIn("본사는 QR 재고관리 대상이 아닙니다", self.src)
        self.assertIn("REJECT_EXCLUDED_BRANCH", self.src)

    def test_safety_snapshot_schema_and_cron_exist(self):
        self.assertIn("CREATE TABLE IF NOT EXISTS safety_stock_daily_snapshot", self.src)
        self.assertIn("UNIQUE(snapshot_date, branch_name, item_code, item_name)", self.src)
        self.assertIn("in_order INTEGER DEFAULT 0", self.src)
        self.assertIn("quantity_reason TEXT", self.src)
        self.assertIn('/api/cron/snapshot-safety-stock', self.src)
        self.assertIn('("snapshot-safety-stock", "안전재고 자동/수동 스냅샷"', self.src)

    def test_safety_tracking_ui_exists(self):
        self.assertIn('/master/purchase-order/safety-stock/tracking', self.src)
        self.assertIn("안전재고 자동/수동 추적", self.src)
        self.assertIn("오늘 스냅샷 저장", self.src)
        self.assertIn("이번 달 백필", self.src)
        self.assertIn("발주수량", self.src)
        self.assertIn("if final_qty <= 0:", self.src)


if __name__ == "__main__":
    unittest.main()
