"""Ustawienia w ~/.tlumacz/settings.json."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path

from .translate import LANGUAGES

SETTINGS_FILE = Path.home() / ".tlumacz" / "settings.json"


@dataclass
class Settings:
    target: str = "pl"  # na jaki język tłumaczyć
    fallback: str = "en"  # gdy tekst już jest w języku docelowym
    definitions: bool = True  # pokazywać definicje pojedynczych słów

    def save(self, path: Path = SETTINGS_FILE) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(asdict(self), indent=2), encoding="utf-8")

    def set_target(self, code: str) -> None:
        if code not in LANGUAGES:
            raise ValueError(code)
        self.target = code
        # Przy tłumaczeniu na angielski zapasowym językiem jest polski — i odwrotnie.
        self.fallback = "pl" if code == "en" else "en"


def load_settings(path: Path = SETTINGS_FILE) -> Settings:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return Settings()
    known = {k: v for k, v in data.items() if k in Settings.__dataclass_fields__}
    settings = Settings(**known)
    if settings.target not in LANGUAGES:
        settings.target = "pl"
    return settings
