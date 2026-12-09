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


if __name__ == "__main__":
    unittest.main()
