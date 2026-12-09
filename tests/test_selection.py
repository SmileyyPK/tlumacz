import os
import sys
import unittest

from tlumacz.selection.base import PermissionNeeded, SelectionGrabber


class FakeBackend:
    """Udaje system: schowek w pamięci i aplikację, która reaguje (albo nie) na Kopiuj."""

    def __init__(self, selected=None, clipboard="stare", lazy=False, allowed=True):
        self.selected, self.clipboard, self.lazy, self.allowed = selected, clipboard, lazy, allowed
        self.count = 0
        self.restored = False
        self.modifiers_waited = False
        self._reads = 0

    def ensure_permission(self):
        if not self.allowed:
            raise PermissionNeeded("brak zgody")

    def wait_for_modifiers_release(self, timeout):
        self.modifiers_waited = True

    def change_count(self):
        return self.count

    def snapshot(self):
        return self.clipboard

    def restore(self, saved):
        self.clipboard = saved
        self.count += 1
        self.restored = True

    def read_text(self):
        self._reads += 1
        if self.lazy and self._reads < 3:
            return None  # aplikacja jeszcze nie dopisała tekstu
        return self.clipboard

    def press_copy(self):
        if self.selected is not None:
            self.clipboard = self.selected
            self.count += 1


class GrabberTest(unittest.TestCase):
    def test_returns_selection_and_restores_clipboard(self) -> None:
        backend = FakeBackend(selected="  serendipity \n")
        self.assertEqual(SelectionGrabber(backend).grab(), "serendipity")
        self.assertTrue(backend.modifiers_waited)
        self.assertEqual(backend.clipboard, "stare")

    def test_nothing_selected(self) -> None:
        backend = FakeBackend(selected=None)
        self.assertIsNone(SelectionGrabber(backend).grab(timeout=0.1))
        self.assertFalse(backend.restored)

    def test_app_that_writes_text_late(self) -> None:
        backend = FakeBackend(selected="późno", lazy=True)
        self.assertEqual(SelectionGrabber(backend).grab(), "późno")

    def test_permission(self) -> None:
        with self.assertRaises(PermissionNeeded):
            SelectionGrabber(FakeBackend(allowed=False)).grab()


@unittest.skipUnless(sys.platform == "darwin", "tylko macOS")
class MacSnapshotTest(unittest.TestCase):
    def test_snapshot_restore_keeps_all_types(self) -> None:
        from AppKit import NSPasteboard
        from Foundation import NSData

        from tlumacz.selection._macos import MacBackend

        board = NSPasteboard.pasteboardWithUniqueName()
        try:
            board.declareTypes_owner_(["public.utf8-plain-text", "public.rtf"], None)
            board.setString_forType_("oryginał", "public.utf8-plain-text")
            rtf = b"{\\rtf1 oryginal}"
            board.setData_forType_(NSData.dataWithBytes_length_(rtf, len(rtf)), "public.rtf")

            backend = MacBackend(board)
            saved = backend.snapshot()
            board.clearContents()
            board.setString_forType_("zaznaczenie", "public.utf8-plain-text")
            self.assertEqual(backend.read_text(), "zaznaczenie")

            backend.restore(saved)
            self.assertEqual(backend.read_text(), "oryginał")
            self.assertEqual(bytes(board.dataForType_("public.rtf")), rtf)
        finally:
            board.releaseGlobally()


RUN_WINDOWS = sys.platform == "win32" and (os.environ.get("CI") or os.environ.get("TLUMACZ_REAL_CLIPBOARD"))


@unittest.skipUnless(RUN_WINDOWS, "tylko Windows (CI lub TLUMACZ_REAL_CLIPBOARD=1)")
class WindowsSelectionTest(unittest.TestCase):
    def test_copies_selection_from_real_window_and_restores_clipboard(self) -> None:
        import tkinter as tk

        import win32clipboard as wcb
        import win32con

        from tlumacz.selection._windows import WindowsBackend

        wcb.OpenClipboard()
        wcb.EmptyClipboard()
        wcb.SetClipboardText("oryginał", win32con.CF_UNICODETEXT)
        wcb.CloseClipboard()

        root = tk.Tk()
        entry = tk.Entry(root)
        entry.insert(0, "zaznaczony tekst")
        entry.pack()
        root.lift()
        root.attributes("-topmost", True)
        root.focus_force()
        entry.focus_force()
        entry.select_range(0, "end")
        root.update()

        result = {}

        def run():
            # Tk musi przetwarzać zdarzenia, żeby obsłużyć Ctrl+C — grab w wątku.
            import threading

            def worker():
                result["text"] = SelectionGrabber(WindowsBackend()).grab(timeout=2)

            thread = threading.Thread(target=worker)
            thread.start()
            while thread.is_alive():
                root.update()
                thread.join(0.01)

        run()
        root.destroy()
        self.assertEqual(result["text"], "zaznaczony tekst")
        self.assertEqual(WindowsBackend().read_text(), "oryginał")


if __name__ == "__main__":
    unittest.main()
