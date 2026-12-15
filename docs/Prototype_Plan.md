# RoboBin prototype plan

The build includes a robotic arm, a separate bolt-on stand and four removable recycling bins. The checklist tracks mechanical assembly, electrical integration, camera-based litter positioning, stopping, navigation and sorting.

## Working-core checkpoint

The [Milestone 3 evidence page](Milestone_3_Working_Core.md) documents the scaled-down physical prototype, two outside-team wave-to-stop trials and recorded feedback. Camera angle and movement speed were adjusted following those trials. The final body and collection capacity are later design work. Planned bin labels were explained to participants. A screen to improve bin identity and communicate status is under consideration; see the [proposed bilingual display concept](../Images/Concepts/README.md).

## 1. Close the mechanical review

- [x] Develop the pickup-style cab, bolted cab/rear interface and two-layer chassis.
- [x] Model four removable bins and the separate bolt-on arm stand.
- [x] Reserve space for the battery, two motor drivers, Pi, ESP32, logic buck, sensor and camera.
- [x] Add wire slots, connector allowances and modeled screw-tool access.
- [x] Check individual part envelopes against the nominal E2 dual build volume.
- [ ] Resolve the deck and cab-driver-tray underside fastener conflicts listed in the [design review](Design_Review.md).
- [ ] Measure actual board variants, connectors, motor fasteners and M4 arm-standoff engagement.
- [ ] Verify the real RoArm-M2-S, gripper, payload and cables through pickup and drop motions for all four bins.

## 2. Complete electrical integration

- [ ] Measure motor operating and stall currents; confirm whether the two L298N drivers are suitable.
- [ ] Select battery-compatible regulation for the arm and Pi, then add the actual modules to CAD.
- [ ] Place distribution, fuse, isolation/stop hardware and connector service access.
- [ ] Produce a wiring diagram, wire-size/fuse schedule and labeled harness plan.
- [ ] Verify voltage compatibility, grounding and HC-SR04 signal interfacing with the ESP32.
- [ ] Bench-test power rails, shutdown behavior and driver temperatures.

## 3. Fabricate and assemble

- [x] Start physical prototyping with chassis prints and initial motor-driver placement; see the [build photos](../README.md#fabrication-progress).
- [ ] Select material and layer settings, accounting for outdoor heat, stiffness and actual loads.
- [ ] Review orientation, supports, short bridges, adhesion margins and tolerances in the E2 slicer profile.
- [ ] Trial-fit critical nut pockets, screw joints and module mounts before full production.
- [ ] Print the chassis, cab, bed, bins and arm stand; assemble using the verified BOM.
- [ ] Route and secure the harness, keeping it clear of wheels, moving joints and screw tools.

## 4. Set up the camera and measure litter position

- [ ] Connect the camera to the Pi or another USB host; check image quality, lighting, mounting angle and usable field of view.
- [ ] Calibrate lens distortion and camera intrinsics using a checkerboard of known dimensions. Measure the fixed camera height and orientation relative to the chassis and robotic arm base.
- [ ] Define the camera's 3D origin and coordinate axes. Distinguish real camera-to-item distance from pixel position in the image.
- [ ] Detect and classify litter, then select a target and its estimated ground-contact point.
- [ ] For the initial flat test surface, use a calibrated ground-plane mapping and measured camera pose to estimate the target's metric position and distance from the camera origin. Convert that position into chassis and robotic-arm coordinates.
- [ ] Validate position and distance estimates against measured target locations across the working area. Record errors and define the usable pickup region and confidence thresholds.

The RGB camera supplies images; metric distance is estimated from calibration and the known test plane. The initial method applies to target points on that plane. Uneven terrain or grasp points above it require further measurement and validation. Technical basis: [OpenCV camera calibration and coordinate transforms](https://legacy-docs.opencv.org/4.x/d9/d0c/group__calib3d.html) and [planar mapping](https://legacy-docs.opencv.org/4.x/d9/dab/tutorial_homography.html).

## 5. Develop the stopping mechanism

- [ ] Define a pickup stopping position using the measured litter coordinates and the robotic arm's validated reach.
- [ ] Reduce approach speed as the robot nears the target, command a controlled stop, and verify that the chassis remains stationary before moving the arm.
- [ ] Measure stopping distance and overshoot at different speeds and loads; use those results to set approach limits and clearances.
- [ ] Stop or pause driving when an obstacle enters the monitored front clearance, target position becomes unreliable, camera data becomes stale, or controller communication is lost.
- [ ] Integrate an accessible hardware emergency stop and a deliberate manual reset. Test the drive and arm responses before autonomous operation.

## 6. Develop the navigation mechanism

- [ ] Implement manual low-speed left/right drive control first, including motor direction, speed matching and controller communication.
- [ ] Start with local navigation in a bounded test area: search slowly, select detected litter, steer to align with it, and approach using repeated camera position estimates.
- [ ] Use the front ultrasonic sensor for obstacle monitoring in its measured field of view. Pause and choose a clear approach or request manual recovery when the route is blocked.
- [ ] Check actual wheel feedback. Add suitable position feedback before attempting waypoint navigation that depends on odometry; do not assume the existing motors provide encoders.
- [ ] Keep the robotic arm in its travel pose while driving. Resume navigation only after the pickup/drop cycle has finished and the arm has returned to that pose.

## 7. Integrate pickup, sorting and recovery

- [ ] Calibrate robotic-arm pickup poses and the four bin drop targets using the camera-to-arm coordinate transform.
- [ ] Integrate the operating sequence: search, detect/classify, estimate position, approach, stop, confirm stationary, pick up, deposit in the correct bin, stow the arm, and resume searching.
- [ ] Define retry, skip and manual-recovery behavior for uncertain detections, unreachable targets and unsuccessful pickups.
- [ ] Test detection accuracy, camera distance error, stopping error, obstacle response, pickup success and correct-bin placement using measured test cases.
- [ ] Measure loaded stability, runtime, temperatures and payload limits.

## 8. Prepare for Liwa

- [ ] Test the intended surface and operating conditions with a controlled prototype.
- [ ] Upgrade wheels, motors or chassis interfaces if terrain testing requires it.
- [ ] Assess dust protection, cooling and public demonstration operation.
- [ ] Improve recognizable bin identity and fit the planned waste-category labels.
- [ ] Evaluate the suggested onboard screen for status and disposal instructions, including user testing before choosing hardware.
- [ ] Record validated settings, assembly photos and results in this repository.

Navigation, autonomous sorting and all-terrain operation remain development goals. They are not demonstrated capabilities of the CAD package.
