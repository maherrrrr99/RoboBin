# RoboBin

RoboBin is a robot project for improving waste management in outdoor and public spaces across Al Dhafra, with a scaled prototype intended for the Liwa Festival. The design combines a pickup-style chassis, a **robotic arm** and four removable recycling bins for plastic, glass, paper and cans.

![RoboBin prototype CAD with robotic arm](Images/prototype-with-arm.png)

The robotic arm is included in the build. The current working core is an **intentionally scaled-down prototype before the final design**, with a physical pickup-and-deposit trial, two outside-team wave-to-stop/collection interactions, camera litter detection and a gesture-stop display. The CAD layout below describes the intended complete build; the filmed demonstration uses an open chassis and temporary collection box.

## Milestone 3: Working core

[Open the working-core evidence and tester record](docs/Milestone_3_Working_Core.md).

![Al Dhafra Park operations dashboard with the proposed robot route — simulation](Images/Milestone3/dashboard-al-dhafra-park.jpg)

**Al Dhafra Park dashboard:** proposed route, charging point, battery status and bin levels. All values are simulated. The [evidence page](docs/Milestone_3_Working_Core.md) also includes six captioned video stills, two external tester records and the changes made from feedback.

- [Robotic-arm pickup and deposit video](Media/Milestone3/robotic-arm-pick-and-place.mp4)
- [Two collection-interaction recordings and camera demonstrations](Media/Milestone3/README.md)
- [Interactive operations dashboard — simulation](Dashboard/README.md)

The two outside-team trials used the scaled physical prototype in a simulated public-use scenario. Tester feedback led to camera-angle and movement-speed adjustments. Planned labelled bins were explained; clearer bin identity and an onboard display are being considered for the next design. The separate dashboard models routing, battery swaps, solar charging and bin levels; it is not live robot telemetry.

[Submission-ready English text](docs/Milestone_3_Submission.md) · [Proposed bilingual screen concept](Images/Concepts/README.md)

## Fabrication progress

Physical prototyping has started with the chassis prints and initial component placement.

| 3D printing | Initial component placement |
| --- | --- |
| <img src="Images/Build/chassis-on-printer.png" alt="White chassis component on the 3D printer bed" width="360"> | <img src="Images/Build/printed-chassis-motor-driver.png" alt="Printed chassis with an L298N motor driver positioned inside" width="360"> |
| Chassis component on the printer bed. | Printed chassis with an L298N motor driver positioned for an initial layout check. |

## Project files

| Resource | Link |
| --- | --- |
| Complete robot assembly with arm | [Assembly STEP](CAD/RoboBin_Assembly.step) |
| Individual printable parts, including the arm stand | [10 STEP files](CAD/Parts) |
| Bill of materials and fasteners | [Excel workbook](BOM/RoboBin_BOM.xlsx) / [Markdown BOM](BOM/BOM.md) |
| Component layout and prototype views | [Images](Images) |
| Dimensions, interfaces and assembly checks | [Design notes](docs/Design_Review.md) |
| Development stages | [Prototype plan](docs/Prototype_Plan.md) |

The CAD was developed in **Autodesk Inventor 2026**. STEP files provide neutral solid geometry for review and import. The CAD renderings show the proposed prototype, with simplified reference shapes for the arm and electronics; the fabrication photos above show the physical build progress. The original Inventor feature history, STL files and printer jobs are not included in this package.

## Mechanical layout

A longer cab module carries the front motor mounts and bolts to a one-piece rear chassis. The hood/cab shell is a separate one-piece print. The lower layer houses electronics and the battery; the upper pickup bed holds the arm and bins.

![RoboBin two-layer component layout](Images/component-layout.svg)

- **Lower cab:** goBILDA 12 V NiMH battery, first L298N driver and lead/fuse service space. The HC-SR04 is built into the nose, exposing only its two transducers.
- **Lower rear chassis:** Raspberry Pi 4 provision near the cab, ESP32 and logic buck along one side, and a second L298N driver toward the rear. Slots, side openings and connector allowances provide wire-routing and service space.
- **Upper bed:** four removable bins arranged around the central robotic arm and its bolt-on stand.
- **Cab roof:** Logitech C270 camera provision, connected to the Pi or another USB host.

The motor interface uses four existing L-brackets with a **30 × 24 mm** foot-hole pattern and approximately **60 mm wheels**. The battery case is **122.4 × 42.4 × 43.6 mm**, with a **130 × 50 mm** internal tray footprint. The arm's four M4 standoffs use the measured **60 × 50 mm** pattern.

## Printing

Each printable part fits the nominal **Raise3D E2 dual-extruder envelope of 295 × 240 × 240 mm**. The rear chassis is 285 × 225 × 70 mm; the cab hood is 180 × 225 × 127 mm. Print the motor-driver tray twice, giving **11 printed pieces from 10 part files**. The arm stand prints separately and bolts to the chassis.

Wall and floor thicknesses were reduced where practical while retaining thicker motor lands and structural joints. Brim, supports and selected printer-profile clearances are checked during slicing.

## Build plan

1. Check actual hardware, connector access and the two underside fastener clearances recorded in the design notes.
2. Fit the arm/Pi power supplies and distribution hardware, then assemble the chassis, arm and bins.
3. Set up and calibrate the camera, estimate litter position and distance from its origin on a measured test plane, and convert target coordinates into the robotic arm's frame.
4. Develop the stopping mechanism: slow the approach, stop at a reachable pickup position, and confirm the chassis is stationary before arm movement. Include obstacle, communication-loss and emergency-stop responses.
5. Develop low-speed navigation using camera-based target alignment and front ultrasonic obstacle monitoring, then connect searching, approach and stopping into one sequence.
6. Calibrate pickup and four bin drop poses, integrate waste sorting, and return the arm to its travel pose before driving again.
7. Test distance estimates, stopping accuracy, obstacle response, sorting, loaded stability, runtime and the intended driving surface before the festival demonstration.

The [detailed prototype plan](docs/Prototype_Plan.md) covers camera calibration, distance estimation, stopping, navigation and integration. The [design notes](docs/Design_Review.md) contain the specific fit and power checks. The existing wheels and motors are the prototype starting point; terrain upgrades can follow testing.
