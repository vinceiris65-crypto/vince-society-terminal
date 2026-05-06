"""Shell prompt renderer."""

from __future__ import annotations

import getpass
import os
import socket

from renderer import ANSI_COLORS


def shell_color(color: str) -> str:
    code = ANSI_COLORS.get(color, "37")
    return f"\\[\\033[0;{code}m\\]"


def shell_reset() -> str:
    return "\\[\\033[0m\\]"


class PromptRenderer:
    def render(self, theme: dict, config: dict) -> str:
        colors = theme.get("colors", {})
        prompt = theme.get("prompt", {})
        branding = config.get("branding") or theme.get("branding") or "Vince Society"
        fmt = config.get("prompt_format") or prompt.get(
            "format", "{branding}-[{user}@{host}]-[{path}]"
        )
        values = {
            "branding": branding,
            "user": "\\u",
            "host": "\\h",
            "path": "\\w",
        }
        rendered = fmt.format(**values)
        primary = shell_color(colors.get("primary", "green"))
        accent = shell_color(colors.get("accent", "light_green"))
        reset = shell_reset()

        if prompt.get("style") == "classic":
            return f"{primary}{rendered}{reset}\\n$ "
        if prompt.get("style") == "minimal":
            return f"{accent}{branding}{reset}:{primary}\\w{reset}$ "
        return f"{primary}+--({accent}{rendered}{primary}){reset}\\n{primary}+-$ {reset}"

    def preview_line(self, theme: dict, config: dict) -> str:
        user = getpass.getuser()
        host = socket.gethostname().split(".")[0]
        path = os.path.basename(os.getcwd()) or "~"
        branding = config.get("branding") or "Vince Society"
        fmt = config.get("prompt_format") or theme.get("prompt", {}).get(
            "format", "{branding}-[{user}@{host}]-[{path}]"
        )
        return fmt.format(branding=branding, user=user, host=host, path=path)
