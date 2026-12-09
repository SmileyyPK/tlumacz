import unittest

from tests.fakes import FakeResponse, FakeSession
from tlumacz.translate import TranslationError, translate


def ok(text, detected=None):
    data = {"translatedText": text}
    if detected:
        data["detectedLanguage"] = detected
    return FakeResponse({"responseStatus": 200, "responseData": data, "quotaFinished": False})


class TranslateTest(unittest.TestCase):
    def test_english_to_polish(self) -> None:
        session = FakeSession(ok("Dziś jest ładna pogoda !", detected="en-GB"))
        result = translate("The weather is nice today", target="pl", session=session)
        self.assertEqual(result.text, "Dziś jest ładna pogoda!")
        self.assertEqual((result.source_lang, result.target_lang), ("en", "pl"))
        self.assertEqual(session.calls[0][1]["langpair"], "autodetect|pl")

    def test_polish_text_goes_to_fallback(self) -> None:
        session = FakeSession(ok("Dziś", detected="pl"), ok("Today"))
        result = translate("Dziś", target="pl", fallback="en", session=session)
        self.assertEqual(result.text, "Today")
        self.assertEqual(session.calls[1][1]["langpair"], "pl|en")

    def test_same_language_error_goes_to_fallback(self) -> None:
        same = FakeResponse({"responseStatus": 403, "responseData": {},
                             "responseDetails": "PLEASE SELECT TWO DISTINCT LANGUAGES"})
        session = FakeSession(same, ok("I am learning"))
        result = translate("Uczę się", target="pl", session=session)
        self.assertEqual((result.text, result.source_lang, result.target_lang), ("I am learning", "pl", "en"))

    def test_whitespace_is_normalized(self) -> None:
        session = FakeSession(ok("x", detected="en"))
        translate("  hello\n\n  world ", session=session)
        self.assertEqual(session.calls[0][1]["q"], "hello world")

    def test_quota(self) -> None:
        session = FakeSession(FakeResponse({"responseStatus": 429, "quotaFinished": True, "responseData": {}}))
        with self.assertRaisesRegex(TranslationError, "limit"):
            translate("hello", session=session)

    def test_empty(self) -> None:
        with self.assertRaises(TranslationError):
            translate("   ", session=FakeSession())


if __name__ == "__main__":
    unittest.main()
