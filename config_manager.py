"""Configuration persistence for Vince Society Terminal System."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


PROJECT_ROOT = Path(__file__).resolve().parent
DEFAULTS_PATH = PROJECT_ROOT / "defaults.json"
USER_CONFIG_PATH = PROJECT_ROOT / "user_config.json"


class ConfigManager:
    def __init__(self, user_path: Path = USER_CONFIG_PATH) -> None:
        self.user_path = user_path
        self.defaults = self._read_json(DEFAULTS_PATH, fallback={})
        if not self.user_path.exists():
            self.save(dict(self.defaults))

    def load(self) -> dict[str, Any]:
        config = dict(self.defaults)
        config.update(self._read_json(self.user_path, fallback={}))
        return config

    def save(self, config: dict[str, Any]) -> None:
        self.user_path.parent.mkdir(parents=True, exist_ok=True)
        self.user_path.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")

    def update(self, values: dict[str, Any]) -> dict[str, Any]:
        config = self.load()
        config.update(values)
        self.save(config)
        return config

    def reset(self) -> None:
        self.save(dict(self.defaults))

    @staticmethod
    def _read_json(path: Path, fallback: dict[str, Any]) -> dict[str, Any]:
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except (FileNotFoundError, json.JSONDecodeError):
            return fallback
