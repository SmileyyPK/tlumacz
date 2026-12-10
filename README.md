<p align="center">
  <img src="assets/icon.svg" width="128" height="128" alt="Ikona Tłumacza">
</p>

<h1 align="center">Tłumacz</h1>

<p align="center">
  <b>Zaznacz tekst w dowolnej aplikacji, wciśnij skrót, a tłumaczenie pojawi się obok kursora.</b><br>
  Dla pojedynczych słów dostajesz też definicję ze słownika. Działa na macOS i Windowsie, z paska menu albo zasobnika.
</p>

<p align="center">
  <a href="https://github.com/SmileyyPK/tlumacz/releases/latest"><img src="https://img.shields.io/github/v/release/SmileyyPK/tlumacz?label=wydanie&color=ff2a3d" alt="Najnowsze wydanie"></a>
  <img src="https://img.shields.io/badge/macOS-Apple%20Silicon%20%2B%20Intel-111?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/Windows-10%20%7C%2011-0078D6?logo=windows&logoColor=white" alt="Windows 10 i 11">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/MyMemory-tłumaczenia-2EA44F" alt="MyMemory">
  <img src="https://img.shields.io/badge/Wiktionary-definicje-6B7280" alt="Wiktionary">
  <a href="https://github.com/SmileyyPK/tlumacz/actions/workflows/tests.yml"><img src="https://github.com/SmileyyPK/tlumacz/actions/workflows/tests.yml/badge.svg" alt="Testy"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/licencja-MIT-blue" alt="Licencja MIT"></a>
</p>

<p align="center">
  <a href="https://smileyypk.github.io/"><b>smileyypk.github.io</b></a> · wszystkie moje aplikacje w jednym miejscu
</p>

---

## W skrócie

| macOS | Windows | Co się dzieje |
|:---:|:---:|---|
| **⌃⌘T** | **Ctrl+Alt+T** | Zaznaczony tekst jest **tłumaczony**, a wynik pojawia się w dymku przy kursorze. |
| **Esc** | **Esc** | Dymek się zamyka i wracasz do swojej aplikacji. |
| **Kopiuj** | **Kopiuj** | Tłumaczenie trafia do schowka. |

Język wykrywa się sam (angielski → polski, polski → angielski), a to, co miałeś w schowku, wraca na miejsce.
Nie trzeba żadnego konta ani klucza API.

## Spis treści

