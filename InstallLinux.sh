#!/usr/bin/env bash
# Check python3 + tkinter (stdlib-only GUI, no venv), then start the DTC GUI.
cd "$(dirname "$0")" || exit 1

if ! command -v python3 >/dev/null; then
    echo "python3 not found. Install Python 3.12 or newer." >&2
    exit 1
fi
if ! python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 12) else 1)'; then
    echo "Python 3.12 or newer is required (found $(python3 -V 2>&1))." >&2
    exit 1
fi
if ! python3 -c "import tkinter" 2>/dev/null; then
    echo "Tkinter is missing. On Debian/Ubuntu run: sudo apt install python3-tk" >&2
    exit 1
fi

python3 tools/make_icons.py || echo "Icon build failed; default icon is used." >&2

python3 launcher.py

exec python3 dtc_gui.py