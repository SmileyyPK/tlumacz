"""Ikonka w zasobniku systemowym Windows (pystray).

pystray ma własną pętlę komunikatów, więc działa w osobnym wątku. Kliknięcia
przekazujemy do okna przez call_soon — tkinter nie lubi innych wątków.
"""

from __future__ import annotations

import threading

import pystray
from PIL import Image, ImageDraw, ImageFont

from ..fonts import FONT_DIR
from ..translate import LANGUAGES
from .base import TrayActions


def _icon_image(size: int = 64) -> Image.Image:
    """Czerwony kafelek z czarnym „Tł” — kolory i czcionka ze strony smileyy."""
    image = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((2, 2, size - 2, size - 2), radius=14, fill="#ff2a3d")
    try:
        font = ImageFont.truetype(str(FONT_DIR / "SpaceGrotesk-Bold.ttf"), 36)
    except OSError:
        try:
            font = ImageFont.truetype("segoeuib.ttf", 30)
        except OSError:
            font = ImageFont.load_default()
    draw.text((size / 2, size / 2), "Tł", fill="#0a0a0a", font=font, anchor="mm")
    return image


class Tray:
    def __init__(self, actions: TrayActions) -> None:
        self.actions = actions
        self._icon = None

    def start(self) -> None:
        a = self.actions
        soon = a.call_soon

        def language_item(code: str, name: str) -> pystray.MenuItem:
            return pystray.MenuItem(
                name,
                lambda: soon(lambda: a.set_target_language(code)),
                checked=lambda _item: a.target_language() == code,
                radio=True,
            )

        menu = pystray.Menu(
            pystray.MenuItem(f"Przetłumacz zaznaczenie   {a.hotkey_label}",
                             lambda: soon(a.translate_selection), default=True),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("Tłumacz na", pystray.Menu(*(language_item(c, n) for c, n in LANGUAGES.items()))),
            pystray.MenuItem("Definicje pojedynczych słów", lambda: soon(a.toggle_definitions),
                             checked=lambda _item: a.definitions_enabled()),
            # tylko w wersji .exe — z Pythona nie ma czego wpisać do autostartu
            pystray.MenuItem("Uruchamiaj przy logowaniu", lambda: soon(a.toggle_login),
                             checked=lambda _item: a.login_enabled(), enabled=lambda _item: a.login_available()),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem(lambda _item: a.update_menu_title(), lambda: soon(a.update_clicked)),
            pystray.MenuItem("Zakończ", lambda: soon(a.quit)),
        )
        self._icon = pystray.Icon("tlumacz", _icon_image(), f"Tłumacz ({a.hotkey_label})", menu)
        threading.Thread(target=self._icon.run, name="tray", daemon=True).start()

    def refresh(self) -> None:
        if self._icon is not None:
            self._icon.update_menu()

    def stop(self) -> None:
        if self._icon is not None:
            self._icon.stop()
            self._icon = None


class FocusKeeper:
    """Na Windowsie po zamknięciu dymka system sam wraca do poprzedniego okna."""

    def remember(self) -> None:
        pass

    def activate_self(self) -> None:
        pass

    def go_back(self) -> None:
        pass
