import unittest
from receipt_ocr_parser import parse_receipt_ocr, group_ocr_lines, CLOSING_CASH_GROUP


class ReceiptOcrParserTest(unittest.TestCase):
    def test_net_count_amount_lines(self):
        result = parse_receipt_ocr([
            "KB국민카드 3 123,000",
            "신한카드 2 50,000",
            "합계 5 173,000",
        ])
        self.assertEqual(result["fields"]["KB국민카드"]["count"], 3)
        self.assertEqual(result["fields"]["KB국민카드"]["amount"], 123000)
        self.assertEqual(result["fields"]["신한카드"]["amount"], 50000)
        self.assertEqual(result["warnings"], [])

    def test_approval_cancel_table(self):
        result = parse_receipt_ocr(["현대카드 4 200,000 1 30,000"])
        row = result["fields"]["현대카드"]
        self.assertEqual(row["count"], 3)
        self.assertEqual(row["amount"], 170000)
        self.assertEqual(row["cancel_cnt"], 1)

    def test_cash_aliases_merge_without_duplicate(self):
        result = parse_receipt_ocr(["현금 2 40,000", "계좌이체 1 20,000"])
        self.assertEqual(result["fields"][CLOSING_CASH_GROUP]["count"], 3)
        self.assertEqual(result["fields"][CLOSING_CASH_GROUP]["amount"], 60000)

    def test_coordinate_grouping(self):
        lines = group_ocr_lines([
            {"text": "123,000", "score": .9, "box": [[200, 10], [280, 10], [280, 25], [200, 25]]},
            {"text": "삼성카드 2", "score": .9, "box": [[10, 10], [100, 10], [100, 25], [10, 25]]},
        ])
        self.assertEqual(len(lines), 1)
        self.assertIn("삼성카드", lines[0]["text"])
        self.assertIn("123,000", lines[0]["text"])


    def test_numbers_before_label_are_ignored(self):
        result = parse_receipt_ocr(["07 KB국민카드 3 123,000"])
        self.assertEqual(result["fields"]["KB국민카드"]["count"], 3)
        self.assertEqual(result["fields"]["KB국민카드"]["amount"], 123000)

    def test_total_mismatch_warns(self):
        result = parse_receipt_ocr(["BC카드 1 10,000", "합계 2 20,000"])
        self.assertTrue(any("합계 검증 불일치" in w for w in result["warnings"]))


if __name__ == "__main__":
    unittest.main()
