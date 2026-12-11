import string
import unittest

from tlumacz import i18n
from tlumacz.i18n import STRINGS, t


def placeholders(text: str) -> set:
    return {name for _, name, _, _ in string.Formatter().parse(text) if name}


class I18nTest(unittest.TestCase):
    def tearDown(self) -> None:
        i18n.set_language("en")

    def test_english_is_default(self) -> None:
        self.assertEqual(i18n.DEFAULT, "en")
        self.assertEqual(i18n.get_language(), "en")
        self.assertEqual(t("menu.quit"), "Quit")

    def test_switch_to_polish(self) -> None:
        i18n.set_language("pl")
        self.assertEqual(i18n.get_language(), "pl")
        self.assertEqual(t("menu.quit"), "Zakończ")
        self.assertEqual(t("popup.new_version", version="2.0"), "Nowa wersja 2.0")

    def test_unknown_language_falls_back_to_english(self) -> None:
        self.assertEqual(i18n.set_language("xx"), "en")
        self.assertEqual(i18n.set_language(None), "en")

    def test_every_key_in_both_languages(self) -> None:
        self.assertEqual(set(STRINGS), set(i18n.UI_LANGUAGES))
        self.assertEqual(set(STRINGS["en"]), set(STRINGS["pl"]))
        for lang, texts in STRINGS.items():
            for key, text in texts.items():
                with self.subTest(lang=lang, key=key):
                    self.assertTrue(text.strip())

    def test_placeholders_match(self) -> None:
        for key, text in STRINGS["en"].items():
            with self.subTest(key=key):
                self.assertEqual(placeholders(text), placeholders(STRINGS["pl"][key]))


if __name__ == "__main__":
    unittest.main()
