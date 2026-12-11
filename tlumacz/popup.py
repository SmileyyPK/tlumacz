"""Dymek z tłumaczeniem, który pojawia się obok kursora.

Wygląd jak na stronie smileyy.: czarna karta z cienką linią, czerwony akcent,
Space Grotesk do treści i JetBrains Mono do drobnych etykiet (tylko ciemny motyw).
"""

from __future__ import annotations

import math
import sys
import tkinter as tk
from tkinter import font as tkfont
from typing import Callable, Optional, Sequence

from .dictionary import Definition
from .fonts import mono, sans
from .i18n import t
from .translate import Translation

WIDTH = 400
OFFSET = (14, 20)  # odstęp od kursora, żeby dymek nie zasłaniał zaznaczenia
RADIUS = 14  # zaokrąglenie rogów karty (macOS; na Windowsie 11 robi to system)
INSET = 6  # odstęp treści od krawędzi okna — rogi karty muszą zostać widoczne
PAD = 16  # wewnętrzny margines treści (razem z INSET ok. 22 px od krawędzi)

# Kolory ze strony smileyy. (czarne tło, czerwony akcent)
PANEL = "#101012"
PANEL_2 = "#151518"
LINE = "#1c1c1f"
LINE_2 = "#2e2e31"
FG = "#f5f5f6"
MUTED = "#a1a1aa"
DIM = "#63636c"
RED = "#ff2a3d"
RED_HOVER = "#ff4757"
RED_SOFT = "#26090c"
RED_LINE = "#7a1520"
ERROR = "#fca5ad"
ON_RED = "#0a0a0a"  # tekst na czerwonym tle jest czarny, jak przyciski na stronie

IS_MAC = sys.platform == "darwin"


