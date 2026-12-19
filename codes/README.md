# RoboBin code

| Component | Start here |
| --- | --- |
| Raspberry Pi | [Controller](RoboBin_Screen/run.py), [display server](RoboBin_Screen/dashboard.py) and [bilingual screen](RoboBin_Screen/RoboBin_Display.html) |
| Arduino Uno | [Motor, distance sensor and button firmware](RoboBin_Live/RoboBin_Live.ino) |
| Vision | [Wave detection](RoboBin_Screen/wave_stop.py), [hand model](RoboBin_Screen/hand_landmarker.task) and [litter detector](RoboBin_Screen/festival_best.pt) |
| Robotic arm | [Movement code](RoboBin_Screen/garbage_cycle.py) and [example poses](RoboBin_Screen/roarm_poses.json) |
| Simulation | [Al Dhafra Park dashboard](Dashboard/) and [visitor screen](Display-Preview.html) |
| Tests | [Hardware-free input checks](RoboBin_Screen/test_inputs.py) |

## The onboard screen

[Download the interactive preview](https://raw.githubusercontent.com/maherrrrr99/RoboBin/main/codes/Display-Preview.html) and open the saved HTML file locally. Use the arrow keys to change screens or let them cycle every 6.5 seconds. Press **Request stop** while green. Enable sound to hear the Arabic and English warning on amber. This simulation has no connection to a robot.

| Screen | Meaning for visitors |
| --- | --- |
| Green · Moving | Wave or press the button to request a stop. |
| Red · Stopped | Use the bin matching the material on the display. |
| Amber · Keep clear | Keep a safe distance. The warning repeats with sound enabled. |

Run `python build_preview.py` with Python 3 to regenerate the preview from the kiosk HTML. Only the preview substitutes a timer for live state polling.

## Code on the prototype

The [controller and display files](RoboBin_Screen/) form an update for an existing Linux installation. The [kiosk page](RoboBin_Screen/RoboBin_Display.html) polls [the local server](RoboBin_Screen/dashboard.py) on port 8765. This server shows the latest controller state and accepts start, pause and exit requests. The separate [Al Dhafra Park dashboard](Dashboard/) models park operations.

[run.py](RoboBin_Screen/run.py) uses OpenCV for camera frames, Ultralytics YOLO and PyTorch for detection, and pySerial for controller communication. A detection must be centred in the middle 30% of the frame along each axis. The confirmation logic looks for a single stable target over at least five hits and one second. The script checks wheel status before calling the arm module. Its stored poses include one bin target. The gesture video documents a separate test.

## Camera and visitor controls

Use Python 3 with OpenCV, Ultralytics, PyTorch and pySerial. The optional wave feature requires MediaPipe Tasks. From RoboBin_Screen run `python3 run.py preview --wave` on Raspberry Pi OS with a USB camera. Open http://127.0.0.1:8765 for the bilingual display. Preview simulates movement and a ten-second pause without opening serial devices. Press T in the camera window to quit. Run `python3 test_inputs.py` for hardware-free checks.

* festival_best.pt is a YOLO11n detector trained on [TACO](https://github.com/pedropro/TACO) photos covering eight litter categories. Validation mAP50 was 0.229. Expect missed objects and false detections.
* hand_landmarker.task is the [MediaPipe Hand Landmarker](https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task). wave_stop.py checks an open palm moving sideways and back. It needs a visible hand. A floor-only view may miss visitors. Use --wave or set ROBOBIN_WAVE=1 for the launcher. This new integration is separate from the recorded prototype tests.
* [RoboBin_Live.ino](RoboBin_Live/RoboBin_Live.ino) adapts the supplied Uno sketch to the Pi protocol. L9110S pairs D2/D3, D4/D5, D6/D7 and D8/D9 drive motors A through D with A and C reversed. HC-SR04 uses D10 trigger and D11 echo. The D12 button connects to ground with INPUT_PULLUP. Stop at 30 cm or invalid echo. Require three readings of 35 cm or more to clear. Button and P pause for ten seconds, extended while the button stays down.
* At 115200 baud V returns LIVE30, H requests hold, D refreshes a 450 ms drive lease, P requests pause. Responses include HOLD, DRIVE, BUTTON, BLOCKED and DISABLED. Wheel output defaults off. The original standalone firmware drives autonomously and lacks these commands. Keep it separate.
* garbage_cycle.py uses example roarm_poses.json for one fixed pickup and bin. Confirm calibration and clearances for your own setup. Live mode can move the arm even with wheel output disabled. The button and vision are not emergency stops. Already issued arm commands may finish. Bench-test with hardware isolated before use. No physical integration test has been performed on this package.

[install.sh](RoboBin_Screen/install.sh) backs up and replaces selected files under an existing `~/robobin` installation. [start_robobin.sh](RoboBin_Screen/start_robobin.sh) starts the controller and Chromium kiosk. [robobin](RoboBin_Screen/robobin) sends local operator commands. The launcher can activate physical equipment. The browser demo requires none of these scripts.
