"""Ikonka w pasku menu (macOS) albo w zasobniku (Windows)."""

import sys

from ..i18n import t

if sys.platform == "darwin":
    from ._macos import FocusKeeper, Tray
elif sys.platform == "win32":
    from ._windows import FocusKeeper, Tray
else:
    raise ImportError(t("app.unsupported"))

__all__ = ["FocusKeeper", "Tray"]
