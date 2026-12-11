<p align="center">
  <img src="assets/icon.svg" width="128" height="128" alt="Tłumacz icon">
</p>

<h1 align="center">Tłumacz</h1>

<p align="center">
  <b>Select text in any app, press a shortcut, and the translation appears next to your cursor.</b><br>
  For single words you also get a dictionary definition. Works on macOS and Windows, from the menu bar or the system tray.
</p>

<p align="center">
  <a href="https://github.com/SmileyyPK/Tlumacz/releases/latest"><img src="https://img.shields.io/github/v/release/SmileyyPK/Tlumacz?label=release&color=ff2a3d" alt="Latest release"></a>
  <img src="https://img.shields.io/badge/macOS-Apple%20Silicon%20%2B%20Intel-111?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/Windows-10%20%7C%2011-0078D6?logo=windows&logoColor=white" alt="Windows 10 and 11">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/MyMemory-translations-2EA44F" alt="MyMemory">
  <img src="https://img.shields.io/badge/Wiktionary-definitions-6B7280" alt="Wiktionary">
  <a href="https://github.com/SmileyyPK/Tlumacz/actions/workflows/tests.yml"><img src="https://github.com/SmileyyPK/Tlumacz/actions/workflows/tests.yml/badge.svg" alt="Tests"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license"></a>
</p>

<p align="center">
  <a href="https://smileyypk.github.io/"><b>smileyypk.github.io</b></a> · all my apps in one place
</p>

---

## At a glance

| macOS | Windows | What happens |
|:---:|:---:|---|
| **⌃⌘T** | **Ctrl+Alt+T** | The selected text is **translated** and the result appears in a bubble next to the cursor. |
| **Esc** | **Esc** | The bubble closes and you're back in your app. |
| **Copy** | **Copy** | The translation goes to the clipboard. |

The language is detected automatically (English → Polish, Polish → English), and whatever was on your clipboard
is put back. No account or API key needed.

## Contents

