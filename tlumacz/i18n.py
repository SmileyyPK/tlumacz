"""Teksty interfejsu po angielsku (domyślnie) i po polsku.

Język interfejsu to osobne ustawienie (`language` w settings.json) — nie ma nic wspólnego
z językami tłumaczenia. Bez zapisanego ustawienia aplikacja mówi po angielsku.
"""

from __future__ import annotations

DEFAULT = "en"
UI_LANGUAGES = {"en": "English", "pl": "Polski"}

STRINGS: dict[str, dict[str, str]] = {
    "en": {
        # dymek
        "popup.translating": "TRANSLATING",
        "popup.error": "ERROR",
        "popup.hint": "HINT",
        "popup.update": "UPDATE",
        "popup.failed": "Something went wrong",
        "popup.copy": "Copy",
        "popup.close": "Close",
        "popup.new_version": "New version {version}",
        "popup.update_text": "Download it and replace the current app. Your settings stay.",
        "popup.download": "Download",
        "popup.later": "Later",
        # aplikacja
        "app.no_selection_title": "Nothing selected",
        "app.no_selection": "Select some text first, then press {hotkey}.",
        "app.login_title": "Launch at login",
        "app.update_download": "Download new version {version}…",
        "app.update_check": "Check for updates (v{version})…",
        "app.update_failed": "Couldn't check",
        "app.up_to_date_title": "You're up to date",
        "app.up_to_date": "Tłumacz {version} is the latest version.",
        "app.hotkey_fallback": "the menu bar / tray menu",
        "app.running": "Tłumacz is running in the background. Select text and press {hotkey}.",
        "app.unsupported": "Tłumacz runs on macOS and Windows.",
        # menu w pasku / zasobniku
        "menu.translate": "Translate selection   {hotkey}",
        "menu.target": "Translate to",
        "menu.definitions": "Single-word definitions",
        "menu.login": "Launch at login",
        "menu.language": "Language",
        "menu.quit": "Quit",
        "menu.tooltip": "Tłumacz ({hotkey})",
        # błędy
        "err.offline": "Can't reach the translation service.",
        "err.bad_response": "The translation service sent an unexpected response.",
        "err.quota": "The daily limit of free translations is used up. Try again tomorrow.",
        "err.refused": "The translation service refused the request.",
        "err.empty": "Nothing selected.",
        "err.permission": "Allow access in System Settings → Privacy & Security → Accessibility "
                          "(for Terminal or Python), then start the translator again.",
        "err.sendinput": "SendInput failed (error {code}).",
        "err.clipboard_busy": "The clipboard is in use by another program.",
        "err.hotkey_handler": "Couldn't install the shortcut handler (code {code}).",
        "err.hotkey_taken_mac": "The shortcut {hotkey} is taken by another app (code {code}).",
        "err.hotkey_taken_win": "The shortcut {hotkey} is taken by another program (error {code}).",
        "err.hotkey_unsupported": "The global shortcut works on macOS and Windows.",
        # aktualizacje
        "upd.no_release": "There's no release on GitHub yet.",
        "upd.rate_limited": "GitHub is limiting requests right now. Try again later.",
        "upd.http": "GitHub responded with error {code}.",
        "upd.offline": "Can't reach GitHub. Check your internet connection.",
        "upd.no_version": "GitHub returned a release without a version number.",
        "upd.failed": "Couldn't check for updates ({error}).",
        # części mowy (definicje z Wiktionary)
        "pos.Noun": "noun",
        "pos.Verb": "verb",
        "pos.Adjective": "adjective",
        "pos.Adverb": "adverb",
        "pos.Pronoun": "pronoun",
        "pos.Preposition": "preposition",
        "pos.Conjunction": "conjunction",
        "pos.Interjection": "interjection",
        "pos.Numeral": "numeral",
    },
    "pl": {
        "popup.translating": "TŁUMACZĘ",
        "popup.error": "BŁĄD",
        "popup.hint": "PODPOWIEDŹ",
        "popup.update": "AKTUALIZACJA",
        "popup.failed": "Nie udało się",
        "popup.copy": "Kopiuj",
        "popup.close": "Zamknij",
        "popup.new_version": "Nowa wersja {version}",
        "popup.update_text": "Pobierz ją i zastąp obecną aplikację. Ustawienia zostaną.",
        "popup.download": "Pobierz",
        "popup.later": "Później",
        "app.no_selection_title": "Brak zaznaczenia",
        "app.no_selection": "Najpierw zaznacz tekst, a potem wciśnij {hotkey}.",
        "app.login_title": "Start przy logowaniu",
        "app.update_download": "Pobierz nową wersję {version}…",
        "app.update_check": "Sprawdź aktualizacje (v{version})…",
        "app.update_failed": "Nie udało się sprawdzić",
        "app.up_to_date_title": "Masz najnowszą wersję",
        "app.up_to_date": "Tłumacz {version} jest aktualny.",
        "app.hotkey_fallback": "menu w zasobniku",
        "app.running": "Tłumacz działa w tle. Zaznacz tekst i wciśnij {hotkey}.",
        "app.unsupported": "Tłumacz działa na macOS i Windowsie.",
        "menu.translate": "Przetłumacz zaznaczenie   {hotkey}",
        "menu.target": "Tłumacz na",
        "menu.definitions": "Definicje pojedynczych słów",
        "menu.login": "Uruchamiaj przy logowaniu",
        "menu.language": "Język",
        "menu.quit": "Zakończ",
        "menu.tooltip": "Tłumacz ({hotkey})",
        "err.offline": "Brak połączenia z serwisem tłumaczeń.",
        "err.bad_response": "Serwis tłumaczeń zwrócił dziwną odpowiedź.",
        "err.quota": "Wyczerpano dzienny limit darmowych tłumaczeń. Spróbuj jutro.",
        "err.refused": "Serwis tłumaczeń odmówił.",
        "err.empty": "Nic nie zaznaczono.",
        "err.permission": "Daj zgodę w Ustawieniach systemowych → Prywatność i ochrona → Dostępność "
                          "(dla Terminala lub Pythona), a potem uruchom tłumacza ponownie.",
        "err.sendinput": "SendInput nie zadziałał (błąd {code}).",
        "err.clipboard_busy": "Schowek jest zajęty przez inny program.",
        "err.hotkey_handler": "Nie udało się zainstalować obsługi skrótu (kod {code}).",
        "err.hotkey_taken_mac": "Skrót {hotkey} jest zajęty przez inną aplikację (kod {code}).",
        "err.hotkey_taken_win": "Skrót {hotkey} jest zajęty przez inny program (błąd {code}).",
        "err.hotkey_unsupported": "Skrót globalny działa na macOS i Windowsie.",
        "upd.no_release": "Na GitHubie nie ma jeszcze żadnego wydania.",
        "upd.rate_limited": "GitHub chwilowo ograniczył liczbę zapytań. Spróbuj później.",
        "upd.http": "GitHub odpowiedział błędem {code}.",
        "upd.offline": "Brak połączenia z GitHubem. Sprawdź internet.",
        "upd.no_version": "GitHub zwrócił wydanie bez numeru wersji.",
        "upd.failed": "Nie udało się sprawdzić aktualizacji ({error}).",
        "pos.Noun": "rzeczownik",
        "pos.Verb": "czasownik",
        "pos.Adjective": "przymiotnik",
        "pos.Adverb": "przysłówek",
        "pos.Pronoun": "zaimek",
        "pos.Preposition": "przyimek",
        "pos.Conjunction": "spójnik",
        "pos.Interjection": "wykrzyknik",
        "pos.Numeral": "liczebnik",
    },
}

_current = DEFAULT


def normalize(code: object) -> str:
    """Nieznany albo brakujący język → angielski."""
    return code if isinstance(code, str) and code in STRINGS else DEFAULT


def set_language(code: object) -> str:
    global _current
    _current = normalize(code)
    return _current


def get_language() -> str:
    return _current


def has(key: str) -> bool:
    return key in STRINGS[DEFAULT]


def t(key: str, **kwargs: object) -> str:
    """Tekst w bieżącym języku; brakujący klucz bierzemy z angielskiego."""
    text = STRINGS[_current].get(key) or STRINGS[DEFAULT].get(key, key)
    return text.format(**kwargs) if kwargs else text
