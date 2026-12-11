import tempfile
import unittest
from pathlib import Path

from tlumacz.settings import Settings, load_settings


class SettingsTest(unittest.TestCase):
    def test_roundtrip_and_fallback(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "s.json"
            settings = Settings()
            settings.set_target("en")
            settings.definitions = False
            settings.save(path)
            loaded = load_settings(path)
            self.assertEqual((loaded.target, loaded.fallback, loaded.definitions), ("en", "pl", False))

    def test_broken_file_gives_defaults(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "s.json"
            path.write_text("{nie json")
            self.assertEqual(load_settings(path), Settings())

    def test_unknown_language_rejected(self) -> None:
        with self.assertRaises(ValueError):
            Settings().set_target("xx")

    def test_ui_language_defaults_to_english(self) -> None:
        self.assertEqual(Settings().language, "en")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "s.json"
            path.write_text('{"target": "de", "definitions": false}')  # plik sprzed wersji 1.4
            self.assertEqual(load_settings(path).language, "en")
            path.write_text('{"language": "xx"}')
            self.assertEqual(load_settings(path).language, "en")

    def test_ui_language_persists(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "s.json"
            settings = Settings()
            settings.set_language("pl")
            settings.save(path)
            self.assertEqual(load_settings(path).language, "pl")
        with self.assertRaises(ValueError):
            Settings().set_language("de")  # interfejs tylko po angielsku i po polsku


if __name__ == "__main__":
    unittest.main()
