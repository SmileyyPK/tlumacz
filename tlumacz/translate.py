"""Tłumaczenie przez darmowe API MyMemory (bez klucza, limit ok. 5000 znaków dziennie)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

import requests

API_URL = "https://api.mymemory.translated.net/get"
USER_AGENT = "tlumacz-skrot/1.0 (python-requests)"
MAX_CHARS = 500  # tyle przyjmuje MyMemory w jednym zapytaniu

LANGUAGES = {
    "pl": "Polski",
    "en": "English",
    "de": "Deutsch",
    "es": "Español",
    "fr": "Français",
    "it": "Italiano",
    "uk": "Українська",
}


class TranslationError(Exception):
    """Nie udało się przetłumaczyć (brak sieci, limit, błąd serwisu)."""


class SameLanguage(TranslationError):
    """Tekst już jest w języku docelowym."""


@dataclass(frozen=True)
class Translation:
    source_text: str
    text: str
    source_lang: str
    target_lang: str


def _request(text: str, source: str, target: str, session: requests.Session) -> dict:
    try:
        response = session.get(
            API_URL,
            params={"q": text, "langpair": f"{source}|{target}"},
            headers={"User-Agent": USER_AGENT},
            timeout=10,
        )
        response.raise_for_status()
        data = response.json()
    except requests.RequestException as error:
        raise TranslationError("Brak połączenia z serwisem tłumaczeń.") from error
    except ValueError as error:
        raise TranslationError("Serwis tłumaczeń zwrócił dziwną odpowiedź.") from error

    if data.get("quotaFinished"):
        raise TranslationError("Wyczerpano dzienny limit darmowych tłumaczeń. Spróbuj jutro.")
    details = str(data.get("responseDetails") or "")
    if "DISTINCT LANGUAGES" in details.upper():
        raise SameLanguage(details)
    if int(data.get("responseStatus", 0)) != 200:
        raise TranslationError(str(data.get("responseDetails") or "Serwis tłumaczeń odmówił."))
    return data["responseData"]


def _tidy(text: str) -> str:
    """MyMemory lubi dodawać spację przed ! ? . , — poprawiamy to."""
    for mark in "!?.,:;":
        text = text.replace(f" {mark}", mark)
    return text.strip()


def translate(
    text: str,
    target: str = "pl",
    fallback: str = "en",
    session: Optional[requests.Session] = None,
) -> Translation:
    """Tłumaczy na `target`. Jeśli tekst już jest w języku `target`, tłumaczy na `fallback`.

    Dzięki temu jeden skrót działa w obie strony: angielski -> polski, polski -> angielski.
    """
    text = " ".join(text.split())[:MAX_CHARS]
    if not text:
        raise TranslationError("Nic nie zaznaczono.")
    session = session or requests.Session()

    try:
        data = _request(text, "autodetect", target, session)
        source = (data.get("detectedLanguage") or "").split("-")[0].lower() or "?"
    except SameLanguage:
        source = target
    if source == target:
        target = fallback
        data = _request(text, source, target, session)
    return Translation(text, _tidy(data.get("translatedText", "")), source, target)