- [Funkcje](#funkcje)
- [Jak to wygląda](#jak-to-wygląda)
- [Pobierz](#-pobierz)
- [Pierwsze uruchomienie](#pierwsze-uruchomienie)
- [Jak używać](#jak-używać)
- [Prywatność](#prywatność)
- [Ograniczenia i rozwiązywanie problemów](#ograniczenia-i-rozwiązywanie-problemów)
- [Budowanie ze źródeł](#budowanie-ze-źródeł)
- [Jak to działa (architektura)](#jak-to-działa-architektura)
- [Wydawanie nowej wersji](#wydawanie-nowej-wersji)
- [Odinstalowanie](#odinstalowanie)
- [Licencja](#licencja)

## Funkcje

| | Funkcja | Opis |
|---|---|---|
| ⌨️ | **Skrót z każdego miejsca** | `⌃⌘T` na macOS, `Ctrl+Alt+T` na Windowsie: w przeglądarce, PDF-ie, Wordzie, Discordzie… |
| 💬 | **Dymek przy kursorze** | Tłumaczenie pojawia się tam, gdzie patrzysz, i nie wychodzi poza ekran. |
| 🔄 | **W obie strony** | Angielski → polski i polski → angielski jednym skrótem. Język wykrywa się automatycznie. |
| 📖 | **Definicje słów** | Przy jednym słowie dostajesz część mowy i do 3 znaczeń z Wiktionary. |
| 📋 | **Schowek jest bezpieczny** | Program na chwilę kopiuje zaznaczenie, a potem przywraca to, co miałeś w schowku. |
| 🌍 | **7 języków docelowych** | Polski, angielski, niemiecki, hiszpański, francuski, włoski, ukraiński (wybór w menu). |
| 🔔 | **Powiadomienie o aktualizacji** | Przy starcie i raz na dobę sprawdza na GitHubie, czy jest nowa wersja. Gdy jest, pokazuje dymek z przyciskiem **Pobierz**, a w menu pojawia się **Pobierz nową wersję**. |
| 🚀 | **Start przy logowaniu** | Jedna pozycja w menu. Po zalogowaniu Tłumacz czeka w pasku menu / zasobniku. |
| 🆓 | **Bez kluczy i kont** | Darmowe API MyMemory i Wiktionary. Instalujesz i działa. |

## Jak to wygląda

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

Dymek wygląda jak strona [smileyypk.github.io](https://smileyypk.github.io): czarna karta, czerwony akcent,
czcionki Space Grotesk i JetBrains Mono (dołączone do programu).

## 📥 Pobierz

Gotowe wersje, bez instalowania Pythona, są w [Releases](https://github.com/SmileyyPK/tlumacz/releases/latest)
i na stronie [smileyypk.github.io](https://smileyypk.github.io):

| System | Plik |
|---|---|
| macOS – Apple Silicon (M1 i nowsze) | [Tlumacz-macOS-AppleSilicon.zip](https://github.com/SmileyyPK/tlumacz/releases/latest/download/Tlumacz-macOS-AppleSilicon.zip) |
| macOS – Intel | [Tlumacz-macOS-Intel.zip](https://github.com/SmileyyPK/tlumacz/releases/latest/download/Tlumacz-macOS-Intel.zip) |
| Windows 10 i 11 | [Tlumacz-Windows.exe](https://github.com/SmileyyPK/tlumacz/releases/latest/download/Tlumacz-Windows.exe) |

## Pierwsze uruchomienie

1. **Ostrzeżenie systemu.** Aplikacja nie jest podpisana płatnym certyfikatem, więc za pierwszym razem:
   na macOS **Ustawienia systemowe → Prywatność i ochrona → Otwórz mimo to**, na Windowsie
   **Więcej informacji → Uruchom mimo to**.
2. **macOS: zgoda na Dostępność.** Żeby skopiować zaznaczenie, program musi „wcisnąć” ⌘C, a na to macOS wymaga
   zgody. Przy pierwszym użyciu skrótu system sam o nią zapyta: **Ustawienia systemowe → Prywatność i ochrona →
   Dostępność** → włącz **Tłumacz**, a potem uruchom go ponownie.
3. W pasku menu (🌐) albo w zasobniku obok zegara (**Tł**) pojawi się ikona. Okna głównego nie ma.
4. **Start razem z systemem:** w menu zaznacz **Uruchamiaj przy logowaniu**.

> Na Windowsie żadne zgody nie są potrzebne.

## Jak używać

1. Zaznacz tekst gdziekolwiek.
2. Wciśnij **`⌃⌘T`** (macOS) albo **`Ctrl+Alt+T`** (Windows).
3. Czytaj. **Esc** (albo **Zamknij**) zamyka dymek i wraca do Twojej aplikacji, **Kopiuj** kopiuje tłumaczenie.

**Menu** (🌐 w pasku menu, **Tł** w zasobniku): **Przetłumacz zaznaczenie**, **Tłumacz na** (7 języków),
**Definicje pojedynczych słów** (włącz/wyłącz), **Uruchamiaj przy logowaniu**, **Sprawdź aktualizacje** (albo **Pobierz nową wersję**, gdy jest),
**Zakończ**. Ustawienia zapisują się w `~/.tlumacz/settings.json`.

## Prywatność

- 🌐 **Zaznaczony tekst jest wysyłany** do darmowych serwisów **MyMemory** (tłumaczenie) i **Wiktionary**
  (definicje), i tylko wtedy, gdy wciśniesz skrót. Nie tłumacz w ten sposób haseł, danych osobowych ani poufnych
  dokumentów.
- 🔔 **Sprawdzanie aktualizacji:** jedno zapytanie do `api.github.com` o najnowsze wydanie, bez żadnych Twoich
  danych. Automatyczne sprawdzanie wyłączysz zmienną środowiskową `SMILEYY_NO_UPDATE_CHECK=1`.
- 📝 **Bez historii.** Program nie zapisuje tłumaczeń.
- 📋 **Schowek wraca na miejsce:** wszystkie formaty (tekst, RTF, HTML, obrazki) są przywracane po odczytaniu zaznaczenia.

## Ograniczenia i rozwiązywanie problemów

- **Limit:** darmowe MyMemory ma limit ok. **5000 znaków dziennie**, a jedno zapytanie to maks. 500 znaków.
- **Windows:** programy uruchomione „jako administrator” nie przyjmują symulowanego `Ctrl+C`.
- **Definicje** pochodzą z angielskiej Wiktionary, więc dla polskich słów znaczenia są po angielsku.
- **macOS: „Brak zaznaczenia” mimo zaznaczonego tekstu.** Sprawdź zgodę w **Dostępności**. Po jej włączeniu
  uruchom Tłumacza ponownie. Przy wersji ze źródeł zgodę dostaje aplikacja, z której go uruchamiasz
  (Terminal, iTerm, VS Code…).
- **Skrót nie działa:** inny program mógł zająć tę samą kombinację.
- **Nie startuje po zalogowaniu:** po przeniesieniu aplikacji (np. do **Aplikacji**) uruchom ją raz ręcznie,
  a sama poprawi zapisaną ścieżkę. Na macOS sprawdź też **Ustawienia systemowe → Ogólne → Rzeczy otwierane
  podczas logowania** („Pozwól w tle”). Na Windowsie opcja działa tylko w wersji `.exe`.

## Budowanie ze źródeł

**macOS:** Python 3.10+ z Tk (`brew install python-tk@3.12`):

```bash
git clone https://github.com/SmileyyPK/tlumacz.git
cd tlumacz
python3.12 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m tlumacz
```

**Windows:** Python 3.10+ z [python.org](https://www.python.org/downloads/):

```powershell
git clone https://github.com/SmileyyPK/tlumacz.git
cd tlumacz
py -3.12 -m venv .venv; .venv\Scripts\activate
pip install -r requirements.txt
pythonw -m tlumacz
```

`pythonw` uruchamia program bez okna konsoli. Wersja do pobrania: `pip install pyinstaller` i
`python packaging/build.py`.

**Testy (30):**

```bash
python -m unittest -v
```

W CI na Windowsie test otwiera prawdziwe pole tekstowe, zaznacza w nim tekst, wysyła `Ctrl+C` przez `SendInput`
i sprawdza, że schowek wrócił do poprzedniej zawartości.

## Jak to działa (architektura)

```
tlumacz/
├── __main__.py         // start
├── app.py              // skrót → zaznaczenie → tłumaczenie → dymek
├── popup.py            // dymek przy kursorze (tkinter)
├── fonts.py            // czcionki strony dla Tk (rejestrowane tylko dla procesu)
├── translate.py        // MyMemory: tłumaczenie + wykrywanie języka
├── dictionary.py       // Wiktionary: definicje słów
├── settings.py         // ~/.tlumacz/settings.json
├── updates.py          // sprawdzanie aktualizacji (GitHub Releases)
├── autostart.py        // start przy logowaniu: LaunchAgent (macOS), klucz Run (Windows)
├── hotkey/             // skrót globalny: Carbon (macOS) / RegisterHotKey (Windows)
├── selection/          // kopiowanie zaznaczenia i przywracanie schowka
│   ├── base.py         //   wspólny algorytm
│   ├── _macos.py       //   Quartz + NSPasteboard
│   └── _windows.py     //   SendInput + pywin32
└── tray/               // pasek menu (NSStatusItem) / zasobnik (pystray)
```

```
 skrót  ─▶  zapamiętaj schowek  ─▶  „wciśnij” ⌘C / Ctrl+C  ─▶  czekaj na zmianę schowka
                                                                       │
 dymek ◀─  MyMemory (+ Wiktionary)  ◀─  przywróć stary schowek  ◀──────┘
```

**Skrót globalny.** macOS: Carbon `RegisterEventHotKey` przez `ctypes` (rezerwuje jedną kombinację).
Windows: WinAPI `RegisterHotKey` w osobnym wątku z pętlą `GetMessage`.

**Zaznaczenie z dowolnej aplikacji.** Nie ma jednego API „daj mi zaznaczony tekst”, więc program robi to, co
człowiek: kopiuje. Najpierw czeka, aż puścisz klawisze skrótu (inaczej aplikacja dostałaby `Ctrl+Alt+C`),
potem symuluje kopiowanie (`CGEventPost` na macOS, `SendInput` na Windowsie) i obserwuje licznik schowka
(`changeCount` / `GetClipboardSequenceNumber`).

**Wątki.** Kopiowanie i zapytania do sieci idą w tle, a okno dostaje wyniki przez kolejkę. Nowe wciśnięcie
skrótu zastępuje wolne zapytanie, więc spóźniona odpowiedź nie nadpisze nowej.

**Aktualizacje.** `updates.py` w tle pobiera `releases/latest` z API GitHuba i porównuje numer wersji z tagiem,
z którego zbudowano aplikację. Dymek o nowej wersji nie zasłoni tłumaczenia: wtedy nowa wersja czeka tylko
w menu. Uruchomiony ze źródeł Tłumacz sprawdza aktualizacje tylko z menu.

**Start przy logowaniu.** Na macOS `autostart.py` zapisuje agenta
`~/Library/LaunchAgents/pl.smileyy.tlumacz.plist`, na Windowsie ścieżkę do `.exe` w kluczu
`HKCU\Software\Microsoft\Windows\CurrentVersion\Run`. Bez uprawnień administratora. Przy każdym starcie
Tłumacz sprawdza, czy zapisana ścieżka wciąż jest aktualna.

**Język.** MyMemory wykrywa język źródłowy. Jeśli tekst już jest w języku docelowym, Tłumacz tłumaczy na
zapasowy (polski ↔ angielski).

## Wydawanie nowej wersji

Workflow [`release.yml`](.github/workflows/release.yml) buduje wersje na macOS (Apple Silicon i Intel)
i Windows, testuje spakowaną aplikację i publikuje pliki w Releases:

```bash
git tag v1.1.1
git push --tags
```

## Odinstalowanie

1. Menu (🌐 / **Tł**) → odznacz **Uruchamiaj przy logowaniu**, potem **Zakończ**.
2. Usuń `Tlumacz.app` z **Aplikacji** albo plik `Tlumacz-Windows.exe`.
3. Usuń ustawienia: folder `~/.tlumacz` (na Windowsie `%USERPROFILE%\.tlumacz`).
4. macOS: opcjonalnie usuń aplikację z listy w **Prywatność i ochrona → Dostępność**.

## Licencja

[MIT](LICENSE): możesz używać, zmieniać i rozpowszechniać ten kod, jeśli zostawisz informację o autorze.

Czcionki [Space Grotesk](https://github.com/floriankarsten/space-grotesk) i
[JetBrains Mono](https://github.com/JetBrains/JetBrainsMono) w `tlumacz/assets/fonts/` są na licencji
SIL Open Font License 1.1 (pliki `OFL-*.txt` obok czcionek).

---

<p align="center">Zrobione przez <a href="https://smileyypk.github.io">Smileyy</a> · więcej aplikacji na <a href="https://smileyypk.github.io">smileyypk.github.io</a></p>
