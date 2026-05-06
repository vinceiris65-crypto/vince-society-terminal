# Vince Society Terminal System

Advanced customizable Linux terminal environment with persistent Vince Society branding, JSON themes, a startup dashboard, and an interactive CLI.

Repository: <https://github.com/vinceiris65-crypto/vince-society-terminal.git>

## Features

- 20+ prebuilt terminal themes
- Persistent active theme stored in `user_config.json`
- Interactive theme selection and preview menu
- Bash/Zsh prompt export engine
- Startup dashboard with user, OS, IP, RAM, CPU, uptime, and active theme
- Plugin-ready project layout
- Lightweight Python core with no third-party dependencies

## Linux Requirements

- Linux terminal
- `python3`
- `git`
- Bash or Zsh

Install requirements on Debian, Ubuntu, or Kali:

```bash
sudo apt update
sudo apt install -y git python3
```

Install requirements on Fedora:

```bash
sudo dnf install -y git python3
```

Install requirements on Arch Linux:

```bash
sudo pacman -S git python
```

## Install On Linux

Clone the repository:

```bash
git clone https://github.com/vinceiris65-crypto/vince-society-terminal.git
cd vince-society-terminal
```

Run the installer:

```bash
chmod +x install.sh
./install.sh
```

Reload your shell:

```bash
source ~/.bashrc
```

For Zsh:

```bash
source ~/.zshrc
```

Open a new terminal after installation to see the Vince Society dashboard and prompt.

## Run The Menu

```bash
python3 launcher.py
```

Main menu:

```text
==== VINCE SOCIETY TERMINAL ====

1. Select Theme
2. Customize Theme
3. Preview Theme
4. Reset to Default
5. System Dashboard
6. Exit
```

## Commands

Show help:

```bash
python3 launcher.py --help
```

List all themes:

```bash
python3 launcher.py --list
```

Preview a theme:

```bash
python3 launcher.py --preview cyberpunk
```

Apply a theme:

```bash
python3 launcher.py --apply cyberpunk
```

Show the system dashboard:

```bash
python3 launcher.py --dashboard
```

Print shell prompt integration code:

```bash
python3 launcher.py --prompt
```

Run the interactive theme selector:

```bash
python3 launcher.py
```

## Available Themes

Use this command to see the full theme list:

```bash
python3 launcher.py --list
```

Included themes:

```text
acid_lime
arctic_night
blue_sky
cyberpunk
deep_ocean
flame_core
ghost_shell
hacker_green
ice_frost
matrix
minimal_dark
monochrome
neon_void
quantum_blue
red_alert
retro_amber
rose_terminal
royal_purple
solar_gold
steel_gray
terminal_classic
white_room
```

Example:

```bash
python3 launcher.py --apply matrix
source ~/.bashrc
```

## Configuration

User settings are stored here:

```text
user_config.json
```

Default settings are stored here:

```text
defaults.json
```

Example config:

```json
{
  "active_theme": "matrix",
  "auto_start_dashboard": true,
  "animations": true,
  "branding": "Vince Society",
  "custom_prompt": true,
  "prompt_format": "{branding}-[{user}@{host}]-[{path}]"
}
```

Disable startup dashboard:

```json
"auto_start_dashboard": false
```

## Prompt Integration

The installer adds a managed block to your `~/.bashrc` or `~/.zshrc`:

```bash
# >>> Vince Society Terminal >>>
export VINCE_SOCIETY_HOME="/path/to/vince-society-terminal"
if [ -f "$VINCE_SOCIETY_HOME/launcher.py" ]; then
  eval "$(python3 "$VINCE_SOCIETY_HOME/launcher.py" --prompt)"
fi
# <<< Vince Society Terminal <<<
```

Python prints shell code, and the shell evaluates it. This is required because a Python child process cannot directly modify the prompt of its parent shell.

## Update

Go into the project folder:

```bash
cd vince-society-terminal
```

Pull the latest code:

```bash
git pull
```

Run the installer again if shell integration changed:

```bash
./install.sh
source ~/.bashrc
```

## Uninstall

Open your shell config:

```bash
nano ~/.bashrc
```

For Zsh:

```bash
nano ~/.zshrc
```

Remove this block:

```bash
# >>> Vince Society Terminal >>>
export VINCE_SOCIETY_HOME="/path/to/vince-society-terminal"
if [ -f "$VINCE_SOCIETY_HOME/launcher.py" ]; then
  eval "$(python3 "$VINCE_SOCIETY_HOME/launcher.py" --prompt)"
fi
# <<< Vince Society Terminal <<<
```

Reload your shell:

```bash
source ~/.bashrc
```

Remove the project folder if you no longer need it:

```bash
rm -rf vince-society-terminal
```

## Project Layout

```text
All project files are stored at the repository root for simple GitHub web upload.

launcher.py              Main CLI entry point
engine.py                Theme loader and prompt export engine
prompt.py                PS1 renderer
dashboard.py             Startup system dashboard
renderer.py              ANSI output helper
config_manager.py        JSON config persistence
defaults.json            Default settings
user_config.json         User settings
*_*.json                 Theme files
*_logo.txt / banner.txt  ASCII assets
architecture.md          Architecture notes
theme-guide.md           Theme guide
customization-guide.md   Customization guide
plugins-README.md        Future plugin notes
```

## Security

Vince Society Terminal System is for personal terminal customization and learning. It does not include unauthorized scanning, malware behavior, or hidden background daemons.
