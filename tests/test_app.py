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

        from tlumacz.app import TranslatorApp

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
        self.assertEqual(self.texts()[0], "Brak zaznaczenia")

    def test_network_error_is_shown(self) -> None:
        self.app.grabber = FakeGrabber("offline")
        self.app.translate_selection()
        self.pump()
        self.assertEqual(self.texts()[0], "Nie udało się")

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

    def test_escape_closes_bubble(self) -> None:
        self.app.grabber = FakeGrabber("serendipity")
        self.app.translate_selection()
        self.pump()
        self.app.bubble.event_generate("<Escape>")
        self.pump(0.1)
        self.assertIsNone(self.app.bubble)


@unittest.skipUnless(sys.platform == "win32", "tylko Windows")
class WindowsTrayTest(unittest.TestCase):
    def test_icon_image(self) -> None:
        from tlumacz.tray._windows import _icon_image

        self.assertEqual(_icon_image().size, (64, 64))


if __name__ == "__main__":
    unittest.main()
