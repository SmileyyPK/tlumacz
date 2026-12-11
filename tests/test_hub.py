"""SmileyyHub contract: --settings and --language are taken out of the arguments."""

import unittest

from tlumacz.hub import parse


class HubArgsTest(unittest.TestCase):
    def test_nothing(self):
        args = parse([])
        self.assertFalse(args.settings)
        self.assertIsNone(args.language)
        self.assertEqual(args.rest, [])

    def test_settings_and_language(self):
        args = parse(["--language", "pl", "--settings"])
        self.assertTrue(args.settings)
        self.assertEqual(args.language, "pl")
        self.assertEqual(args.rest, [])

    def test_equals_form_and_case(self):
        self.assertEqual(parse(["--language=EN"]).language, "en")

    def test_unknown_language_is_ignored(self):
        args = parse(["--language", "de", "--settings"])
        self.assertIsNone(args.language)
        self.assertTrue(args.settings)

    def test_language_without_value(self):
        args = parse(["--language"])
        self.assertIsNone(args.language)
        self.assertEqual(args.rest, [])

    def test_other_arguments_stay(self):
        args = parse(["-psn_0_123", "--settings", "song.mp3"])
        self.assertEqual(args.rest, ["-psn_0_123", "song.mp3"])


class RunTest(unittest.TestCase):
    """run(): --language zapisuje język interfejsu, --settings każe rozwinąć menu po starcie."""

    def test_run_with_hub_arguments(self):
        import tempfile
        from pathlib import Path
        from unittest import mock

        from tlumacz import app as app_module
        from tlumacz.settings import load_settings

        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "s.json"
            with mock.patch("tlumacz.settings.settings_file", lambda: path), \
                    mock.patch.object(app_module, "TranslatorApp") as app_cls:
                app_module.run(["--language", "pl", "--settings"])
                self.assertEqual(load_settings(path).language, "pl")
                app_cls.assert_called_once_with(open_settings=True)
                app_cls.return_value.run.assert_called_once()
                app_module.run([])
                app_cls.assert_called_with(open_settings=False)


if __name__ == "__main__":
    unittest.main()
