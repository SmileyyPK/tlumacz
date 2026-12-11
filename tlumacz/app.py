"""Aplikacja działająca w tle: skrót -> zaznaczenie -> tłumaczenie -> dymek przy kursorze."""

from __future__ import annotations

import queue
import sys
import threading
import tkinter as tk
import webbrowser
from typing import Callable, Optional

from . import APP_NAME, REPO, __version__, autostart, i18n, updates
from .dictionary import define, is_single_word
from .fonts import load_fonts
from .i18n import t
from .hotkey import GlobalHotkey, HotkeyError
from .hub import parse as parse_hub_args
from .popup import Bubble
from .selection import PermissionNeeded, default_grabber
from .settings import load_settings
from .translate import TranslationError, translate
from .tray import FocusKeeper, Tray

UPDATE_EVERY_MS = 24 * 60 * 60 * 1000  # Tłumacz działa w tle całymi dniami — sprawdzamy raz na dobę


class TranslatorApp:
    def __init__(self, open_settings: bool = False) -> None:
        load_fonts()  # Space Grotesk + JetBrains Mono — przed utworzeniem okna
        self.root = tk.Tk()
        self.root.withdraw()  # główne okno jest niewidoczne — pokazujemy tylko dymki
        self.settings = load_settings()
        i18n.set_language(self.settings.language)
        self.grabber = default_grabber()
        self.focus = FocusKeeper()
        self.bubble: Optional[Bubble] = None
        self._tasks: "queue.Queue[Callable[[], None]]" = queue.Queue()
        self._grabbing = False  # w trakcie kopiowania zaznaczenia nie zaczynamy drugiego
        self._request = 0  # numer ostatniego zapytania — spóźnione odpowiedzi odrzucamy
        self.update_release: Optional[updates.Release] = None
        self._update_announced = ""  # o tej wersji już raz powiedzieliśmy dymkiem
        self._hotkey_failed = False  # skrót zajęty — zostaje tylko menu
        self.open_settings = open_settings  # SmileyyHub --settings: po starcie rozwijamy menu z ustawieniami

        self.hotkey = GlobalHotkey(lambda: self.call_soon(self.translate_selection))
        self.tray = Tray(self)

    @property
    def hotkey_label(self) -> str:
        return t("app.hotkey_fallback") if self._hotkey_failed else self.hotkey.label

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
                hint = t("app.no_selection", hotkey=self.hotkey_label)
                title = t("app.no_selection_title")
                self._on_main(request, lambda: self._new_bubble(x, y).show_error(hint, title=title))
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

    def ui_language(self) -> str:
        return self.settings.language

    def set_ui_language(self, code: str) -> None:
        """Język interfejsu: menu przebudowuje się od razu, nowe dymki mówią już w nowym języku."""
        self.settings.set_language(code)
        self.settings.save()
        i18n.set_language(code)
        self.tray.refresh()

    def login_available(self) -> bool:
        return autostart.available()

    def login_enabled(self) -> bool:
        return autostart.is_enabled()

    def toggle_login(self) -> None:
        try:
            autostart.set_enabled(not autostart.is_enabled())
        except OSError as error:
            self._notice_bubble(manual=True).show_error(str(error.strerror or error),
                                                        title=t("app.login_title"))
        self.tray.refresh()

    # ---------- aktualizacje (z menu i raz na dobę) ----------

    def update_menu_title(self) -> str:
        if self.update_release:
            return t("app.update_download", version=self.update_release.version)
        return t("app.update_check", version=__version__)

    def update_clicked(self) -> None:
        if self.update_release:
            self._download_update()
        else:
            self.check_updates(manual=True)

    def check_updates(self, manual: bool = False) -> None:
        updates.check_in_background(
            REPO, APP_NAME, __version__,
            lambda found, error: self.call_soon(lambda: self._update_checked(found, error, manual)))

    def _update_checked(self, found: Optional[updates.Release], error: Optional[str], manual: bool) -> None:
        if not manual:
            self.root.after(UPDATE_EVERY_MS, self.check_updates)
        if found:
            self.update_release = found
            self.tray.refresh()
        if self._grabbing or (self.bubble is not None and self.bubble.winfo_exists() and not manual):
            return  # nie zasłaniamy tłumaczenia — nowa wersja i tak czeka w menu
        if found and (manual or found.version != self._update_announced):
            self._update_announced = found.version
            self._notice_bubble(manual).show_update(found.version, self._download_update)
        elif manual:
            title = t("app.update_failed") if error else t("app.up_to_date_title")
            self._notice_bubble(manual).show_notice(title, error or t("app.up_to_date", version=__version__))

    def _notice_bubble(self, manual: bool) -> Bubble:
        if manual:  # kliknięto w menu: dymek przy kursorze
            x, y = self.root.winfo_pointerxy()
        else:  # sprawdzenie w tle: prawy górny róg ekranu
            x, y = self.root.winfo_screenwidth(), 40
        return self._new_bubble(x, y)

    def _download_update(self) -> None:
        if self.update_release:
            webbrowser.open(self.update_release.download_url)

    # ---------- start / koniec ----------

    def run(self) -> None:
        autostart.refresh()  # aplikację przeniesiono? poprawiamy ścieżkę w autostarcie
        try:
            self.hotkey.start()
        except HotkeyError as error:
            print(f"⚠️  {error}")
            self._hotkey_failed = True
        self.tray.start()
        if self.open_settings:
            self.root.after(700, self.tray.show_menu)
        self.root.after(50, self._pump)
        if updates.auto_check_allowed():
            self.root.after(5000, self.check_updates)
        print(t("app.running", hotkey=self.hotkey_label))
        try:
            self.root.mainloop()
        finally:
            self.hotkey.stop()
            self.tray.stop()

    def quit(self) -> None:
        self.root.quit()


def run(argv: Optional[list] = None) -> None:
    hub = parse_hub_args(sys.argv[1:] if argv is None else argv)  # SmileyyHub: --settings, --language
    if hub.language:
        settings = load_settings()
        settings.set_language(hub.language)
        try:
            settings.save()
        except OSError as error:
            print(f"⚠️  {error}")
    TranslatorApp(open_settings=hub.settings).run()
