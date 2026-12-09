"""Odczyt zaznaczonego tekstu z dowolnej aplikacji — część wspólna.

Systemy nie dają jednego „pobierz zaznaczenie” dla wszystkich programów, więc robimy
to, co zrobiłby człowiek: wciskamy Kopiuj, czytamy schowek i oddajemy poprzednią
zawartość schowka, żeby użytkownik niczego nie stracił.
"""

from __future__ import annotations

import time
from typing import Any, Optional, Protocol


class PermissionNeeded(Exception):
    """System nie pozwala symulować klawiszy (macOS: brak zgody na Dostępność)."""


class Backend(Protocol):
    def ensure_permission(self) -> None: ...
    def wait_for_modifiers_release(self, timeout: float) -> None: ...
    def change_count(self) -> int: ...
    def snapshot(self) -> Any: ...
    def restore(self, saved: Any) -> None: ...
    def read_text(self) -> Optional[str]: ...
    def press_copy(self) -> None: ...


class SelectionGrabber:
    def __init__(self, backend: Backend) -> None:
        self.backend = backend

    def grab(self, timeout: float = 0.8) -> Optional[str]:
        """Zwraca zaznaczony tekst albo None, gdy nic nie jest zaznaczone."""
        b = self.backend
        b.ensure_permission()
        # Użytkownik wciąż trzyma ⌃⌘ / Ctrl+Alt ze skrótu — inaczej aplikacja dostałaby np. Ctrl+Alt+C.
        b.wait_for_modifiers_release(0.6)

        before = b.change_count()
        saved = b.snapshot()
        b.press_copy()

        text: Optional[str] = None
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            # Część aplikacji najpierw czyści schowek, a tekst dokłada chwilę później.
            if b.change_count() != before:
                text = b.read_text()
                if text:
                    break
            time.sleep(0.02)

        if b.change_count() != before:
            b.restore(saved)
        if text and text.strip():
            return text.strip()
        return None
