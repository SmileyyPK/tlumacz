"""Ikonka w pasku menu macOS (NSStatusItem przez pyobjc).

Tkinter na macOS prowadzi zwykłą pętlę zdarzeń Cocoa, więc menu działa bez
osobnego wątku, a akcje wykonują się w wątku okna.
"""

from __future__ import annotations

from typing import Callable

import objc
from AppKit import (
    NSApplication,
    NSApplicationActivationPolicyAccessory,
    NSImage,
    NSMenu,
    NSMenuItem,
    NSObject,
    NSStatusBar,
    NSVariableStatusItemLength,
    NSWorkspace,
)

from ..i18n import UI_LANGUAGES, t
from ..translate import LANGUAGES
from .base import TrayActions


class _MenuTarget(NSObject):
    """Obiekt Objective-C, który przekazuje kliknięcia w menu do funkcji Pythona."""

    def initWithCallbacks_(self, callbacks):
        self = objc.super(_MenuTarget, self).init()
        if self is not None:
            self.callbacks = callbacks
        return self

    def clicked_(self, sender):
        self.callbacks[sender.tag()]()

    def menuNeedsUpdate_(self, menu):
        self.refresh()


class Tray:
    def __init__(self, actions: TrayActions) -> None:
        self.actions = actions
        self._callbacks: list[Callable[[], None]] = []
        self._language_items: dict[str, NSMenuItem] = {}
        self._ui_language_items: dict[str, NSMenuItem] = {}
        self._titled: list[tuple[NSMenuItem, Callable[[], str]]] = []  # pozycje z tekstem zależnym od języka

    def _item(self, title: str, callback: Callable[[], None], key: str = "") -> NSMenuItem:
        item = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(title, "clicked:", key)
        item.setTarget_(self._target)
        item.setTag_(len(self._callbacks))
        self._callbacks.append(callback)
        return item

    def _titled_item(self, title: Callable[[], str], callback: Callable[[], None], key: str = "") -> NSMenuItem:
        item = self._item(title(), callback, key)
        self._titled.append((item, title))
        return item

    def _submenu(self, title: Callable[[], str], submenu: NSMenu) -> NSMenuItem:
        parent = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(title(), None, "")
        parent.setSubmenu_(submenu)
        self._titled.append((parent, title))
        return parent

    def start(self) -> None:
        app = NSApplication.sharedApplication()
        # Bez ikony w Docku — tłumacz żyje tylko w pasku menu.
        app.setActivationPolicy_(NSApplicationActivationPolicyAccessory)

        self._target = _MenuTarget.alloc().initWithCallbacks_(self._callbacks)
        self._target.refresh = self.refresh
        menu = NSMenu.alloc().init()
        menu.setDelegate_(self._target)

        a = self.actions
        menu.addItem_(self._titled_item(lambda: t("menu.translate", hotkey=a.hotkey_label), a.translate_selection))
        menu.addItem_(NSMenuItem.separatorItem())

        languages = NSMenu.alloc().init()
        for code, name in LANGUAGES.items():
            item = self._item(name, lambda code=code: a.set_target_language(code))
            self._language_items[code] = item
            languages.addItem_(item)
        menu.addItem_(self._submenu(lambda: t("menu.target"), languages))

        self._definitions_item = self._titled_item(lambda: t("menu.definitions"), a.toggle_definitions)
        menu.addItem_(self._definitions_item)
        self._login_item = self._titled_item(lambda: t("menu.login"), a.toggle_login)
        menu.addItem_(self._login_item)

        ui_languages = NSMenu.alloc().init()  # język interfejsu: English / Polski
        for code, name in UI_LANGUAGES.items():
            item = self._item(name, lambda code=code: a.set_ui_language(code))
            self._ui_language_items[code] = item
            ui_languages.addItem_(item)
        menu.addItem_(self._submenu(lambda: t("menu.language"), ui_languages))
        menu.addItem_(NSMenuItem.separatorItem())
        self._update_item = self._item(a.update_menu_title(), a.update_clicked)
        menu.addItem_(self._update_item)
        menu.addItem_(self._titled_item(lambda: t("menu.quit"), a.quit, "q"))

        self._status = NSStatusBar.systemStatusBar().statusItemWithLength_(NSVariableStatusItemLength)
        icon = NSImage.imageWithSystemSymbolName_accessibilityDescription_("character.bubble", "Tłumacz")
        if icon is not None:
            icon.setTemplate_(True)  # sam dopasuje kolor do jasnego/ciemnego paska
            self._status.button().setImage_(icon)
        else:
            self._status.button().setTitle_("Tł")
        self._status.setMenu_(menu)
        self.refresh()

    def refresh(self) -> None:
        """Zaznacza ✓ przy aktualnych opcjach i odświeża teksty (przed każdym otwarciem menu)."""
        if not hasattr(self, "_definitions_item"):
            return  # menu jeszcze nie powstało
        current = self.actions.target_language()
        for code, item in self._language_items.items():
            item.setState_(1 if code == current else 0)
        ui_language = self.actions.ui_language()
        for code, item in self._ui_language_items.items():
            item.setState_(1 if code == ui_language else 0)
        for item, title in self._titled:
            item.setTitle_(title())
        self._definitions_item.setState_(1 if self.actions.definitions_enabled() else 0)
        self._login_item.setState_(1 if self.actions.login_enabled() else 0)
        self._update_item.setTitle_(self.actions.update_menu_title())

    def show_menu(self) -> None:
        """SmileyyHub --settings: ustawienia są w tym menu, więc rozwijamy je jak po kliknięciu ikonki."""
        if getattr(self, "_status", None) is not None:
            NSApplication.sharedApplication().activateIgnoringOtherApps_(True)
            self._status.button().performClick_(None)

    def stop(self) -> None:
        if getattr(self, "_status", None) is not None:
            NSStatusBar.systemStatusBar().removeStatusItem_(self._status)
            self._status = None


class FocusKeeper:
    """Pamięta aplikację, w której był użytkownik, żeby po zamknięciu dymka do niej wrócić."""

    def __init__(self) -> None:
        self._previous = None

    def remember(self) -> None:
        self._previous = NSWorkspace.sharedWorkspace().frontmostApplication()

    def activate_self(self) -> None:
        NSApplication.sharedApplication().activateIgnoringOtherApps_(True)

    def go_back(self) -> None:
        if self._previous is not None:
            self._previous.activateWithOptions_(0)
            self._previous = None
