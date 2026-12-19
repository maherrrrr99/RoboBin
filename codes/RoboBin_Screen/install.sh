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
for file in festival_best.pt hand_landmarker.task garbage_cycle.py roarm_poses.json wave_stop.py; do
    if [ -e "$app/$file" ]; then cp "$app/$file" "$backup/"; fi
done
cp dashboard.py run.py RoboBin_Display.html wave_stop.py hand_landmarker.task garbage_cycle.py festival_best.pt "$app/"
if [ ! -e "$app/roarm_poses.json" ]; then cp roarm_poses.json "$app/"; fi
install -m755 start_robobin.sh "$base/start_robobin.sh"
install -m755 robobin "$HOME/.local/bin/robobin"
echo "Installed. Backup $backup"