class Bubble(tk.Toplevel):
    def __init__(
        self, master: tk.Misc, x: int, y: int, on_close: Optional[Callable[[bool], None]] = None
    ) -> None:
        super().__init__(master, bg=PANEL, highlightthickness=0)
        self.withdraw()
        self.anchor = (x, y)
        self._closed = False
        self._rounded = False
        self._pulse_job: Optional[str] = None
        self.on_close = on_close
        self.translation_text = ""

        self.overrideredirect(True)  # bez paska tytułu — wygląda jak dymek
        self.attributes("-topmost", True)

        # Rozmiary w pikselach (ujemne), żeby na macOS i Windowsie dymek wyglądał tak samo.
        s, m = sans(), mono()
        self.f_label = tkfont.Font(family=m, size=-11)
        self.f_brand = tkfont.Font(family=s, size=-13, weight="bold")
        self.f_original = tkfont.Font(family=s, size=-13)
        self.f_title = tkfont.Font(family=s, size=-20, weight="bold")
        self.f_text = tkfont.Font(family=s, size=-13)
        self.f_button = tkfont.Font(family=s, size=-12, weight="bold")
        self.f_big = tkfont.Font(family=s, size=-26, weight="bold")
        self.f_medium = tkfont.Font(family=s, size=-20, weight="bold")
        self.f_long = tkfont.Font(family=s, size=-17)

        # Karta to płótno z zaokrąglonym prostokątem, a treść leży na nim.
        # Na macOS tło okna jest przezroczyste, więc rogi są naprawdę okrągłe.
        canvas_bg = PANEL
        if IS_MAC:
            try:
                self.attributes("-transparent", True)
                self.configure(bg="systemTransparent")
                canvas_bg = "systemTransparent"
                self._rounded = True
            except tk.TclError:  # starszy Tk — zostaje zwykły prostokąt
                pass
        self.canvas = tk.Canvas(self, bg=canvas_bg, highlightthickness=0, bd=0)
        self.canvas.pack(fill="both", expand=True)
        self.body = tk.Frame(self.canvas, bg=PANEL)
        self._body_item = self.canvas.create_window(INSET, INSET, window=self.body, anchor="nw")

        self.bind("<Escape>", lambda _: self.close(by_user=True))
        self.bind("<FocusOut>", self._on_focus_out)

    # ---------- elementy ----------

    def _clear(self) -> None:
        self._stop_pulse()
        for child in self.body.winfo_children():
            child.destroy()

    def _label(self, text: str, font: tkfont.Font, color: str = FG, **pack) -> tk.Label:
        label = tk.Label(self.body, text=text, font=font, fg=color, bg=PANEL, justify="left", anchor="w",
                         padx=0, pady=0, bd=0, highlightthickness=0, wraplength=WIDTH - 2 * (INSET + PAD))
        pack.setdefault("padx", PAD)
        label.pack(fill="x", **pack)
        return label

    def _header(self, parts: Sequence[tuple]) -> list:
        """Górna linia: drobna etykieta mono po lewej i „Tłumacz.” po prawej."""
        row = tk.Frame(self.body, bg=PANEL)  # ramka, nie etykieta — pierwszy tekst to treść
        row.pack(fill="x", padx=PAD, pady=(PAD, 12))
        labels = [_flat_label(row, text, self.f_label, color) for text, color in parts]
        for label in labels:
            label.pack(side="left")
        _flat_label(row, ".", self.f_brand, RED).pack(side="right")
        _flat_label(row, "Tłumacz", self.f_brand, FG).pack(side="right")
        return labels

    def _line(self, **pack) -> None:
        tk.Frame(self.body, bg=LINE, height=1).pack(fill="x", padx=PAD, **pack)

    def _footer(self, copy: bool = False) -> None:
        """Dolny pasek: „Kopiuj” po lewej, „Zamknij [esc]” po prawej."""
        self._line(pady=(16, 0))
        row = tk.Frame(self.body, bg=PANEL)
        row.pack(fill="x", padx=PAD, pady=(12, PAD))
        if copy:
            self._button(row, t("popup.copy"), self.copy_translation).pack(side="left")
        self._button(row, t("popup.close"), lambda: self.close(by_user=True), primary=False, key="esc").pack(side="right")

    def _button(self, parent: tk.Misc, text: str, command, primary: bool = True, key: str = "") -> tk.Canvas:
        """Przycisk rysowany na płótnie (Tk na macOS nie koloruje zwykłych przycisków).

        primary — czerwony z czarnym tekstem; inaczej „ghost”: cienka ramka, opcjonalnie z klawiszem.
        """
        height, pad_x = 30, 14
        text_w = self.f_button.measure(text)
        key_w = self.f_label.measure(key) + 12 if key else 0
        width = 2 * pad_x + text_w + (key_w + 10 if key else 0)
        canvas = tk.Canvas(parent, width=width, height=height, bg=PANEL, highlightthickness=0, bd=0,
                           cursor="hand2")
        fill, outline, color = (RED, RED, ON_RED) if primary else (PANEL, LINE_2, FG)
        hover = (RED_HOVER, RED_HOVER) if primary else (PANEL, FG)
        shape = canvas.create_polygon(_rounded_rect(0, 0, width - 1, height - 1, 9),
                                      fill=fill, outline=outline)
        canvas.create_text(pad_x, height / 2, text=text, font=self.f_button, fill=color, anchor="w")
        if key:  # mały klawisz w środku przycisku, jak „esc” w pasku na stronie
            x = pad_x + text_w + 10
            canvas.create_polygon(_rounded_rect(x, 7, x + key_w - 1, height - 8, 4),
                                  fill=PANEL_2, outline=LINE_2)
            canvas.create_text(x + key_w / 2, height / 2, text=key, font=self.f_label, fill=MUTED)
        canvas.bind("<Enter>", lambda _: canvas.itemconfigure(shape, fill=hover[0], outline=hover[1]))
        canvas.bind("<Leave>", lambda _: canvas.itemconfigure(shape, fill=fill, outline=outline))
        canvas.bind("<Button-1>", lambda _: command())
        return canvas

    # ---------- stany ----------

    def show_loading(self, original: str) -> None:
        self._clear()
        dot, _ = self._header([("● ", RED), (t("popup.translating"), DIM)])
        self._label(_shorten(original, 90), self.f_original, MUTED)
        # Szare paski w miejscu, gdzie zaraz pojawi się tłumaczenie.
        width = WIDTH - 2 * (INSET + PAD)
        bars = tk.Canvas(self.body, width=width, height=38, bg=PANEL, highlightthickness=0, bd=0)
        bars.pack(anchor="w", padx=PAD, pady=(12, 0))
        for top, share in ((0, 0.72), (24, 0.44)):
            bars.create_polygon(_rounded_rect(0, top, int(width * share), top + 14, 5), fill=LINE_2,
                                outline="", tags="bar")
        self._footer()
        self._place()
        self._pulse(dot, bars, True)

    def _pulse(self, dot: tk.Label, bars: tk.Canvas, on: bool) -> None:
        """Czerwona kropka i paski „oddychają”, dopóki czekamy na tłumaczenie."""
        if self._closed or not dot.winfo_exists():
            return
        dot.configure(fg=RED if on else RED_LINE)
        bars.itemconfigure("bar", fill=LINE_2 if on else LINE)
        self._pulse_job = self.after(500, self._pulse, dot, bars, not on)

    def _stop_pulse(self) -> None:
        if self._pulse_job is not None:
            self.after_cancel(self._pulse_job)
            self._pulse_job = None

    def show_result(self, translation: Translation, definitions: Sequence[Definition] = ()) -> None:
        self._clear()
        self.translation_text = translation.text
        self._header([(translation.source_lang.upper(), DIM), (" → ", RED),
                      (translation.target_lang.upper(), FG)])
        self._label(_shorten(translation.source_text, 90), self.f_original, MUTED)
        self._label(translation.text, _size_for(translation.text, self), FG, pady=(4, 0))

        for index, definition in enumerate(definitions):
            if index == 0:
                self._line(pady=(16, 14))
            # Część mowy jako czerwony „badge” (jak etykiety na stronie).
            badge = tk.Label(self.body, text=definition.part_of_speech, font=self.f_label, fg=RED,
                             bg=RED_SOFT, padx=7, pady=2, bd=0, highlightthickness=0)
            badge.pack(anchor="w", padx=PAD, pady=(0 if index == 0 else 12, 6))
            for number, meaning in enumerate(definition.meanings, 1):
                self._meaning(number, meaning)

        self._footer(copy=True)
        self._place()

    def _meaning(self, number: int, meaning: str) -> None:
        row = tk.Frame(self.body, bg=PANEL)
        row.pack(fill="x", padx=PAD, pady=(6, 0))
        # Numer w mono jest mniejszy — obniżamy go, żeby stał na tej samej linii co tekst.
        lift = max(0, self.f_text.metrics("ascent") - self.f_label.metrics("ascent"))
        tk.Label(row, text=f"{number:02d}", font=self.f_label, fg=DIM, bg=PANEL, padx=0, pady=0, bd=0,
                 anchor="nw").pack(side="left", anchor="n", padx=(0, 10), pady=(lift, 0))
        tk.Label(row, text=meaning, font=self.f_text, fg=MUTED, bg=PANEL, justify="left", anchor="w",
                 padx=0, pady=0, bd=0, wraplength=WIDTH - 2 * (INSET + PAD) - 30).pack(side="left", fill="x")

    def show_error(self, message: str, title: Optional[str] = None) -> None:
        """Bez tytułu to błąd („Nie udało się”); z tytułem — podpowiedź."""
        self._clear()
        failed = title is None
        title = t("popup.failed") if failed else title
        self._header([("● ", RED), (t("popup.error") if failed else t("popup.hint"), DIM)])
        self._label(title, self.f_title, ERROR if failed else FG)
        self._label(message, self.f_text, MUTED, pady=(6, 0))
        self._footer()
        self._place()

    def show_update(self, version: str, on_download: Callable[[], None]) -> None:
        """Powiadomienie o nowej wersji: Pobierz otwiera plik z GitHuba."""
        self._clear()
        self._header([("● ", RED), (t("popup.update"), DIM)])
        self._label(t("popup.new_version", version=version), self.f_title, FG)
        self._label(t("popup.update_text"), self.f_text, MUTED, pady=(6, 0))
        self._line(pady=(16, 0))
        row = tk.Frame(self.body, bg=PANEL)
        row.pack(fill="x", padx=PAD, pady=(12, PAD))

        def download() -> None:
            on_download()
            self.close(by_user=True)

        self._button(row, t("popup.download"), download).pack(side="left")
        self._button(row, t("popup.later"), lambda: self.close(by_user=True), primary=False, key="esc").pack(side="right")
        self._place()

    def show_notice(self, title: str, message: str) -> None:
        """Krótka informacja (np. „Masz najnowszą wersję”)."""
        self._clear()
        self._header([("● ", RED), (t("popup.update"), DIM)])
        self._label(title, self.f_title, FG)
        self._label(message, self.f_text, MUTED, pady=(6, 0))
        self._footer()
        self._place()

    # ---------- okno ----------

    def _place(self) -> None:
        """Ustawia dymek obok kursora tak, żeby nie wychodził poza ekran."""
        self.update_idletasks()
        width = max(WIDTH, self.body.winfo_reqwidth() + 2 * INSET)
        height = self.body.winfo_reqheight() + 2 * INSET
        self.canvas.itemconfigure(self._body_item, width=width - 2 * INSET)
        self.canvas.configure(width=width, height=height)
        self._draw_card(width, height)

        screen_w, screen_h = self.winfo_screenwidth(), self.winfo_screenheight()
        x, y = self.anchor[0] + OFFSET[0], self.anchor[1] + OFFSET[1]
        if x + width > screen_w - 8:
            x = max(8, screen_w - width - 8)
        if y + height > screen_h - 40:
            y = max(8, self.anchor[1] - height - 12)  # nad kursorem, gdy brak miejsca pod nim
        self.geometry(f"{width}x{height}+{x}+{y}")
        self.deiconify()
        self.lift()
        self.focus_force()
        if self._rounded:
            self.after(30, self._mac_shadow)
        if sys.platform == "win32":
            self._round_windows_corners()

    def _draw_card(self, width: int, height: int) -> None:
        """Tło karty: zaokrąglony prostokąt z obrysem 1 px."""
        self.canvas.delete("card")
        radius = RADIUS if self._rounded else 0
        # Ostatni piksel to width - 1: Tk sam przesuwa cienkie linie o pół piksela.
        points = _rounded_rect(0, 0, width - 1, height - 1, radius)
        self.canvas.create_polygon(points, fill=PANEL, outline=LINE_2, width=1, tags="card")
        self.canvas.tag_lower("card")

    def _mac_shadow(self) -> None:
        """Przezroczyste okno Tk traci systemowy cień — przywracamy go (macOS liczy go z kształtu karty)."""
        if self._closed:
            return
        try:
            from AppKit import NSApplication

            size = (self.winfo_width(), self.winfo_height())
            for window in NSApplication.sharedApplication().windows():
                frame = window.frame().size
                if window.isVisible() and not window.isOpaque() and (frame.width, frame.height) == size:
                    window.setHasShadow_(True)
                    window.invalidateShadow()
        except Exception:  # bez pyobjc dymek po prostu nie ma cienia
            pass

    def _round_windows_corners(self) -> None:
        """Windows 11: systemowe zaokrąglenie rogów i obrys w kolorze karty (Windows 10 to pomija)."""
        try:
            import ctypes

            hwnd = int(self.wm_frame(), 16) or ctypes.windll.user32.GetParent(self.winfo_id())
            corner = ctypes.c_int(2)  # DWMWCP_ROUND
            border = ctypes.c_int(0x312E2E)  # LINE_2 jako COLORREF (0x00BBGGRR)
            dwm = ctypes.windll.dwmapi
            dwm.DwmSetWindowAttribute(hwnd, 33, ctypes.byref(corner), ctypes.sizeof(corner))
            dwm.DwmSetWindowAttribute(hwnd, 34, ctypes.byref(border), ctypes.sizeof(border))
        except Exception:  # starszy system albo brak dwmapi — zostają proste rogi
            pass

    def copy_translation(self) -> None:
        if self.translation_text:
            self.clipboard_clear()
            self.clipboard_append(self.translation_text)
            self.close(by_user=True)

    def _on_focus_out(self, _event) -> None:
        # Kliknięcie w inną aplikację zamyka dymek. Odczekujemy chwilę, bo przy
        # przełączaniu fokusu między naszymi widżetami też przychodzi FocusOut.
        self.after(150, self._close_if_unfocused)

    def _close_if_unfocused(self) -> None:
        if not self._closed and self.focus_get() is None:
            self.close(by_user=False)  # kliknięto w inną aplikację — ona już ma fokus

    def close(self, by_user: bool = True) -> None:
        if not self._closed:
            self._closed = True
            self._stop_pulse()
            self.destroy()
            if self.on_close is not None:
                self.on_close(by_user)


