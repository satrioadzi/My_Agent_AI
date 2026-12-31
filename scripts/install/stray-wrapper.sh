#!/usr/bin/env bash
# stray-wrapper.sh — symlinked to ~/.local/bin/stray.
# Activates the managed venv and execs the real stray CLI.

OPENJARVIS_HOME="${OPENJARVIS_HOME:-$HOME/.stray}"
VENV="$OPENJARVIS_HOME/.venv"

if [[ ! -d "$VENV" ]]; then
    echo "stray: venv not found at $VENV" >&2
    echo "Re-run the installer: curl -fsSL https://codeWithNitish01.github.io/Stray/install.sh | bash" >&2
    exit 1
fi

exec "$VENV/bin/stray" "$@"
