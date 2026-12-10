<div align="center">

# 🌐 Tłumacz pod skrótem

**Zaznacz tekst w dowolnej aplikacji, wciśnij skrót — tłumaczenie pojawi się obok kursora.**

Dla pojedynczych słów dostajesz też definicję ze słownika.
Działa na macOS i Windowsie, siedzi cicho w pasku menu / zasobniku.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![macOS](https://img.shields.io/badge/macOS-Quartz%20%2B%20Carbon-000000?logo=apple&logoColor=white)
![Windows](https://img.shields.io/badge/Windows-WinAPI-0078D6?logo=windows&logoColor=white)
![MyMemory](https://img.shields.io/badge/MyMemory-tłumaczenia-2EA44F)
![Wiktionary](https://img.shields.io/badge/Wiktionary-definicje-6B7280)
![tests](https://github.com/SmileyyPK/tlumacz/actions/workflows/tests.yml/badge.svg)

</div>

---

## ✨ Co potrafi

| | Funkcja | Opis |
|---|---|---|
| ⌨️ | **Skrót z każdego miejsca** | `⌃⌘T` na macOS, `Ctrl+Alt+T` na Windowsie — w przeglądarce, PDF-ie, Wordzie, Discordzie… |
| 💬 | **Dymek przy kursorze** | Tłumaczenie pojawia się tam, gdzie patrzysz; nie wychodzi poza ekran. |
| 🔄 | **W obie strony** | Angielski → polski, a polski → angielski — jeden skrót, język wykrywany automatycznie. |
| 📖 | **Definicje słów** | Zaznaczysz jedno słowo? Dostajesz część mowy i do 3 znaczeń z Wiktionary. |
| 📋 | **Twój schowek jest bezpieczny** | Program na chwilę kopiuje zaznaczenie, a potem przywraca to, co miałeś w schowku. |
| 🌍 | **7 języków docelowych** | Polski, angielski, niemiecki, hiszpański, francuski, włoski, ukraiński — wybierasz w menu. |
| 🆓 | **Bez kluczy i kont** | Darmowe API MyMemory i Wiktionary — instalujesz i działa. |

## 🖼️ Jak to wygląda

```
          zaznaczony tekst▏
                          ↖ kursor
            ╭──────────────────────────────────────────╮
            │ EN → PL                         Tłumacz. │
            │ serendipity                              │
            │ szczęśliwy traf                          │
            │ ──────────────────────────────────────── │
            │ rzeczownik                               │
            │ 01  The phenomenon of making an          │
            │     unplanned, fortunate discovery…      │
            │ ──────────────────────────────────────── │
            │ [ Kopiuj ]               [ Zamknij esc ] │
            ╰──────────────────────────────────────────╯
```

Dymek ma ten sam wygląd co strona [smileyypk.github.io](https://smileyypk.github.io): czarna karta,
czerwony akcent, czcionki Space Grotesk i JetBrains Mono (dołączone do programu).

## 📥 Pobierz

Gotowe wersje, bez instalowania Pythona ani Xcode, są w [Releases](https://github.com/SmileyyPK/tlumacz/releases/latest) i na stronie [smileyypk.github.io](https://smileyypk.github.io):

| System | Plik |
|---|---|
| macOS – Apple Silicon (M1 i nowsze) | [Tlumacz-macOS-AppleSilicon.zip](https://github.com/SmileyyPK/tlumacz/releases/latest/download/Tlumacz-macOS-AppleSilicon.zip) |
| macOS – Intel | [Tlumacz-macOS-Intel.zip](https://github.com/SmileyyPK/tlumacz/releases/latest/download/Tlumacz-macOS-Intel.zip) |
| Windows 10/11 | [Tlumacz-Windows.exe](https://github.com/SmileyyPK/tlumacz/releases/latest/download/Tlumacz-Windows.exe) |

Aplikacje nie są podpisane płatnym certyfikatem Apple ani Microsoft, więc przy pierwszym uruchomieniu system zapyta o zgodę: na macOS **Ustawienia systemowe → Prywatność i ochrona → Otwórz mimo to**, na Windows **Więcej informacji → Uruchom mimo to**. Na macOS pobrana aplikacja poprosi też o dostęp w **Dostępności** (do kopiowania zaznaczenia).

## 🚀 Instalacja

**macOS** — Python 3.10+ z Tk (`brew install python-tk@3.12`):

```bash
git clone https://github.com/SmileyyPK/tlumacz.git
cd tlumacz
python3.12 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m tlumacz
```

> 🔐 **Jednorazowa zgoda na macOS.** Żeby skopiować zaznaczenie, program musi „wcisnąć” ⌘C,
> a na to macOS wymaga zgody: **Ustawienia systemowe → Prywatność i ochrona → Dostępność** —
> włącz aplikację, z której uruchamiasz tłumacza (Terminal, iTerm, VS Code…).
> Przy pierwszym użyciu skrótu system sam o to zapyta. Po włączeniu uruchom tłumacza ponownie.

**Windows** — Python 3.10+ z [python.org](https://www.python.org/downloads/):

```powershell
git clone https://github.com/SmileyyPK/tlumacz.git
cd tlumacz
py -3.12 -m venv .venv; .venv\Scripts\activate
pip install -r requirements.txt
pythonw -m tlumacz
```

`pythonw` uruchamia program bez okna konsoli — zostaje tylko ikonka w zasobniku.

## 🛠️ Użycie

1. Zaznacz tekst gdziekolwiek.
2. Wciśnij **`⌃⌘T`** (macOS) albo **`Ctrl+Alt+T`** (Windows).
3. Czytaj. **Esc** (albo **Zamknij**) zamyka dymek i wraca do Twojej aplikacji, **Kopiuj** wkleja tłumaczenie do schowka.

W pasku menu (🌐) albo w zasobniku (**Tł**) zmienisz język docelowy, wyłączysz definicje
i zamkniesz program. Ustawienia zapisują się w `~/.tlumacz/settings.json`.

## ⚙️ Jak to działa

```
 skrót  ─▶  zapamiętaj schowek  ─▶  „wciśnij” ⌘C / Ctrl+C  ─▶  czekaj na zmianę schowka
                                                                       │
 dymek ◀─  MyMemory (+ Wiktionary)  ◀─  przywróć stary schowek  ◀──────┘
```

- **Skrót globalny.** macOS: Carbon `RegisterEventHotKey` przez `ctypes` — rezerwuje jedną
  kombinację. Windows: WinAPI `RegisterHotKey` w osobnym wątku z pętlą `GetMessage`.
- **Zaznaczenie z dowolnej aplikacji.** Nie ma jednego API „daj mi zaznaczony tekst”, więc
  robimy to, co człowiek: kopiujemy. Najpierw czekamy, aż puścisz klawisze skrótu (inaczej
  aplikacja dostałaby `Ctrl+Alt+C`), potem symulujemy kopiowanie — `CGEventPost` na macOS,
  `SendInput` na Windowsie — i obserwujemy licznik schowka (`changeCount` /
  `GetClipboardSequenceNumber`).
- **Schowek wraca na miejsce.** Przed kopiowaniem zapisujemy wszystkie formaty ze schowka
  (tekst, RTF, HTML, obrazki), a po odczytaniu zaznaczenia odtwarzamy je.
- **Wątki.** Kopiowanie i zapytania do sieci idą w tle; okno dostaje wyniki przez kolejkę.
  Nowe wciśnięcie skrótu zastępuje wolne zapytanie — spóźniona odpowiedź nie nadpisze nowej.
- **Język.** MyMemory wykrywa język źródłowy. Jeśli tekst już jest w języku docelowym,
  tłumaczymy na zapasowy (polski ↔ angielski).

## 🧠 Czego się tu nauczysz

- **`ctypes`** — wywoływanie funkcji systemowych (Carbon, WinAPI `SendInput`, `RegisterHotKey`) bez dodatkowych bibliotek.
- **`pyobjc`** — Quartz (zdarzenia klawiatury), AppKit (schowek, pasek menu), zgoda na Dostępność.
- **`requests`** — zapytania do REST API, obsługa błędów i limitów.
- **`tkinter`** — okno bez ramki, pozycjonowanie przy kursorze, obsługa fokusu.
- **`threading` + `queue`** — praca w tle bez zamrażania interfejsu.
- **Kod wieloplatformowy** — wspólna logika i osobne implementacje dla macOS i Windows.

## 📁 Struktura projektu

```
tlumacz/
├── __main__.py         # start
├── app.py              # łączy wszystko: skrót → zaznaczenie → tłumaczenie → dymek
├── popup.py            # dymek przy kursorze (tkinter)
├── fonts.py            # czcionki strony dla Tk (rejestrowane tylko dla procesu)
├── assets/fonts/       # Space Grotesk + JetBrains Mono (licencja OFL)
├── translate.py        # MyMemory: tłumaczenie + wykrywanie języka
├── dictionary.py       # Wiktionary: definicje słów
├── settings.py         # ~/.tlumacz/settings.json
├── hotkey/             # skrót globalny: Carbon (macOS) / RegisterHotKey (Windows)
├── selection/          # kopiowanie zaznaczenia i przywracanie schowka
│   ├── base.py         #   wspólny algorytm
│   ├── _macos.py       #   Quartz + NSPasteboard
│   └── _windows.py     #   SendInput + pywin32
└── tray/               # pasek menu (NSStatusItem) / zasobnik (pystray)
tests/                  # 30 testów; GitHub Actions uruchamia je na macOS i Windowsie
```

## 🧪 Testy

```bash
python -m unittest -v
```

W CI na Windowsie test otwiera prawdziwe pole tekstowe, zaznacza w nim tekst, wysyła
`Ctrl+C` przez `SendInput` i sprawdza, że schowek wrócił do poprzedniej zawartości.

## 🔒 Prywatność

Zaznaczony tekst jest wysyłany do darmowych serwisów **MyMemory** (tłumaczenie) i **Wiktionary**
(definicje). Nie tłumacz w ten sposób haseł, danych osobowych ani poufnych dokumentów.
Program nie zapisuje historii tłumaczeń.

## ⚠️ Ograniczenia

- Darmowe MyMemory ma limit ok. **5000 znaków dziennie**; jedno zapytanie to maks. 500 znaków.
- Na Windowsie programy uruchomione „jako administrator” nie przyjmują symulowanego `Ctrl+C`.
- Definicje pochodzą z angielskiej Wiktionary — dla polskich słów znaczenia są po angielsku.

## 📄 Licencja

MIT – możesz używać, zmieniać i rozpowszechniać ten kod, jeśli zostawisz informację o autorze. Pełna treść jest w pliku [LICENSE](LICENSE).

Czcionki [Space Grotesk](https://github.com/floriankarsten/space-grotesk) i [JetBrains Mono](https://github.com/JetBrains/JetBrainsMono) w `tlumacz/assets/fonts/` są na licencji SIL Open Font License 1.1 (pliki `OFL-*.txt` obok czcionek).
