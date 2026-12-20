# RoboBin | Tatweer Hackathon
## Start here

This is the project source archive. **final/** is the new integrated edition. **archive/last_live/** recreates the last dashboard and pickup setup discussed for the Pi, before wave integration. Keep this folder separate from the live installation. Extract the ZIP on the Pi into ~/robobin so the README is at ~/robobin/RoboBin_Code/README.md.

| What to run | Command from final/ | Hardware used |
|---|---|---|
| Wave recognition only | `python robobin_wave_drive.py` | USB camera, no motors |
| Wave and wheels | `python robobin_wave_drive.py --drive` | Camera, Uno, dashboard, no arm |
| Check arm and Uno | `python run.py check` | Serial feedback and wheel hold |
| Litter detection only | `python run.py preview` | Camera and festival_best.pt |
| Vision with waves, no movement | `python run.py preview --wave` | Camera and both detectors |
| Arm and camera with wheel power disconnected | `python run.py run --arm-only` | Camera and arm |
| Drive and pick up without gestures | `python run.py run` | Uno, camera, arm, dashboard |
| **All together, including wave** | **`python combined.py`** | Uno, camera, arm, dashboard and gestures |
| Combined, plastic bottles only | `python combined.py --bottle-only` | Same hardware |

### What was recovered

The original wave program from the earlier project conversation was not attached. The wave detector, wave driving entry point and combined gesture integration in final/ are **reconstructions**. The intended behavior here is a hand wave requesting a 10-second travel pause. The last live setup had a button and a dashboard stop request but no live gesture detector. Neither the speed flashed on the Pi nor the files currently installed there could be read remotely.

To save the exact local versions, including earlier wave scripts if still present, run this optional command on the Pi before replacing anything.

```bash
python3 ~/robobin/RoboBin_Code/collect_originals.py
```

It copies source files under ~/robobin, the CLI and desktop entry into a timestamped ZIP in your home directory. It skips this bundle, virtual environments, logs and weights. It does not upload anything. Inspect source for secrets before sharing. Original scripts stored elsewhere must be added separately. Earlier arm calibration and drive scripts mentioned only by name are not claimed as recovered.

## Setup on the Pi

1. Stop existing robot programs before testing. Use one program per camera and serial port. Disconnect drive power before flashing. Secure the chassis, lift the wheels, clear the arm and keep a hardware cutoff within reach. No obstacle avoidance, navigation or emergency stop is provided. Check the previous USB over-current and voltage issues before moving.
2. Use a Pi desktop session for the camera window. Start with the existing environment. The new detector uses the MediaPipe Hands API. Do not upgrade a working live environment without a backup. For an isolated trial use the commands below on 64-bit Raspberry Pi OS with Python 3.11.

```bash
cd ~/robobin/RoboBin_Code/final
python3 -m venv ~/robobin/wave-test
source ~/robobin/wave-test/bin/activate
python -m pip install -r requirements.txt
python -c "import cv2, serial, torch, ultralytics, mediapipe as mp; print(mp.solutions.hands)"
python robobin_wave_drive.py
```

Package versions are starting points, not a frozen export from the Pi. If using the existing ~/robobin/.venv, activate that environment instead and check imports first. The model is the supplied local YOLO checkpoint. Load only trusted weights. Close preview with T or Esc. Move an upright open palm left, right and back in view. Look for WAVE DETECTED in the terminal.

3. Upload **final/RoboBinDrive/RoboBinDrive.ino** from Arduino IDE on an Uno R3 or use the following commands with the AVR core installed. Close Serial Monitor after upload.

```bash
cd ~/robobin/RoboBin_Code/final
export PATH="$HOME/.local/bin:$PATH"
arduino-cli compile -b arduino:avr:uno RoboBinDrive &&
arduino-cli upload -b arduino:avr:uno -p /dev/ttyACM0 RoboBinDrive
python run.py check
```

The final handshake is LIVE60, with **60% PWM**, the last speed requested. Older LIVE30 and STRAIGHT1 builds are incompatible with this handshake. Change SPEED in the sketch and flash again to adjust duty cycle. The version string is a protocol identifier, not measured speed. Check wheel direction and stopping distance at low speed before running on the floor.

4. Run the combined demo from final/ and open the dashboard in a browser on the Pi at http://127.0.0.1:8765/ . Opening the HTML directly cannot sync it. Tap the bilingual start prompt twice, press S twice in the browser, or press S once in the camera window. Clear the arm before starting. The arm homes and opens before travel. Leave the camera application running throughout.

```bash
python combined.py
```

### What each part does

| Source in final/ | Responsibility |
|---|---|
| hand_wave.py | MediaPipe hand landmarks and side-to-side gesture timing |
| robobin_wave_drive.py | Wave preview or camera and wheel driving without YOLO or RoArm operation |
| combined.py | Selects run mode with gesture recognition |
| run.py | Single camera capture, model inference, target confirmation, Uno heartbeat, arm and dashboard orchestration |
| festival_best.pt | Original trained YOLO weights for Plastic Bottle, Drink Can, Disposable Cup, Chips Packet, Plastic Wrapper, Tissue, Food Container and Plastic Bag |
| garbage_cycle.py | M2-S pose, voltage and torque checks, movement, gripper and disposal sequence |
| roarm_poses.json | Original home, pickup and bin calibration in radians. Back up before editing. The cycle supplies separate gripper angles. |
| RoboBinDrive/RoboBinDrive.ino | 4WD Timer1 PWM, D12 pause and serial timeout |
| dashboard.py and RoboBin_Display.html | Local state API, bilingual screen, embedded warning recording and operator controls |
| robobin | Local command line client used through SSH |
| start_robobin.sh and install_autostart.sh | Desktop launcher and optional installation |
| requirements.txt | Suggested Pi Python dependencies |

### Operation and limits

- One camera supplies both models. A wave needs an open hand and two horizontal direction reversals within 2.6 seconds. Each sweep is at least 7.5% of the image width. Tracking gaps over 0.55 seconds reset progress. There is a 10-second cooldown. During driving a recognized wave sends P, just like the screen pause. Preview only prints the event. A downward-facing camera may miss raised hands. Test camera framing before relying on gestures.
- All four wheels receive forward drive. A target center within the yellow middle 30% of the frame requests a stop. One object at 55% confidence or higher must stay within 25 pixels of its initial center for at least five frames and one second. A detected hand prevents confirmation in wave mode. A missing target for three frames cancels confirmation. Multiple targets keep the robot waiting.
- After a hold acknowledgement the program waits 0.5 seconds, then runs open, lower, grip, bin, release and return to home. Driving resumes after the home check. Five empty frames rearm pickup. The program neither measures actual wheel speed nor verifies a successful grasp. Align the camera center with the saved pickup position. No tracking runs during the blocking arm cycle. A hand or button cannot reliably stop a moving arm.
- D12 and P pause wheel travel for 10 seconds. A held D12 extends the pause until release. The pause can end automatically. Keep body parts out of the arm path. The ultrasonic sensor is intentionally disabled. For a long stop exit the application and use the physical cutoff as needed.

### Wiring and protocol

| Connection | Setting |
|---|---|
| Uno R3 to Pi | USB /dev/ttyACM0, 115200 baud |
| RoArm to Pi | USB /dev/ttyUSB0, 115200 baud, separate arm power |
| Webcam | Logitech C270, /dev/video0, 640 × 480 request |
| L9110S A, B, C, D inputs | D2/D3, D4/D5, D6/D7, D8/D9. A and C reversed |
| Pause switch | NO to D12, COM to GND, internal pull-up |
| Ultrasonic | D10/D11 unused here. Historical builds use D10 TRIG and D11 ECHO |
| Motor power | Correctly rated external driver supply and shared logic ground. Do not power the motors from USB. |

The Uno accepts V for firmware identification and hold, D for drive, H for hold and P for pause. Its replies are LIVE60, DRIVE, HOLD or BUTTON. It disables motor output after 450 ms without drive refresh. The Pi sends refreshes in a background thread. A blocked camera loop can take up to about 1.8 seconds to stop refreshing. The arm uses T105 feedback and T1051 replies. Flags for all four joints must be present and enabled. The program accepts arm supply feedback from 7 to 12.6 V. Port overrides are --uno, --arm and --cam.

## SSH and automatic startup

When the program runs on the Pi desktop, use a second terminal or SSH session. The dashboard listens on the Pi loopback address only. Run the following separately from final/.

| Command | Effect |
|---|---|
| `bash robobin status` | Print display state and ready flag |
| `bash robobin start` | Request homing and movement when ready. Keep the path clear. |
| `bash robobin pause` | Request a 10-second pause when driving |
| `bash robobin stop` | Exit the application, including its server. An arm command may finish. |

The launcher expects ~/robobin/.venv. If you used ~/robobin/wave-test, edit the source line in start_robobin.sh to activate that environment first. After manual verification, run `bash install_autostart.sh` from final/. This backs up the previous robobin desktop entry and CLI, installs replacements and starts at the next graphical login. Configure desktop autologin separately if wanted. The browser has a dedicated kiosk profile using basic password storage. Avoid saving passwords there. This launcher waits for an operator start. To undo, restore the timestamped backups or remove the newly installed entries if no previous versions existed.

## Troubleshooting

| Symptom | First check |
|---|---|
| HTTP 409 | Check status and ~/robobin/startup.log. Start requires idle mode, fresh camera, recent HOLD and no button pause. BUTTON also displays as stopped. An already active program rejects a second start. |
| Connection refused | Check the log. After stop, relaunch from the Pi desktop with bash start_robobin.sh. |
| Unexpected BUTTON | Sources include D12, browser, SSH pause or the new wave path. Look for WAVE DETECTED. Test each separately with the wheels lifted. |
| No T1051 or serial I/O failure | Check ports, external power and other processes. Run python -m serial.tools.list_ports -v. |
| USB disconnect or over-current | Stop testing, disconnect power and inspect cables and supply. Check recent kernel messages and vcgencmd get_throttled. |
| Camera too slow | Compare preview with and without --wave. Slow inference can prevent readiness or trigger a stop. |
| Dashboard looks wrong | Inspect the actual desktop resolution, browser profile and kiosk mode. The earlier X11 launcher is in archive/last_live. |

## Historical source map

Archive folders are references. Use each version with its matching software and hardware. Some original scripts move an arm directly. Inspect them before use.

| Archive path | What it preserves |
|---|---|
| windows/ | Supplied auto_pickup_full_5s.py, garbage_cycle.py, original HTML demo with embedded audio, checkpoint and calibration |
| robobin_pi.py | Separate camera, teach, trial and automatic pickup tests with a different calibration format |
| RoboBin/ | Raspberry Pi port of the original camera and arm scripts |
| RoboBin_All/ | Initial wheel, ultrasonic, button, camera and pickup integration |
| run_cycle.py | Replacement drive and stop sequencing for RoboBin_All |
| RoboBinDrive/ | Standalone distance-reporting sketch with R diagnostics |
| RoboBin_Full/ | Matching G/R telemetry and ultrasonic-enabled controller, including sonar test |
| RoboBin_Straight/ | STRAIGHT1 firmware, 50% PWM, no ultrasonic checks |
| RoboBin_Live/ | LIVE30, 30% PWM, three display states and screen pause |
| screen_test/ | Screen and SSH update, operator start, 30% source |
| last_live/ | Recreated last requested 60% edit and X11 launcher, still LIVE30 for compatibility. No hand detector. |

Historical READMEs describe their own versions. Test logs, passwords, chat transcripts and machine-specific SSH details are excluded. Model copies are repeated so each archived build stays usable independently.

## Verification

Run from RoboBin_Code with the robot application closed and port 8765 free. These tests use simulated inputs and do not drive hardware.

```bash
python3 tests/sweep.py
g++ tests/uno.cpp -o /tmp/robobin_unotest && /tmp/robobin_unotest
python3 tests/integration.py
```

The tests cover the wave timing, simulated Uno outputs and pause timer, SSH request, pause command, wheel hold, pickup call and driving resume. The simulated serial reply does not reproduce the full ten-second pause. The Arduino test is a host C++ simulation, not an AVR compilation. Live recognition, audio, camera speed, motor performance and physical alignment require validation on the robot.
