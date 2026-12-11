"""Skrót klawiszowy działający w całym systemie — uruchamia tłumaczenie zaznaczenia."""

import sys

from ..i18n import t
from .base import HotkeyError

if sys.platform == "darwin":
    from ._macos import GlobalHotkey
elif sys.platform == "win32":
    from ._windows import GlobalHotkey
else:
    raise ImportError(t("err.hotkey_unsupported"))

__all__ = ["GlobalHotkey", "HotkeyError"]
