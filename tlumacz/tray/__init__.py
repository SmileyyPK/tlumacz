"""Ikonka w pasku menu (macOS) albo w zasobniku (Windows)."""

import sys

if sys.platform == "darwin":
    from ._macos import FocusKeeper, Tray
elif sys.platform == "win32":
    from ._windows import FocusKeeper, Tray
else:
    raise ImportError("Tłumacz działa na macOS i Windowsie.")

__all__ = ["FocusKeeper", "Tray"]