- [Features](#-features)
- [What it looks like](#what-it-looks-like)
- [Download](#-download)
- [First launch](#first-launch)
- [How to use](#how-to-use)
- [Settings](#settings)
- [Privacy](#privacy)
- [Limitations and troubleshooting](#limitations-and-troubleshooting)
- [Build from source](#build-from-source)
- [Architecture](#architecture)
- [Releasing a new version](#releasing-a-new-version)
- [Uninstall](#uninstall)
- [License](#license)

## ✨ Features

| | Feature | Description |
|---|---|---|
| ⌨️ | **Shortcut from anywhere** | `⌃⌘T` on macOS, `Ctrl+Alt+T` on Windows: in a browser, PDF, Word, Discord… |
| 💬 | **Bubble at the cursor** | The translation appears where you're looking and never goes off-screen. |
| 🔄 | **Both ways** | English → Polish and Polish → English with one shortcut. The language is detected automatically. |
| 📖 | **Word definitions** | For a single word you get the part of speech and up to 3 meanings from Wiktionary. |
| 📋 | **Your clipboard is safe** | The app briefly copies the selection, then restores what was on your clipboard. |
| 🌍 | **7 target languages** | Polish, English, German, Spanish, French, Italian, Ukrainian (chosen in the menu). |
| 🗣️ | **English or Polish interface** | English by default; switch to Polish in the menu under **Language**. Applied immediately. |
| 🔔 | **Update notification** | Checks GitHub for a new version at startup and once a day. If there is one, it shows a bubble with a **Download** button, and the menu shows **Download new version**. |
| 🚀 | **Launch at login** | One menu item. After you log in, Tłumacz waits in the menu bar / tray. |
| 🆓 | **No keys, no accounts** | Free MyMemory and Wiktionary APIs. Install and go. |

## What it looks like

```
          selected text▏
                       ↖ cursor
            ╭──────────────────────────────────────────╮
            │ EN → PL                         Tłumacz. │
            │ serendipity                              │
            │ szczęśliwy traf                          │
            │ ──────────────────────────────────────── │
            │ noun                                     │
            │ 01  The phenomenon of making an          │
            │     unplanned, fortunate discovery…      │
            │ ──────────────────────────────────────── │
            │ [ Copy ]                   [ Close esc ] │
            ╰──────────────────────────────────────────╯
```

The bubble looks like the [smileyypk.github.io](https://smileyypk.github.io) site: a black card, a red accent,
and the Space Grotesk and JetBrains Mono fonts (bundled with the app).

## 📥 Download

Ready-made builds, no Python needed, are in [Releases](https://github.com/SmileyyPK/Tlumacz/releases/latest)
and on [smileyypk.github.io](https://smileyypk.github.io):

| System | File |
|---|---|
| macOS – Apple Silicon (M1 and newer) | [Tlumacz-macOS-AppleSilicon.zip](https://github.com/SmileyyPK/Tlumacz/releases/latest/download/Tlumacz-macOS-AppleSilicon.zip) |
| macOS – Intel | [Tlumacz-macOS-Intel.zip](https://github.com/SmileyyPK/Tlumacz/releases/latest/download/Tlumacz-macOS-Intel.zip) |
| Windows 10 and 11 | [Tlumacz-Windows.exe](https://github.com/SmileyyPK/Tlumacz/releases/latest/download/Tlumacz-Windows.exe) |

## First launch

1. **System warning.** The app isn't signed with a paid certificate, so the first time:
   on macOS go to **System Settings → Privacy & Security → Open Anyway**; on Windows click
   **More info → Run anyway**.
2. **macOS: Accessibility permission.** To copy the selection, the app has to "press" ⌘C, and macOS requires
   permission for that. The system asks for it the first time you use the shortcut: **System Settings → Privacy &
   Security → Accessibility** → turn on **Tłumacz**, then start it again.
3. An icon appears in the menu bar (🌐) or in the tray next to the clock (**Tł**). There's no main window.
4. **Start with the system:** tick **Launch at login** in the menu.

> On Windows no permissions are needed.

## How to use

1. Select text anywhere.
2. Press **`⌃⌘T`** (macOS) or **`Ctrl+Alt+T`** (Windows).
3. Read. **Esc** (or **Close**) closes the bubble and returns to your app; **Copy** copies the translation.

**Menu** (🌐 in the menu bar, **Tł** in the tray): **Translate selection**, **Translate to** (7 languages),
**Single-word definitions** (on/off), **Launch at login**, **Language** (English / Polski),
**Check for updates** (or **Download new version** when there is one), **Quit**.

## Settings

Everything is set from the menu and saved in `~/.tlumacz/settings.json`
(on Windows `%USERPROFILE%\.tlumacz\settings.json`):

| Setting | Menu item | Default |
|---|---|---|
| Target language | **Translate to** | Polish (Polish text goes to English) |
| Single-word definitions | **Single-word definitions** | on |
| Interface language | **Language** → English / Polski | English |
| Launch at login | **Launch at login** | off (stored by the system, not in the file) |

The interface language is separate from the translation languages and is applied immediately: the menu switches
at once and the next bubble is in the new language. Settings files from older versions get English.

**Started from [SmileyyHub](https://github.com/SmileyyPK/SmileyyHub).** The hub passes `--language en|pl`
(saved like **Language** in the menu) and, for **Open full settings**, `--settings`: there is no settings window,
so Tłumacz opens its menu by itself right after starting.

## Privacy

- 🌐 **The selected text is sent** to the free **MyMemory** (translation) and **Wiktionary** (definitions)
  services, and only when you press the shortcut. Don't translate passwords, personal data or confidential
  documents this way.
- 🔔 **Update check:** one request to `api.github.com` for the latest release, with none of your data.
  Turn off automatic checks with the environment variable `SMILEYY_NO_UPDATE_CHECK=1`.
- 📝 **No history.** The app doesn't store translations.
- 📋 **Your clipboard is restored:** all formats (text, RTF, HTML, images) are put back after the selection is read.

## Limitations and troubleshooting

- **Limit:** free MyMemory allows about **5000 characters a day**, and one request is at most 500 characters.
- **Windows:** programs running "as administrator" don't accept a simulated `Ctrl+C`.
- **Definitions** come from the English Wiktionary, so meanings of Polish words are in English.
- **macOS: "Nothing selected" even though text is selected.** Check the **Accessibility** permission. After
  turning it on, restart Tłumacz. When running from source, the permission goes to the app you start it from
  (Terminal, iTerm, VS Code…).
- **The shortcut doesn't work:** another program may have taken the same key combination.
- **Doesn't start after login:** after moving the app (e.g. to **Applications**), start it once by hand and it
  fixes the saved path itself. On macOS also check **System Settings → General → Login Items**
  ("Allow in the Background"). On Windows the option only works in the `.exe` version.

## Build from source

**macOS:** Python 3.10+ with Tk (`brew install python-tk@3.12`):

```bash
git clone https://github.com/SmileyyPK/Tlumacz.git
cd Tlumacz
python3.12 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m tlumacz
```

**Windows:** Python 3.10+ from [python.org](https://www.python.org/downloads/):

```powershell
git clone https://github.com/SmileyyPK/Tlumacz.git
cd Tlumacz
py -3.12 -m venv .venv; .venv\Scripts\activate
pip install -r requirements.txt
pythonw -m tlumacz
```

`pythonw` runs the app without a console window. Downloadable build: `pip install pyinstaller` and
`python packaging/build.py`.

**Tests (60):**

```bash
python -m unittest -v
```

In CI on Windows a test opens a real text field, selects text in it, sends `Ctrl+C` via `SendInput`
and checks that the clipboard got its previous contents back.

## Architecture

```
tlumacz/
├── __main__.py         // entry point
├── app.py              // shortcut → selection → translation → bubble
├── popup.py            // bubble at the cursor (tkinter)
├── i18n.py             // interface texts: English (default) and Polish
├── fonts.py            // site fonts for Tk (registered for this process only)
├── translate.py        // MyMemory: translation + language detection
├── dictionary.py       // Wiktionary: word definitions
├── settings.py         // ~/.tlumacz/settings.json
├── updates.py          // update check (GitHub Releases)
├── autostart.py        // launch at login: LaunchAgent (macOS), Run key (Windows)
├── hotkey/             // global shortcut: Carbon (macOS) / RegisterHotKey (Windows)
├── selection/          // copying the selection and restoring the clipboard
│   ├── base.py         //   shared algorithm
│   ├── _macos.py       //   Quartz + NSPasteboard
│   └── _windows.py     //   SendInput + pywin32
└── tray/               // menu bar (NSStatusItem) / tray (pystray)
```

```
 shortcut ─▶  save clipboard  ─▶  "press" ⌘C / Ctrl+C  ─▶  wait for clipboard change
                                                                    │
 bubble ◀─  MyMemory (+ Wiktionary)  ◀─  restore old clipboard  ◀───┘
```

**Global shortcut.** macOS: Carbon `RegisterEventHotKey` via `ctypes` (reserves one key combination).
Windows: WinAPI `RegisterHotKey` in its own thread with a `GetMessage` loop.

**Selection from any app.** There's no single "give me the selected text" API, so the app does what a person
would: it copies. First it waits until you release the shortcut keys (otherwise the app would get `Ctrl+Alt+C`),
then it simulates copying (`CGEventPost` on macOS, `SendInput` on Windows) and watches the clipboard counter
(`changeCount` / `GetClipboardSequenceNumber`).

**Threads.** Copying and network requests run in the background, and the window gets results through a queue.
A new shortcut press replaces a slow request, so a late answer never overwrites a newer one.

**Updates.** `updates.py` fetches `releases/latest` from the GitHub API in the background and compares the
version with the tag the app was built from. An update bubble never covers a translation: in that case the new
version only waits in the menu. When run from source, Tłumacz checks for updates only from the menu.

**Launch at login.** On macOS `autostart.py` writes the agent
`~/Library/LaunchAgents/pl.smileyy.tlumacz.plist`; on Windows, the path to the `.exe` in the
`HKCU\Software\Microsoft\Windows\CurrentVersion\Run` key. No administrator rights. On every start
Tłumacz checks whether the saved path is still correct.

**Translation language.** MyMemory detects the source language. If the text is already in the target language,
Tłumacz translates into the fallback one (Polish ↔ English).

**Interface language.** All interface texts live in `i18n.py` (`STRINGS["en"]`, `STRINGS["pl"]`, `t(key)`).
The menu re-reads them on every refresh, so switching the language needs no restart.

## Releasing a new version

The [`release.yml`](.github/workflows/release.yml) workflow builds the macOS (Apple Silicon and Intel)
and Windows versions, tests the packaged app and publishes the files in Releases:

```bash
git tag v1.4.0
git push --tags
```

## Uninstall

1. Menu (🌐 / **Tł**) → untick **Launch at login**, then **Quit**.
2. Delete `Tlumacz.app` from **Applications**, or the `Tlumacz-Windows.exe` file.
3. Delete the settings: the `~/.tlumacz` folder (on Windows `%USERPROFILE%\.tlumacz`).
4. macOS: optionally remove the app from **Privacy & Security → Accessibility**.

## License

[MIT](LICENSE): you may use, change and distribute this code as long as you keep the author notice.

The [Space Grotesk](https://github.com/floriankarsten/space-grotesk) and
[JetBrains Mono](https://github.com/JetBrains/JetBrainsMono) fonts in `tlumacz/assets/fonts/` are licensed under
the SIL Open Font License 1.1 (`OFL-*.txt` files next to the fonts).

---

<p align="center">Made by <a href="https://smileyypk.github.io">Smileyy</a> · more apps at <a href="https://smileyypk.github.io">smileyypk.github.io</a></p>
