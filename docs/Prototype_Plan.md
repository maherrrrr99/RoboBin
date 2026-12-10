# RoboBin prototype plan

The build includes the RoArm-M2-S robotic arm, a separate bolt-on stand and four removable recycling bins. The checklist tracks mechanical assembly, electrical integration and commissioning.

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

## 4. Bring up the robot

- [ ] Implement ESP32 drive control and communications.
- [ ] Integrate the C270 with the Pi or another USB host and develop detection/classification.
- [ ] Calibrate robot coordinates, arm pickup poses and four bin drop targets.
- [ ] Test controlled driving, obstacle response, sorting and fault recovery.
- [ ] Measure loaded stability, runtime, temperatures and payload limits.

## 5. Prepare for Liwa

- [ ] Test the intended surface and operating conditions with a controlled prototype.
- [ ] Upgrade wheels, motors or chassis interfaces if terrain testing requires it.
- [ ] Assess dust protection, cooling and public demonstration operation.
- [ ] Record validated settings, assembly photos and results in this repository.

Navigation, autonomous sorting and all-terrain operation remain development goals. They are not demonstrated capabilities of the CAD package.
