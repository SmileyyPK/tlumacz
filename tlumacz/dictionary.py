"""Definicje pojedynczych słów z Wiktionary (REST API, bez klucza)."""

from __future__ import annotations

from dataclasses import dataclass
from html.parser import HTMLParser
from typing import Optional
from urllib.parse import quote

import requests

from .i18n import has, t
from .translate import USER_AGENT

API_URL = "https://en.wiktionary.org/api/rest_v1/page/definition/"


def part_of_speech(name: str) -> str:
    """„Noun” z Wiktionary → „noun” / „rzeczownik” w języku interfejsu (teksty w i18n.py)."""
    return t(f"pos.{name}") if has(f"pos.{name}") else name.lower()


@dataclass(frozen=True)
class Definition:
    part_of_speech: str
    meanings: tuple  # kilka pierwszych znaczeń


class _TextOnly(HTMLParser):
    """Wiktionary zwraca HTML z linkami — zostawiamy sam tekst."""

    def __init__(self) -> None:
        super().__init__()
        self.parts: list[str] = []

    def handle_data(self, data: str) -> None:
        self.parts.append(data)


def strip_html(html: str) -> str:
    parser = _TextOnly()
    parser.feed(html)
    return " ".join("".join(parser.parts).split())


def is_single_word(text: str) -> bool:
    word = text.strip()
    return 0 < len(word) <= 40 and " " not in word and any(ch.isalpha() for ch in word)


def define(
    word: str,
    lang: str,
    limit: int = 3,
    session: Optional[requests.Session] = None,
) -> list[Definition]:
    """Zwraca definicje słowa w danym języku. Pusta lista, gdy nic nie ma (to nie błąd)."""
    session = session or requests.Session()
    word = word.strip().strip(".,!?;:\"'()[]")
    try:
        response = session.get(API_URL + quote(word), headers={"User-Agent": USER_AGENT}, timeout=10)
        if response.status_code == 404 and word != word.lower():
            response = session.get(API_URL + quote(word.lower()), headers={"User-Agent": USER_AGENT}, timeout=10)
        if response.status_code != 200:
            return []
        entries = response.json().get(lang, [])
    except (requests.RequestException, ValueError):
        return []

    result = []
    for entry in entries:
        meanings = [strip_html(d.get("definition", "")) for d in entry.get("definitions", [])]
        meanings = [m for m in meanings if m][:limit]
        if meanings:
            pos = entry.get("partOfSpeech", "")
            result.append(Definition(part_of_speech(pos), tuple(meanings)))
    return result[:2]
