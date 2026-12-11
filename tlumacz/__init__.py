"""Tłumacz pod skrótem: zaznacz tekst, wciśnij skrót, zobacz tłumaczenie obok kursora."""

try:  # plik dopisuje packaging/build.py na podstawie tagu wersji
    from ._build_version import VERSION as __version__
except ImportError:
    __version__ = "1.4.0"

REPO = "Tlumacz"  # github.com/SmileyyPK/<REPO>: stąd sprawdzanie aktualizacji
APP_NAME = "Tlumacz"  # nazwa plików w Releases
