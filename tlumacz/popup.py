"""Dymek z tłumaczeniem, który pojawia się obok kursora."""

from __future__ import annotations

import tkinter as tk
from tkinter import font as tkfont
from typing import Callable, Optional, Sequence

from .dictionary import Definition
from .translate import Translation

WIDTH = 400
OFFSET = (14, 20)  # odstęp od kursora, żeby dymek nie zasłaniał zaznaczenia

BG = "#1F2430"
FG = "#F5F7FA"
MUTED = "#9AA4B2"
ACCENT = "#7AA2F7"
ERROR = "#F7768E"
BORDER = "#3B4252"


class Bubble(tk.Toplevel):
    def __init__(
        self, master: tk.Misc, x: int, y: int, on_close: Optional[Callable[[bool], None]] = None
    ) -> None:
        super().__init__(master, bg=BG, highlightthickness=1, highlightbackground=BORDER)
        self.withdraw()
        self.anchor = (x, y)
        self._closed = False
        self.on_close = on_close
        self.translation_text = ""

        self.overrideredirect(True)  # bez paska tytułu — wygląda jak dymek
        self.attributes("-topmost", True)

        base = tkfont.nametofont("TkDefaultFont").actual("family")
        self.f_small = tkfont.Font(family=base, size=11)
        self.f_main = tkfont.Font(family=base, size=16, weight="bold")
        self.f_text = tkfont.Font(family=base, size=12)
        self.f_pos = tkfont.Font(family=base, size=11, slant="italic")

        self.body = tk.Frame(self, bg=BG, padx=16, pady=12)
        self.body.pack(fill="both", expand=True)

        self.bind("<Escape>", lambda _: self.close(by_user=True))
        self.bind("<FocusOut>", self._on_focus_out)

    # ---------- treść ----------

    def _clear(self) -> None:
        for child in self.body.winfo_children():
            child.destroy()

    def _label(self, text: str, font: tkfont.Font, color: str = FG, **pack) -> tk.Label:
        label = tk.Label(self.body, text=text, font=font, fg=color, bg=BG, justify="left",
                         anchor="w", wraplength=WIDTH - 32)
        label.pack(fill="x", **pack)
        return label

    def show_loading(self, original: str) -> None:
        self._clear()
        self._label(_shorten(original), self.f_small, MUTED)
        self._label("Tłumaczę…", self.f_main, ACCENT, pady=(6, 0))
        self._place()

    def show_result(self, translation: Translation, definitions: Sequence[Definition] = ()) -> None:
        self._clear()
        self.translation_text = translation.text
        header = f"{translation.source_lang.upper()} → {translation.target_lang.upper()}   ·   {_shorten(translation.source_text)}"
        self._label(header, self.f_small, MUTED)
        self._label(translation.text, self.f_main, FG, pady=(6, 4))

        for definition in definitions:
            self._label(definition.part_of_speech, self.f_pos, ACCENT, pady=(8, 2))
            for number, meaning in enumerate(definition.meanings, 1):
                self._label(f"{number}. {meaning}", self.f_text, FG)

        footer = tk.Frame(self.body, bg=BG)
        footer.pack(fill="x", pady=(10, 0))
        self._button(footer, "Kopiuj", self.copy_translation).pack(side="left")
        tk.Label(footer, text="Esc zamyka", font=self.f_small, fg=MUTED, bg=BG).pack(side="right")
        self._place()

    def show_error(self, message: str, title: str = "Nie udało się") -> None:
        self._clear()
        self._label(title, self.f_main, ERROR if title == "Nie udało się" else ACCENT)
        self._label(message, self.f_text, FG, pady=(4, 0))
        self._place()

    def _button(self, parent: tk.Misc, text: str, command) -> tk.Label:
        # Label zamiast Button: na macOS przyciski Tk ignorują kolory tła.
        button = tk.Label(parent, text=f"  {text}  ", font=self.f_small, fg=BG, bg=ACCENT, cursor="hand2", pady=3)
        button.bind("<Button-1>", lambda _: command())
        return button

    # ---------- okno ----------

    def _place(self) -> None:
        """Ustawia dymek obok kursora tak, żeby nie wychodził poza ekran."""
        self.update_idletasks()
        width = max(WIDTH, self.body.winfo_reqwidth())
        height = self.body.winfo_reqheight() + 2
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
            self.destroy()
            if self.on_close is not None:
                self.on_close(by_user)


def _shorten(text: str, limit: int = 60) -> str:
    one_line = " ".join(text.split())
    return one_line if len(one_line) <= limit else one_line[: limit - 1] + "…"


def demo(original: str = "serendipity") -> None:
    """Podgląd dymka bez sieci: python -c 'from tlumacz.popup import demo; demo()'"""
    root = tk.Tk()
    root.withdraw()
    x, y = root.winfo_pointerxy()
    bubble = Bubble(root, x, y)
    bubble.show_loading(original)
    fake = Translation(original, "szczęśliwy traf", "en", "pl")
    defs = [Definition("rzeczownik", ("Finding something good without looking for it.",))]
    root.after(600, lambda: bubble.show_result(fake, defs))
    bubble.bind("<Destroy>", lambda e: root.destroy() if e.widget is bubble else None)
    root.mainloop()


if __name__ == "__main__":
    demo()

