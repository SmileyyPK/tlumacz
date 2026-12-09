"""Windows: Ctrl+C przez SendInput (ctypes) i schowek przez pywin32. Nie wymaga uprawnień.

Wyjątek: programy uruchomione „jako administrator” nie przyjmują klawiszy od zwykłych programów.
"""

from __future__ import annotations

import ctypes
import time
from ctypes import wintypes
from typing import Optional

import pywintypes
import win32clipboard as wcb
import win32con

user32 = ctypes.WinDLL("user32", use_last_error=True)

INPUT_KEYBOARD = 1
KEYEVENTF_KEYUP = 0x0002
VK_CONTROL, VK_MENU, VK_SHIFT, VK_LWIN, VK_RWIN = 0x11, 0x12, 0x10, 0x5B, 0x5C
VK_C = 0x43


class KEYBDINPUT(ctypes.Structure):
    _fields_ = [
        ("wVk", wintypes.WORD),
        ("wScan", wintypes.WORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ctypes.c_size_t),
    ]


class MOUSEINPUT(ctypes.Structure):
    _fields_ = [
        ("dx", wintypes.LONG),
        ("dy", wintypes.LONG),
        ("mouseData", wintypes.DWORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ctypes.c_size_t),
    ]


class _INPUTUNION(ctypes.Union):
    # MOUSEINPUT jest największy — bez niego rozmiar struktury się nie zgadza i SendInput odmawia.
    _fields_ = [("ki", KEYBDINPUT), ("mi", MOUSEINPUT)]


class INPUT(ctypes.Structure):
    _fields_ = [("type", wintypes.DWORD), ("u", _INPUTUNION)]


user32.SendInput.argtypes = [wintypes.UINT, ctypes.POINTER(INPUT), ctypes.c_int]
user32.SendInput.restype = wintypes.UINT
user32.GetAsyncKeyState.argtypes = [ctypes.c_int]
user32.GetAsyncKeyState.restype = ctypes.c_short


def _key(vk: int, up: bool = False) -> INPUT:
    return INPUT(INPUT_KEYBOARD, _INPUTUNION(ki=KEYBDINPUT(vk, 0, KEYEVENTF_KEYUP if up else 0, 0, 0)))


def _send(*inputs: INPUT) -> None:
    array = (INPUT * len(inputs))(*inputs)
    if user32.SendInput(len(inputs), array, ctypes.sizeof(INPUT)) != len(inputs):
        raise OSError(f"SendInput nie zadziałał (błąd {ctypes.get_last_error()}).")


def _is_down(vk: int) -> bool:
    return bool(user32.GetAsyncKeyState(vk) & 0x8000)


class WindowsBackend:
    def ensure_permission(self) -> None:
        pass  # Windows nie wymaga zgody na symulowanie klawiszy

    def wait_for_modifiers_release(self, timeout: float) -> None:
        held = (VK_MENU, VK_SHIFT, VK_LWIN, VK_RWIN, VK_CONTROL)
        deadline = time.monotonic() + timeout
        while any(_is_down(vk) for vk in held) and time.monotonic() < deadline:
            time.sleep(0.01)
        # Wciąż trzymany Alt/Shift zamieniłby Ctrl+C w Ctrl+Alt+C — „puszczamy” je za użytkownika.
        still = [vk for vk in (VK_MENU, VK_SHIFT, VK_LWIN, VK_RWIN) if _is_down(vk)]
        if still:
            _send(*(_key(vk, up=True) for vk in still))

    def change_count(self) -> int:
        return int(wcb.GetClipboardSequenceNumber())

    def _open(self) -> None:
        for _ in range(20):
            try:
                wcb.OpenClipboard()
                return
            except pywintypes.error:
                time.sleep(0.02)
        raise OSError("Schowek jest zajęty przez inny program.")

    def snapshot(self) -> list:
        """Zapamiętuje formaty, które da się skopiować jako dane (tekst, HTML, RTF, obrazki DIB…)."""
        saved = []
        self._open()
        try:
            fmt = wcb.EnumClipboardFormats(0)
            while fmt:
                try:
                    data = wcb.GetClipboardData(fmt)
                    if isinstance(data, (bytes, str)):
                        saved.append((fmt, data))
                except pywintypes.error:
                    pass  # formaty-uchwyty (np. CF_BITMAP) Windows i tak odtworzy z CF_DIB
                fmt = wcb.EnumClipboardFormats(fmt)
        finally:
            wcb.CloseClipboard()
        return saved

    def restore(self, saved: list) -> None:
        self._open()
        try:
            wcb.EmptyClipboard()
            for fmt, data in saved:
                try:
                    if isinstance(data, str):
                        wcb.SetClipboardText(data, fmt)
                    else:
                        wcb.SetClipboardData(fmt, data)
                except pywintypes.error:
                    pass
        finally:
            wcb.CloseClipboard()

    def read_text(self) -> Optional[str]:
        self._open()
        try:
            if wcb.IsClipboardFormatAvailable(win32con.CF_UNICODETEXT):
                return wcb.GetClipboardData(win32con.CF_UNICODETEXT)
            return None
        finally:
            wcb.CloseClipboard()

    def press_copy(self) -> None:
        _send(_key(VK_CONTROL), _key(VK_C), _key(VK_C, up=True), _key(VK_CONTROL, up=True))
