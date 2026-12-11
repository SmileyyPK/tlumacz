import unittest

from tests.fakes import FakeResponse, FakeSession
from tlumacz.dictionary import define, is_single_word, strip_html

SAMPLE = {
    "en": [{
        "partOfSpeech": "Noun",
        "definitions": [
            {"definition": 'The <a href="/wiki/phenomenon">phenomenon</a> of finding something good by chance.'},
            {"definition": ""},
            {"definition": "A second meaning."},
        ],
    }],
    "pl": [{"partOfSpeech": "Verb", "definitions": [{"definition": "nie to"}]}],
}


class DictionaryTest(unittest.TestCase):
    def test_strip_html(self) -> None:
        self.assertEqual(strip_html('a <a href="x">link</a>  <b>b</b>'), "a link b")

    def test_single_word(self) -> None:
        self.assertTrue(is_single_word(" serendipity "))
        self.assertFalse(is_single_word("two words"))
        self.assertFalse(is_single_word("1234"))

    def test_define_picks_language_and_translates_part_of_speech(self) -> None:
        result = define("Serendipity.", "en", session=FakeSession(FakeResponse(SAMPLE)))
        self.assertEqual(result[0].part_of_speech, "noun")
        self.assertEqual(result[0].meanings, (
            "The phenomenon of finding something good by chance.",
            "A second meaning.",
        ))

    def test_part_of_speech_in_polish(self) -> None:
        from tlumacz import i18n

        i18n.set_language("pl")
        self.addCleanup(i18n.set_language, "en")
        result = define("serendipity", "en", session=FakeSession(FakeResponse(SAMPLE)))
        self.assertEqual(result[0].part_of_speech, "rzeczownik")

    def test_retries_lowercase_on_404(self) -> None:
        session = FakeSession(FakeResponse({}, 404), FakeResponse(SAMPLE))
        self.assertTrue(define("Serendipity", "en", session=session))
        self.assertTrue(session.calls[1][0].endswith("/serendipity"))

    def test_missing_word_is_empty_not_error(self) -> None:
        self.assertEqual(define("qwzx", "en", session=FakeSession(FakeResponse({}, 404))), [])


if __name__ == "__main__":
    unittest.main()
