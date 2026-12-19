#!/bin/bash
cd "$HOME/robobin/RoboBin_Live" || exit 1
exec >> "$HOME/robobin/startup.log" 2>&1
echo "Starting RoboBin $(date)"
exec 9>"$HOME/robobin/launch.lock"
flock -n 9 || exit 1
sleep 8
source ../.venv/bin/activate
args=()
if [ "${ROBOBIN_WAVE:-0}" = 1 ]; then args+=(--wave); fi
python -u run.py run "${args[@]}" 9>&- &
robot=$!
until curl --max-time 2 -fs http://127.0.0.1:8765/state >/dev/null; do
 kill -0 "$robot" 2>/dev/null || exit 1
 sleep 1
done
browser=$(command -v chromium || command -v chromium-browser)
platform=x11
if [ -n "$WAYLAND_DISPLAY" ]; then platform=wayland; fi
"$browser" --ozone-platform="$platform" --kiosk --start-fullscreen --start-maximized --window-position=0,0 --no-first-run --no-default-browser-check --password-store=basic --autoplay-policy=no-user-gesture-required --user-data-dir="$HOME/.config/robobin-live-fullscreen" http://127.0.0.1:8765/ 9>&- &
kiosk=$!
wait "$robot"
kill "$kiosk" 2>/dev/null || true
