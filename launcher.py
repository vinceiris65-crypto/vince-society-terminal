#!/usr/bin/env python3
"""Vince Society Terminal System entry point."""

from __future__ import annotations

import argparse
import sys

from config_manager import ConfigManager
from dashboard import Dashboard
from engine import ThemeEngine
from renderer import Renderer


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Vince Society Terminal System CLI controller"
    )
    parser.add_argument(
        "--dashboard",
        action="store_true",
        help="Print the startup dashboard and exit.",
    )
    parser.add_argument(
        "--prompt",
        action="store_true",
        help="Print shell code that applies the active themed prompt.",
    )
    parser.add_argument(
        "--preview",
        metavar="THEME",
        help="Preview a theme by id or name and exit.",
    )
    parser.add_argument(
        "--apply",
        metavar="THEME",
        help="Apply a theme by id or name and exit.",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="List available themes and exit.",
    )
    return parser


class TerminalCLI:
    def __init__(self) -> None:
        self.config = ConfigManager()
        self.engine = ThemeEngine(self.config)
        self.renderer = Renderer()
        self.dashboard = Dashboard(self.config, self.engine, self.renderer)

    def run(self) -> None:
        while True:
            self.renderer.clear()
            self.renderer.print_banner("==== VINCE SOCIETY TERMINAL ====")
            print("1. Select Theme")
            print("2. Customize Theme")
            print("3. Preview Theme")
            print("4. Reset to Default")
            print("5. System Dashboard")
            print("6. Exit")
            choice = input("\nChoose an option: ").strip()

            if choice == "1":
                self.select_theme()
            elif choice == "2":
                self.customize_theme()
            elif choice == "3":
                self.preview_theme()
            elif choice == "4":
                self.reset_default()
            elif choice == "5":
                self.dashboard.show()
                self.pause()
            elif choice == "6":
                print("Vince Society session closed.")
                return
            else:
                print("Invalid option.")
                self.pause()

    def select_theme(self) -> None:
        theme = self.pick_theme("Select a theme")
        if not theme:
            return
        self.engine.preview(theme)
        confirm = input("\nApply this theme? [y/N]: ").strip().lower()
        if confirm == "y":
            self.engine.apply_theme(theme["id"])
            print(f"Applied theme: {theme['name']}")
        self.pause()

    def customize_theme(self) -> None:
        active = self.engine.get_active_theme()
        print(f"\nCustomizing: {active['name']}")
        branding = input("Branding text [Vince Society]: ").strip()
        prompt_format = input(
            "Prompt format [{branding}]-[{user}@{host}]-[{path}]: "
        ).strip()
        updates = {}
        if branding:
            updates["branding"] = branding
        if prompt_format:
            updates["prompt_format"] = prompt_format
        if updates:
            self.config.update(updates)
            print("Customization saved.")
        else:
            print("No changes made.")
        self.pause()

    def preview_theme(self) -> None:
        theme = self.pick_theme("Preview a theme")
        if theme:
            self.engine.preview(theme)
        self.pause()

    def reset_default(self) -> None:
        self.config.reset()
        print("Configuration reset to defaults.")
        self.pause()

    def pick_theme(self, title: str) -> dict | None:
        themes = self.engine.list_themes()
        print(f"\n{title}\n")
        for idx, theme in enumerate(themes, start=1):
            print(f"{idx:>2}. {theme['name']} ({theme['id']})")
        raw = input("\nTheme number or id: ").strip()
        if not raw:
            return None
        if raw.isdigit():
            index = int(raw) - 1
            if 0 <= index < len(themes):
                return themes[index]
        return self.engine.find_theme(raw)

    @staticmethod
    def pause() -> None:
        input("\nPress Enter to continue...")


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    cli = TerminalCLI()

    if args.list:
        for theme in cli.engine.list_themes():
            print(f"{theme['id']}: {theme['name']}")
        return 0
    if args.preview:
        theme = cli.engine.find_theme(args.preview)
        if not theme:
            print(f"Theme not found: {args.preview}", file=sys.stderr)
            return 1
        cli.engine.preview(theme)
        return 0
    if args.apply:
        cli.engine.apply_theme(args.apply)
        return 0
    if args.dashboard:
        cli.dashboard.show()
        return 0
    if args.prompt:
        print(cli.engine.render_prompt_export())
        return 0

    cli.run()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
