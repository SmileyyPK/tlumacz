"""Punkt startowy wersji do pobrania (PyInstaller)."""
import os
import sys

from tlumacz.i18n import t

if sys.platform not in ("darwin", "win32"):
    sys.exit(t("app.unsupported"))

from tlumacz.app import run

if os.environ.get("SMOKE_TEST"):  # CI: czy spakowana aplikacja ma wszystkie moduły
    import tkinter

    import tlumacz.hotkey  # noqa: F401
    import tlumacz.selection  # noqa: F401
    import tlumacz.tray  # noqa: F401
    import tlumacz.updates  # noqa: F401
    import certifi

    from tlumacz.fonts import FONT_DIR, load_fonts

    print("Tcl/Tk", tkinter.Tcl().eval("info patchlevel"))
    if not os.path.exists(certifi.where()):
        sys.exit("Brak certyfikatów certifi (sprawdzanie aktualizacji)")
    fonts = sorted(path.name for path in FONT_DIR.glob("*.ttf"))
    if not fonts:
        sys.exit(f"Brak czcionek w paczce: {FONT_DIR}")
    print("Czcionki:", ", ".join(fonts), "(zarejestrowane)" if load_fonts() else "(systemowe zamienniki)")
    sys.exit(0)

run()
