"""Theme application engine."""

from __future__ import annotations

import json
import shlex
from pathlib import Path

from config_manager import PROJECT_ROOT, ConfigManager
from prompt import PromptRenderer
from renderer import Renderer


THEMES_DIR = PROJECT_ROOT
ASCII_DIR = PROJECT_ROOT


class ThemeEngine:
    def __init__(self, config: ConfigManager) -> None:
        self.config = config
        self.renderer = Renderer()
        self.prompt = PromptRenderer()

    def list_themes(self) -> list[dict]:
        themes = [self._load_theme(path) for path in sorted(THEMES_DIR.glob("*.json"))]
        return [theme for theme in themes if theme]

    def find_theme(self, query: str) -> dict | None:
        normalized = query.lower().strip().replace(" ", "_")
        for theme in self.list_themes():
            if theme["id"] == normalized or theme["name"].lower().replace(" ", "_") == normalized:
                return theme
        return None

    def get_active_theme(self) -> dict:
        active_id = self.config.load().get("active_theme", "matrix")
        return self.find_theme(active_id) or self.list_themes()[0]

    def apply_theme(self, theme_id: str) -> None:
        theme = self.find_theme(theme_id)
        if not theme:
            raise ValueError(f"Unknown theme: {theme_id}")
        self.config.update({"active_theme": theme["id"]})

    def preview(self, theme: dict) -> None:
        config = self.config.load()
        colors = theme.get("colors", {})
        primary = colors.get("primary", "green")
        accent = colors.get("accent", "light_green")
        print()
        self._print_ascii(theme, primary)
        self.renderer.print_banner(theme.get("banner", "Vince Society Terminal"), accent)
        print(self.renderer.color(f"Theme: {theme['name']}", primary, bold=True))
        print(self.renderer.color(f"Prompt: {self.prompt.preview_line(theme, config)}", accent))
        print(self.renderer.color("Status: Ready", colors.get("secondary", "white")))

    def render_prompt_export(self) -> str:
        theme = self.get_active_theme()
        config = self.config.load()
        ps1 = self.prompt.render(theme, config)
        dashboard = ""
        if config.get("auto_start_dashboard", True):
            dashboard = 'python3 "$VINCE_SOCIETY_HOME/launcher.py" --dashboard\n'
        return (
            f'export VINCE_SOCIETY_HOME={shlex.quote(str(PROJECT_ROOT))}\n'
            f"{dashboard}"
            f"export PS1={shlex.quote(ps1)}"
        )

    def _print_ascii(self, theme: dict, color: str) -> None:
        ascii_name = theme.get("ascii")
        if not ascii_name:
            return
        path = ASCII_DIR / f"{ascii_name}.txt"
        if path.exists():
            print(self.renderer.color(path.read_text(encoding="utf-8").rstrip(), color, bold=True))

    @staticmethod
    def _load_theme(path: Path) -> dict | None:
        try:
            theme = json.loads(path.read_text(encoding="utf-8"))
            if "colors" not in theme or "prompt" not in theme:
                return None
            theme.setdefault("id", path.stem)
            return theme
        except json.JSONDecodeError:
            return None
