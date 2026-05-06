#!/usr/bin/env bash
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SHELL_RC="${HOME}/.bashrc"

if [ -n "${ZSH_VERSION:-}" ]; then
  SHELL_RC="${HOME}/.zshrc"
elif [ -n "${BASH_VERSION:-}" ]; then
  SHELL_RC="${HOME}/.bashrc"
fi

MARKER_BEGIN="# >>> Vince Society Terminal >>>"
MARKER_END="# <<< Vince Society Terminal <<<"

if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 is required."
  exit 1
fi

touch "$SHELL_RC"

if grep -q "$MARKER_BEGIN" "$SHELL_RC"; then
  echo "Vince Society Terminal is already installed in $SHELL_RC"
else
  {
    echo ""
    echo "$MARKER_BEGIN"
    echo "export VINCE_SOCIETY_HOME=\"$PROJECT_DIR\""
    echo 'if [ -f "$VINCE_SOCIETY_HOME/launcher.py" ]; then'
    echo '  eval "$(python3 "$VINCE_SOCIETY_HOME/launcher.py" --prompt)"'
    echo "fi"
    echo "$MARKER_END"
  } >> "$SHELL_RC"
  echo "Installed Vince Society Terminal integration into $SHELL_RC"
fi

echo "Run: source \"$SHELL_RC\""
echo "Open menu: python3 \"$PROJECT_DIR/launcher.py\""
