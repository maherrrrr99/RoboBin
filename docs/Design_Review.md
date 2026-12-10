# RoboBin design notes

The robot includes the RoArm-M2-S on its separate printed stand. These notes record the model dimensions, completed CAD checks and specific assembly checks from the BOM audit.

## Dimensions and interfaces

All dimensions are millimetres. The structural rear chassis and cab floor are separate modules bolted together; the rear chassis itself remains one printable part.

| Interface | Current geometry |
| --- | --- |
| Rear chassis | 285 × 225 × 70 |
| Upper bed deck | 285 × 225 × 31 |
| Structural cab floor | 224 × 225 × 76 including splice tongue and bumper |
| One-piece cab hood | 180 × 225 × 127 |
| Four bin bodies | Nominal 75 × 100 × 125 each; labels increase one envelope to 100.5 |
| L298N removable tray | 70 × 70 × 4; two copies |
| Arm stand | 112 × 94 × 90 |
| Motor bracket | 40 × 43 × 3 foot; four holes on 30 × 24 centres |
| Arm standoffs | Four M4 clearance holes on measured 60 × 50 centres |
| Stand-to-chassis feet | Separate 72 × 78 pattern; four M4 fixings |
| Battery case / tray footprint | 122.4 × 42.4 × 43.6 / 130 × 50 internal |

The arm plate remains 6 mm thick at model Z = 90–96. Its height was retained to preserve the earlier bin/reach arrangement. The stand prints separately and bolts to the chassis. M4 standoff thread and usable engagement still need physical confirmation.


## Component and wiring reservations

The lower deck provides two nominal 50 × 50 × 35 L298N module envelopes, a classic ESP32, Raspberry Pi 4 provision and a nominal 50 × 27 × 22 logic buck. Generic boards differ; these envelopes do not prove every vendor module fits. Connector exits, tool corridors, cable slots and service/removal paths are provided. Final cable bends and lacing must be checked with real parts.

The HC-SR04 PCB sits inside the cab nose with rear wiring space; only the two transducers show outside. The C270 is represented on the cab roof. Camera and arm shapes are simplified references, not manufacturer production CAD.

![Lower electronics and service access](../Images/electronics-layout.png)

## Checks already performed on the modeled geometry

- The assembly with the arm reported zero static solid overlaps across 68 modeled occurrences.
- Forty-four modeled tool/wiring probes and 21 sampled service positions passed the existing CAD checks.
- All 10 included printable parts were one connected solid and within the nominal E2 dual 295 × 240 × 240 build box.
- Installed printed-solid volume is about 2,237.2 cm³. The driver tray is counted twice. This is CAD solid volume, not sliced filament or print time.

These checks apply to the modeled objects and sampled positions. The subsequent nut/washer audit found the conflicts below. Full arm motion with the actual kit, harness and payload, structural capacity, thermal performance and printability are not validated by static clearance checks.

## Assembly and power checks

| Finding | Required action |
| --- | --- |
| Front underside deck hardware at rear-chassis coordinates (8, 8) and (8, 217) | A 7 mm outside-diameter washer extends approximately 1.5 mm into the cab tongue region. Add local relief or revise the joint; check nut and tool clearance. |
| Cab driver-tray underside hardware at (−43, 75) and (−43, 135) | Washers extend approximately 0.5 mm into the tongue starting at X = −40. Provide relief or revise fastening and verify assembly access. |
| Arm / Pi regulators, distribution and isolation/stop hardware | Items are included in the BOM but their final modules and mounts have not been placed in the assembly CAD. Select sizes and ratings, then revise the layout. |
| Arm and Pi supplies | A nominal 12 V NiMH pack is not a regulated 12 V source. The arm BOM check uses a 7–12.6 V input limit and 12 V / 5 A recommendation. Select a suitable regulated arm supply; provision a suitable 5.1 V / 3 A Pi supply. Do not assume the generic logic buck supplies both. |
| Motor and arm screws | Confirm motor-face thread, count and permitted depth. Confirm the apparent M4 arm standoff thread and depth; listed screw lengths remain trial-fit selections. |
| Harness retention | Board lacing slots are approximately 2.4–2.5 mm; use suitable thin lacing cord rather than assuming 2.5 mm ties fit. Battery strap slots are 9 mm wide; provision 6–8 mm straps. |
| Raspberry Pi fixings | BOM uses M2.5 through-bolts and 5 mm plain spacers, replacing the earlier female-spacer placeholder. Check actual assembly stack. |
| Terrain and loading | Existing 60 mm wheels and motors are a prototype starting point. No sand rating, payload, slope, stability, stall-current or runtime claim has been established. |

## Printing review

![Proposed stand print orientation](../Images/arm-stand-print-orientation.png)

The rear chassis, cab floor, upper deck and hood are each one-piece files. Print the driver tray twice and include the arm stand: the build uses 10 unique files and 11 physical printed pieces.

For the stand, the proposed orientation places the broad 6 mm arm plate on the bed with the legs upward. Foot webs use 45-degree slopes; short bridges and nut-pocket ceilings still require slicer review. Nominal envelope checks exclude brim, support and selected printer-profile constraints. No slicer time, filament estimate, STL or G-code has been generated.


See the [BOM notes](../BOM/BOM.md#fit-and-power-checks) for item-specific fit, power and purchasing assumptions.
