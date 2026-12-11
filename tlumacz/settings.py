"""Ustawienia w ~/.tlumacz/settings.json."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Optional

from . import i18n
from .translate import LANGUAGES


def settings_file() -> Path:
    """Liczone przy każdym użyciu (nie przy imporcie) — testy mogą podmienić katalog domowy."""
    return Path.home() / ".tlumacz" / "settings.json"


@dataclass
class Settings:
    target: str = "pl"  # na jaki język tłumaczyć
    fallback: str = "en"  # gdy tekst już jest w języku docelowym
    definitions: bool = True  # pokazywać definicje pojedynczych słów
    language: str = i18n.DEFAULT  # język interfejsu (en/pl) — osobny od języków tłumaczenia

    def save(self, path: Optional[Path] = None) -> None:
        path = path or settings_file()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(asdict(self), indent=2), encoding="utf-8")

    def set_target(self, code: str) -> None:
        if code not in LANGUAGES:
            raise ValueError(code)
        self.target = code
        # Przy tłumaczeniu na angielski zapasowym językiem jest polski — i odwrotnie.
        self.fallback = "pl" if code == "en" else "en"

    def set_language(self, code: str) -> None:
        if code not in i18n.UI_LANGUAGES:
            raise ValueError(code)
        self.language = code


def load_settings(path: Optional[Path] = None) -> Settings:
    path = path or settings_file()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return Settings()
    known = {k: v for k, v in data.items() if k in Settings.__dataclass_fields__}
    settings = Settings(**known)
    if settings.target not in LANGUAGES:
        settings.target = "pl"
    settings.language = i18n.normalize(settings.language)  # stary plik bez „language” → angielski
    return settings
