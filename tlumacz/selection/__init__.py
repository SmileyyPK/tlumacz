"""Pobieranie zaznaczonego tekstu z dowolnej aplikacji."""

import sys

from .base import PermissionNeeded, SelectionGrabber

if sys.platform == "darwin":
    from ._macos import MacBackend as SystemBackend
elif sys.platform == "win32":
    from ._windows import WindowsBackend as SystemBackend
else:
    raise ImportError("Tłumacz działa na macOS i Windowsie.")


def default_grabber() -> SelectionGrabber:
    return SelectionGrabber(SystemBackend())


__all__ = ["PermissionNeeded", "SelectionGrabber", "default_grabber"]
