"""Aplikacja działająca w tle: skrót -> zaznaczenie -> tłumaczenie -> dymek przy kursorze."""

from __future__ import annotations

import queue
import threading
import tkinter as tk
from typing import Callable, Optional

from .dictionary import define, is_single_word
from .fonts import load_fonts
from .hotkey import GlobalHotkey, HotkeyError
from .popup import Bubble
from .selection import PermissionNeeded, default_grabber
from .settings import load_settings
from .translate import TranslationError, translate
from .tray import FocusKeeper, Tray


class TranslatorApp:
    def __init__(self) -> None:
        load_fonts()  # Space Grotesk + JetBrains Mono — przed utworzeniem okna
        self.root = tk.Tk()
        self.root.withdraw()  # główne okno jest niewidoczne — pokazujemy tylko dymki
        self.settings = load_settings()
        self.grabber = default_grabber()
        self.focus = FocusKeeper()
        self.bubble: Optional[Bubble] = None
        self._tasks: "queue.Queue[Callable[[], None]]" = queue.Queue()
        self._grabbing = False  # w trakcie kopiowania zaznaczenia nie zaczynamy drugiego
        self._request = 0  # numer ostatniego zapytania — spóźnione odpowiedzi odrzucamy

        self.hotkey = GlobalHotkey(lambda: self.call_soon(self.translate_selection))
        self.hotkey_label = self.hotkey.label
        self.tray = Tray(self)

    # ---------- wątki ----------

    def call_soon(self, func: Callable[[], None]) -> None:
        """Skrót (Windows), zasobnik i wątek sieciowy wrzucają tu zadania dla okna."""
        self._tasks.put(func)

    def _pump(self) -> None:
        while True:
            try:
                self._tasks.get_nowait()()
            except queue.Empty:
                break
        self.root.after(50, self._pump)

    # ---------- tłumaczenie ----------

    def translate_selection(self) -> None:
        if self._grabbing:
            return
        self._grabbing = True
        self._request += 1
        self._close_bubble(go_back=False)
        self.focus.remember()
        x, y = self.root.winfo_pointerxy()
        # Kopiowanie i sieć trwają — robimy je w tle, żeby skrót i menu dalej reagowały.
        threading.Thread(target=self._work, args=(self._request, x, y), daemon=True).start()

    def _on_main(self, request: int, func: Callable[[], None]) -> None:
        """Wykonaj w wątku okna, ale tylko jeśli w międzyczasie nie wciśnięto skrótu ponownie."""
        self.call_soon(lambda: func() if request == self._request else None)

    def _work(self, request: int, x: int, y: int) -> None:
        try:
            try:
                text = self.grabber.grab()
            finally:
                self.call_soon(self._grab_finished)
            if not text:
                hint = f"Najpierw zaznacz tekst, a potem wciśnij {self.hotkey_label}."
                self._on_main(request, lambda: self._new_bubble(x, y).show_error(hint, title="Brak zaznaczenia"))
                return

            self._on_main(request, lambda: self._new_bubble(x, y).show_loading(text))
            settings = self.settings
            result = translate(text, settings.target, settings.fallback)
            definitions = []
            if settings.definitions and is_single_word(text):
                definitions = define(text, result.source_lang)
            self._on_main(request, lambda: self._update(lambda b: b.show_result(result, definitions)))
        except (PermissionNeeded, TranslationError) as error:
            message = str(error)
            self._on_main(request, lambda: self._show_error(x, y, message))
        except Exception as error:  # niech dymek powie, co poszło nie tak, zamiast milczeć
            message = f"{type(error).__name__}: {error}"
            self._on_main(request, lambda: self._show_error(x, y, message))

    def _grab_finished(self) -> None:
        self._grabbing = False

    def _show_error(self, x: int, y: int, message: str) -> None:
        if self.bubble is not None and self.bubble.winfo_exists():
            self._update(lambda b: b.show_error(message))
        else:
            self._new_bubble(x, y).show_error(message)

    # ---------- dymek ----------

    def _new_bubble(self, x: int, y: int) -> Bubble:
        self._close_bubble(go_back=False)
        self.focus.activate_self()
        self.bubble = Bubble(self.root, x, y, on_close=self._on_bubble_closed)
        return self.bubble

    def _update(self, change: Callable[[Bubble], None]) -> None:
        if self.bubble is not None and self.bubble.winfo_exists():
            self.focus.activate_self()
            change(self.bubble)

    def _on_bubble_closed(self, by_user: bool) -> None:
        self.bubble = None
        if by_user:  # Esc albo Kopiuj — wracamy tam, gdzie był użytkownik
            self.focus.go_back()

    def _close_bubble(self, go_back: bool) -> None:
        if self.bubble is not None:
            self.bubble.close(by_user=go_back)

    # ---------- ustawienia (z menu) ----------

    def target_language(self) -> str:
        return self.settings.target

    def set_target_language(self, code: str) -> None:
        self.settings.set_target(code)
        self.settings.save()
        self.tray.refresh()

    def definitions_enabled(self) -> bool:
        return self.settings.definitions

    def toggle_definitions(self) -> None:
        self.settings.definitions = not self.settings.definitions
        self.settings.save()
        self.tray.refresh()

    # ---------- start / koniec ----------

    def run(self) -> None:
        try:
            self.hotkey.start()
        except HotkeyError as error:
            print(f"⚠️  {error}")
            self.hotkey_label = "menu w zasobniku"
        self.tray.start()
        self.root.after(50, self._pump)
        print(f"Tłumacz działa w tle. Zaznacz tekst i wciśnij {self.hotkey_label}.")
        try:
            self.root.mainloop()
        finally:
            self.hotkey.stop()
            self.tray.stop()

    def quit(self) -> None:
        self.root.quit()


def run() -> None:
    TranslatorApp().run()
