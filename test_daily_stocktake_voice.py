import unittest


class DailyStocktakeVoiceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open("main.py", encoding="utf-8") as f:
            cls.src = f.read()

    def test_voice_input_ui_exists(self):
        self.assertIn('id="dstVoiceBtn"', self.src)
        self.assertIn('id="dstVoiceOverlay"', self.src)
        self.assertIn('id="dstVoiceItem"', self.src)
        self.assertIn('id="dstVoiceQty"', self.src)
        self.assertIn('🎤 음성 입력', self.src)
        self.assertIn('음성 입력 확인', self.src)

    def test_web_speech_and_korean_number_parsing_exist(self):
        self.assertIn('window.SpeechRecognition || window.webkitSpeechRecognition', self.src)
        self.assertIn("dstVoiceRec.lang = 'ko-KR'", self.src)
        self.assertIn('dstVoiceRec.maxAlternatives = 3', self.src)
        self.assertIn('function dstVoiceParse(transcript)', self.src)
        self.assertIn("'다섯': 5", self.src)
        self.assertIn("['열', 10]", self.src)
        self.assertIn("['스물', 20]", self.src)

    def test_product_matching_and_confirmation_exist(self):
        self.assertIn('function dstVoiceScore(query, name, code)', self.src)
        self.assertIn('function dstVoiceMatch(query)', self.src)
        self.assertIn('function dstVoiceOpenConfirm(transcript, matches, qty)', self.src)
        self.assertIn('비슷한 상품이 여러 개 있습니다', self.src)
        self.assertIn('상품 유사도가 낮습니다', self.src)

    def test_voice_apply_does_not_save_directly(self):
        start = self.src.index('function dstVoiceApply()')
        end = self.src.index('window.addEventListener(\'load\'', start)
        body = self.src[start:end]
        self.assertIn('mi.value = String(qty)', body)
        self.assertIn('dstUpdateDiff(mi)', body)
        self.assertIn('dstScheduleDraft()', body)
        self.assertNotIn('/daily-stocktake/save', body)
        self.assertNotIn('/daily-stocktake/close', body)


if __name__ == "__main__":
    unittest.main()
