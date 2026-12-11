import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from tlumacz.dictionary import Definition
from tlumacz.translate import Translation, TranslationError


class FakeGrabber:
    def __init__(self, *texts):
        self.texts = list(texts)

    def grab(self):
        return self.texts.pop(0)


def fake_translate(text, target="pl", fallback="en"):
    if text == "offline":
        raise TranslationError("Brak połączenia z serwisem tłumaczeń.")
    if text == "slow":
        time.sleep(0.5)
    return Translation(text, f"[{target}] {text}", "en", target)


class AppTest(unittest.TestCase):
    def setUp(self) -> None:
        self._home = tempfile.TemporaryDirectory()
        patches = [
            mock.patch.dict(os.environ, {"HOME": self._home.name, "USERPROFILE": self._home.name}),
            mock.patch("tlumacz.app.translate", fake_translate),
            mock.patch("tlumacz.app.define", lambda word, lang: [Definition("rzeczownik", ("znaczenie",))]),
            mock.patch("tlumacz.settings.settings_file", lambda: Path(self._home.name) / "s.json"),
        ]
        for patch in patches:
            patch.start()
            self.addCleanup(patch.stop)

        from tlumacz import i18n
        from tlumacz.app import TranslatorApp

        self.addCleanup(i18n.set_language, "en")
        self.app = TranslatorApp()
        self.app.focus = mock.Mock()  # nie przełączamy aplikacji podczas testów

    def tearDown(self) -> None:
        self.app.root.destroy()
        self._home.cleanup()

    def pump(self, seconds: float = 1.0) -> None:
        deadline = time.monotonic() + seconds
        while time.monotonic() < deadline:
            while not self.app._tasks.empty():
                self.app._tasks.get_nowait()()
            self.app.root.update()
            time.sleep(0.01)

    def texts(self) -> list:
        bubble = self.app.bubble
        return [w.cget("text") for w in bubble.body.winfo_children() if "text" in w.keys()] if bubble else []

    def test_word_shows_translation_and_definition(self) -> None:
        self.app.grabber = FakeGrabber("serendipity")
        self.app.translate_selection()
        self.pump()
        self.assertIn("[pl] serendipity", self.texts())
        self.assertIn("rzeczownik", self.texts())

    def test_sentence_has_no_definitions(self) -> None:
        self.app.grabber = FakeGrabber("two words")
        self.app.translate_selection()
        self.pump()
        self.assertNotIn("rzeczownik", self.texts())

    def test_no_selection_hint(self) -> None:
        self.app.grabber = FakeGrabber(None)
        self.app.translate_selection()
        self.pump()
        self.assertEqual(self.texts()[0], "Nothing selected")

    def test_network_error_is_shown(self) -> None:
        self.app.grabber = FakeGrabber("offline")
        self.app.translate_selection()
        self.pump()
        self.assertEqual(self.texts()[0], "Something went wrong")

    def test_new_press_replaces_slow_request(self) -> None:
        self.app.grabber = FakeGrabber("slow", "fast")
        self.app.translate_selection()
        self.pump(0.1)
        self.app.translate_selection()
        self.pump(1.0)
        self.assertIn("[pl] fast", self.texts())

    def test_language_change_is_saved(self) -> None:
        from tlumacz.settings import load_settings

        self.app.set_target_language("de")
        self.app.grabber = FakeGrabber("hello")
        self.app.translate_selection()
        self.pump()
        self.assertIn("[de] hello", self.texts())
        self.assertEqual(load_settings().target, "de")

    def test_ui_is_english_by_default(self) -> None:
        from tlumacz import i18n

        self.assertEqual(self.app.ui_language(), "en")
        self.assertEqual(i18n.get_language(), "en")

    def test_switching_ui_to_polish_is_immediate_and_saved(self) -> None:
        from tlumacz.settings import load_settings

        self.app.tray = mock.Mock()
        self.app.set_ui_language("pl")
        self.app.tray.refresh.assert_called_once()
        self.assertEqual(load_settings().language, "pl")
        self.assertIn("Sprawdź aktualizacje", self.app.update_menu_title())
        self.app.grabber = FakeGrabber(None)
        self.app.translate_selection()
        self.pump()
        self.assertEqual(self.texts()[0], "Brak zaznaczenia")

    def test_saved_polish_is_used_on_start(self) -> None:
        from tlumacz import i18n
        from tlumacz.app import TranslatorApp
        from tlumacz.settings import Settings

        Settings(language="pl").save()
        app = TranslatorApp()
        self.addCleanup(app.root.destroy)
        self.assertEqual(i18n.get_language(), "pl")
        self.assertIn("Sprawdź aktualizacje", app.update_menu_title())

    def test_escape_closes_bubble(self) -> None:
        self.app.grabber = FakeGrabber("serendipity")
        self.app.translate_selection()
        self.pump()
        self.app.bubble.event_generate("<Escape>")
        self.pump(0.1)
        self.assertIsNone(self.app.bubble)

    def fake_update(self, found=None, error=None):
        def check(repo, app, current, on_result, **kwargs):
            on_result(found, error)
        return mock.patch("tlumacz.app.updates.check_in_background", check)

    def test_manual_update_check_shows_new_version_and_menu_entry(self) -> None:
        from tlumacz.updates import Release

        with self.fake_update(Release("9.0.0", "https://p", "https://d")), \
                mock.patch("tlumacz.app.webbrowser.open") as browser:
            self.app.update_clicked()
            self.pump(0.3)
            self.assertIn("New version 9.0.0", self.texts())
            self.assertEqual(self.app.update_menu_title(), "Download new version 9.0.0…")
            self.app.update_clicked()  # drugie kliknięcie w menu pobiera
            browser.assert_called_once_with("https://d")

    def test_manual_update_check_when_up_to_date(self) -> None:
        with self.fake_update():
            self.app.update_clicked()
            self.pump(0.3)
        self.assertEqual(self.texts()[0], "You're up to date")
        self.assertIn("Check for updates", self.app.update_menu_title())

    def test_background_update_does_not_cover_translation(self) -> None:
        from tlumacz.updates import Release

        self.app.grabber = FakeGrabber("serendipity")
        self.app.translate_selection()
        self.pump()
        with self.fake_update(Release("9.0.0", "https://p", "https://d")):
            self.app.check_updates()
            self.pump(0.3)
        self.assertIn("[pl] serendipity", self.texts())
        self.assertIn("9.0.0", self.app.update_menu_title())

    @unittest.skipUnless(sys.platform == "darwin", "na Windowsie zapis trafiłby do prawdziwego rejestru")
    def test_toggle_login_from_menu(self) -> None:
        from tlumacz import autostart

        self.app.tray = mock.Mock()
        self.assertFalse(self.app.login_enabled())
        self.app.toggle_login()
        self.assertTrue(self.app.login_enabled())
        self.assertTrue(str(autostart.agent_path()).startswith(self._home.name))
        self.app.toggle_login()
        self.assertFalse(self.app.login_enabled())
        self.assertEqual(self.app.tray.refresh.call_count, 2)


@unittest.skipUnless(sys.platform == "win32", "tylko Windows")
class WindowsTrayTest(unittest.TestCase):
    def test_icon_image(self) -> None:
        from tlumacz.tray._windows import _icon_image

        self.assertEqual(_icon_image().size, (64, 64))


if __name__ == "__main__":
    unittest.main()