def _flat_label(parent: tk.Misc, text: str, font: tkfont.Font, color: str) -> tk.Label:
    """Etykieta bez żadnych marginesów — kilka takich obok siebie wygląda jak jeden napis."""
    return tk.Label(parent, text=text, font=font, fg=color, bg=PANEL, padx=0, pady=0, bd=0,
                    highlightthickness=0)


def _size_for(text: str, bubble: Bubble) -> tkfont.Font:
    """Krótkie tłumaczenie — duże jak nagłówek na stronie; długie — mniejsze, żeby dało się czytać."""
    if len(text) <= 28:
        return bubble.f_big
    if len(text) <= 90:
        return bubble.f_medium
    return bubble.f_long


def _rounded_rect(x1: float, y1: float, x2: float, y2: float, r: float, steps: int = 8) -> list:
    """Punkty wielokąta z zaokrąglonymi rogami (r = 0 → zwykły prostokąt)."""
    if r <= 0:
        return [x1, y1, x2, y1, x2, y2, x1, y2]
    points = []
    corners = ((x2 - r, y1 + r, -90), (x2 - r, y2 - r, 0), (x1 + r, y2 - r, 90), (x1 + r, y1 + r, 180))
    for cx, cy, start in corners:
        for i in range(steps + 1):
            angle = math.radians(start + 90 * i / steps)
            points += [cx + r * math.cos(angle), cy + r * math.sin(angle)]
    return points


def _shorten(text: str, limit: int = 60) -> str:
    one_line = " ".join(text.split())
    return one_line if len(one_line) <= limit else one_line[: limit - 1] + "…"


def demo(original: str = "serendipity") -> None:
    """Podgląd dymka bez sieci: python -c 'from tlumacz.popup import demo; demo()'"""
    from .fonts import load_fonts

    load_fonts()
    root = tk.Tk()
    root.withdraw()
    x, y = root.winfo_pointerxy()
    bubble = Bubble(root, x, y)
    bubble.show_loading(original)
    fake = Translation(original, "szczęśliwy traf", "en", "pl")
    defs = [Definition(t("pos.Noun"), ("Finding something good without looking for it.",))]
    root.after(600, lambda: bubble.show_result(fake, defs))
    bubble.bind("<Destroy>", lambda e: root.destroy() if e.widget is bubble else None)
    root.mainloop()


if __name__ == "__main__":
    demo()
