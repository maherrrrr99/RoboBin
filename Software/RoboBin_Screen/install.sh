#!/bin/bash
set -eu
cd "$(dirname "$0")"
base="$HOME/robobin"
app="$base/RoboBin_Live"
test -f "$app/run.py"
grep -q LIVE30 "$app/run.py"
"$base/.venv/bin/python" -m py_compile dashboard.py run.py
backup="$base/backup-$(date +%Y%m%d-%H%M%S)"
mkdir -p "$backup" "$HOME/.config/autostart" "$HOME/.local/bin"
cp "$app"/{dashboard.py,run.py,RoboBin_Display.html} "$backup/"
cp "$base/start_robobin.sh" "$backup/"
cp dashboard.py run.py RoboBin_Display.html "$app/"
install -m755 start_robobin.sh "$base/start_robobin.sh"
install -m755 robobin "$HOME/.local/bin/robobin"
echo "Installed. Backup $backup"
