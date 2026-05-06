# Architecture

Vince Society Terminal System is split into five practical layers.

## Core Engine Layer

`engine.py` loads theme JSON, resolves the active theme, previews themes, applies theme choices, and emits shell prompt exports.

## Theme Layer

Theme JSON files are stored at the repository root. Each theme stores metadata, colors, prompt style, banner text, ASCII asset name, and effect hooks.

## UI Layer

`launcher.py` provides the menu system and non-interactive flags for install scripts and automation.

## Persistence Layer

`config_manager.py` merges `defaults.json` with `user_config.json`. User changes stay local and do not require root.

## Startup Layer

The shell integration runs `launcher.py --prompt`, which can print the dashboard and export `PS1`.
