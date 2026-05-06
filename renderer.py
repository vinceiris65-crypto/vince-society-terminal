"""ANSI rendering helpers."""

from __future__ import annotations

import os
import time


ANSI_COLORS = {
    "black": "30",
    "red": "31",
    "green": "32",
    "yellow": "33",
    "blue": "34",
    "magenta": "35",
    "cyan": "36",
    "white": "37",
    "gray": "90",
    "light_red": "91",
    "light_green": "92",
    "light_yellow": "93",
    "light_blue": "94",
    "light_magenta": "95",
    "light_cyan": "96",
}


class Renderer:
    def color(self, text: str, color: str, bold: bool = False) -> str:
        code = ANSI_COLORS.get(color, "37")
        prefix = f"\033[{';'.join(['1' if bold else '0', code])}m"
        return f"{prefix}{text}\033[0m"

    def print_banner(self, text: str, color: str = "light_cyan") -> None:
        print(self.color(text, color, bold=True))
        print()

    def clear(self) -> None:
        os.system("cls" if os.name == "nt" else "clear")

    def typing(self, text: str, color: str = "white", enabled: bool = True) -> None:
        if not enabled:
            print(self.color(text, color))
            return
        for char in text:
            print(self.color(char, color), end="", flush=True)
            time.sleep(0.006)
        print()
