"""Uruchamianie: python -m tlumacz"""

import sys

from .i18n import t

if sys.platform not in ("darwin", "win32"):
    sys.exit(t("app.unsupported"))

from .app import run

if __name__ == "__main__":
    run()
