"""Startup dashboard."""

from __future__ import annotations

import getpass
import os
import platform
import socket
import subprocess
from pathlib import Path

from config_manager import ConfigManager
from renderer import Renderer


class Dashboard:
    def __init__(self, config: ConfigManager, engine, renderer: Renderer) -> None:
        self.config = config
        self.engine = engine
        self.renderer = renderer

    def show(self) -> None:
        theme = self.engine.get_active_theme()
        colors = theme.get("colors", {})
        accent = colors.get("accent", "light_green")
        print(self.renderer.color("[VINCE SOCIETY INITIALIZED]", accent, bold=True))
        print()
        print(f"User: {getpass.getuser()}")
        print(f"OS: {platform.system()} {platform.release()}")
        print(f"Theme: {theme['name']}")
        print(f"IP: {self._ip_address()}")
        print(f"CPU: {self._cpu_summary()}")
        print(f"RAM: {self._ram_summary()}")
        print(f"Uptime: {self._uptime()}")
        print("Status: Ready")

    def _ip_address(self) -> str:
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
                sock.connect(("8.8.8.8", 80))
                return sock.getsockname()[0]
        except OSError:
            return "Unavailable"

    def _cpu_summary(self) -> str:
        try:
            load1, load5, load15 = os.getloadavg()
            return f"load {load1:.2f}, {load5:.2f}, {load15:.2f}"
        except (AttributeError, OSError):
            return platform.processor() or "Unavailable"

    def _ram_summary(self) -> str:
        meminfo = Path("/proc/meminfo")
        if not meminfo.exists():
            return "Unavailable"
        values = {}
        for line in meminfo.read_text(encoding="utf-8").splitlines():
            key, _, raw = line.partition(":")
            values[key] = int(raw.strip().split()[0])
        total = values.get("MemTotal", 0)
        available = values.get("MemAvailable", 0)
        if not total:
            return "Unavailable"
        used_pct = 100 - (available / total * 100)
        return f"{used_pct:.1f}% used"

    def _uptime(self) -> str:
        try:
            output = subprocess.check_output(["uptime", "-p"], text=True).strip()
            return output.replace("up ", "")
        except (OSError, subprocess.SubprocessError):
            return "Unavailable"
