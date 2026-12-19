# The onboard screen

[Download the interactive preview](https://raw.githubusercontent.com/maherrrrr99/RoboBin/main/Software/Display-Preview.html) and open the saved HTML file locally. Use the arrow keys to change screens or let them cycle every 6.5 seconds. Press **Request stop** while green. Enable sound to hear the Arabic and English warning on amber. This simulation has no connection to a robot.

| Screen | Meaning for visitors |
| --- | --- |
| Green · Moving | Wave or press the button to request a stop. |
| Red · Stopped | Use the bin matching the material on the display. |
| Amber · Keep clear | Keep a safe distance. The warning repeats with sound enabled. |

Run `python build_preview.py` with Python 3 to regenerate the preview from the kiosk HTML. Only the preview substitutes a timer for live state polling.

## Code on the prototype

The [six supplied files](RoboBin_Screen/) form an update for an existing Linux installation. The [kiosk page](RoboBin_Screen/RoboBin_Display.html) polls [the local server](RoboBin_Screen/dashboard.py) on port 8765. This server shows the latest controller state and accepts start, pause and exit requests. The separate [Al Dhafra Park dashboard](../Dashboard/) models park operations.

[run.py](RoboBin_Screen/run.py) uses OpenCV for camera frames, Ultralytics YOLO and PyTorch for detection, and pySerial for controller communication. A detection must be centred in the middle 30% of the frame along each axis. The confirmation logic looks for a single stable target over at least five hits and one second. The script checks wheel status before calling the arm module. Its stored poses include one bin target. The gesture video documents a separate test.

**Reproduction limits.** Full operation requires the team's `garbage_cycle.py`, its calibrated pose file, `festival_best.pt` and matching Arduino Uno firmware that responds to `LIVE30`. These are outside this package. Even the controller's preview mode imports the arm module. Use the standalone screen above for hardware-free review.

[install.sh](RoboBin_Screen/install.sh) backs up and replaces selected files under an existing `~/robobin` installation. [start_robobin.sh](RoboBin_Screen/start_robobin.sh) starts the controller and Chromium kiosk. [robobin](RoboBin_Screen/robobin) sends local operator commands. The launcher can activate physical equipment. The browser demo requires none of these scripts.
