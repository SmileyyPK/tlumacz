"""macOS: ⌘C przez Quartz (CGEvent) i schowek przez NSPasteboard.

Symulowanie klawiszy wymaga zgody w Ustawieniach systemowych →
Prywatność i ochrona → Dostępność. Bez niej macOS po cichu odrzuca zdarzenia.
"""

from __future__ import annotations

import time
from typing import Optional

from AppKit import NSPasteboard, NSPasteboardItem, NSPasteboardTypeString
from ApplicationServices import AXIsProcessTrustedWithOptions, kAXTrustedCheckOptionPrompt
from Quartz import (
    CGEventCreateKeyboardEvent,
    CGEventPost,
    CGEventSetFlags,
    CGEventSourceFlagsState,
    kCGEventFlagMaskAlternate,
    kCGEventFlagMaskCommand,
    kCGEventFlagMaskControl,
    kCGEventFlagMaskShift,
    kCGEventSourceStateCombinedSessionState,
    kCGHIDEventTap,
)

from .base import PermissionNeeded

KEY_C = 0x08
MODIFIERS = kCGEventFlagMaskCommand | kCGEventFlagMaskControl | kCGEventFlagMaskAlternate | kCGEventFlagMaskShift


def is_trusted(prompt: bool = False) -> bool:
    """Czy mamy zgodę na Dostępność? prompt=True otwiera systemowe okno z prośbą."""
    return bool(AXIsProcessTrustedWithOptions({kAXTrustedCheckOptionPrompt: prompt}))


class MacBackend:
    def __init__(self, board: Optional[NSPasteboard] = None) -> None:
        self.board = board or NSPasteboard.generalPasteboard()

    def ensure_permission(self) -> None:
        if not is_trusted(prompt=True):
            raise PermissionNeeded(
                "Daj zgodę w Ustawieniach systemowych → Prywatność i ochrona → Dostępność "
                "(dla Terminala lub Pythona), a potem uruchom tłumacza ponownie."
            )

    def wait_for_modifiers_release(self, timeout: float) -> None:
        deadline = time.monotonic() + timeout
        while CGEventSourceFlagsState(kCGEventSourceStateCombinedSessionState) & MODIFIERS:
            if time.monotonic() > deadline:
                break
            time.sleep(0.01)

    def change_count(self) -> int:
        return int(self.board.changeCount())

    def snapshot(self) -> list:
        """Kopia wszystkich elementów schowka ze wszystkimi typami (tekst, RTF, obrazki…)."""
        saved = []
        for item in self.board.pasteboardItems() or []:
            types = {}
            for kind in item.types():
                data = item.dataForType_(kind)
                if data is not None:
                    types[kind] = data
            saved.append(types)
        return saved

    def restore(self, saved: list) -> None:
        self.board.clearContents()
        items = []
        for types in saved:
            item = NSPasteboardItem.alloc().init()
            for kind, data in types.items():
                item.setData_forType_(data, kind)
            items.append(item)
        if items:
            self.board.writeObjects_(items)

    def read_text(self) -> Optional[str]:
        text = self.board.stringForType_(NSPasteboardTypeString)
        return str(text) if text else None

    def press_copy(self) -> None:
        for key_down in (True, False):
            event = CGEventCreateKeyboardEvent(None, KEY_C, key_down)
            # Ustawiamy same ⌘ — nawet jeśli ktoś wciąż trzyma ⌃ ze skrótu.
            CGEventSetFlags(event, kCGEventFlagMaskCommand)
            CGEventPost(kCGHIDEventTap, event)
