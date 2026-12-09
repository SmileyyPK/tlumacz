"""Punkt startowy wersji do pobrania (PyInstaller)."""
import os
import sys

if sys.platform not in ("darwin", "win32"):
    sys.exit("Tłumacz działa na macOS i Windowsie.")

from tlumacz.app import run

if os.environ.get("SMOKE_TEST"):  # CI: czy spakowana aplikacja ma wszystkie moduły
    import tkinter

    import tlumacz.hotkey  # noqa: F401
    import tlumacz.selection  # noqa: F401
    import tlumacz.tray  # noqa: F401

    print("Tcl/Tk", tkinter.Tcl().eval("info patchlevel"))
    sys.exit(0)

run()
