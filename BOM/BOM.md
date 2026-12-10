# RoboBin bill of materials

[Download the editable Excel workbook](RoboBin_BOM.xlsx). This Markdown snapshot follows the 2026-12-09 BOM; the publication date is 2026-12-10.

The build includes the robotic arm. Quantities below include the arm and Pi; the base, arm and Pi contributions remain visible for purchasing. Buy quantities include suggested spares and subtract the recorded stock; stock is a planning assumption to verify, not an inventory audit. Lengths and hold/clearance items require the fit checks before purchase.

The workbook contains editable options, spare counts and stock counts. Its four tabs cover Hardware, Materials, Printed parts, and Fit and power checks. No prices or supplier availability are assumed.

## Fasteners and assembly hardware

| Item | Base | Arm hardware | Pi add-on | Needed with arm + Pi | Spares | Stock | Buy | Unit | Status / use |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| M3 x 12 mm countersunk screws, 90 deg | 16 | 0 | 0 | 16 | 4 | 0 | 20 | pcs | Trial fit: Motor brackets: 4 feet x 4. 6 mm chassis + 3 mm bracket. Use plain nuts, not taller Nyloc nuts. F01. |
| M3 x 80 mm countersunk screws, 90 deg | 6 | 0 | 0 | 6 | 2 | 0 | 8 | pcs | Clearance: Upper deck: six 70 mm posts + 6 mm deck. Two front underside nuts/washers need tongue relief. F02. |
| M3 x 20 mm countersunk screws, 90 deg | 8 | 0 | 0 | 8 | 2 | 0 | 10 | pcs | Clearance: Two driver trays x 4. Nominal stack 13 mm. Two cab-tray underside washers touch the splice edge. F03. |
| M3 x 50 mm button-head screws | 4 | 0 | 0 | 4 | 2 | 0 | 6 | pcs | Trial fit: Hood: four posts. Rear pair also passes through 6 mm tongue. Washers above and below; Nyloc nuts. F04. |
| M3 plain full hex nuts, 5.5 mm AF | 22 | 0 | 0 | 22 | 8 | 0 | 30 | pcs | Trial fit: 16 motor-foot nuts + 6 upper-deck nuts. Nominal nut height 2.4 mm. Review F01 and F02. |
| M3 Nyloc nuts, 5.5 mm AF | 12 | 0 | 0 | 12 | 4 | 0 | 16 | pcs | Trial fit: 8 driver-tray nuts + 4 hood nuts. Taller than plain nuts. Verify actual height. F03 and F04. |
| M3 flat washers, about 7 mm OD x 0.5 mm | 38 | 0 | 0 | 38 | 12 | 0 | 50 | pcs | Clearance: 16 motor + 6 deck + 8 tray + 8 hood. Standard-OD washers need the local clearances in F02 and F03. |
| M4 x 16 mm countersunk screws, 90 deg | 4 | 0 | 0 | 4 | 2 | 0 | 6 | pcs | Trial fit: Cab-to-bed joint: four bolts through 12 mm total plastic into captive nuts. No washer under countersunk heads. F05. |
| M4 x 16 mm button-head screws | 0 | 4 | 0 | 4 | 2 | 0 | 6 | pcs | Trial fit: stand to chassis. 6 mm floor + 6 mm foot; washers under bolt heads. F06. |
| M4 x 12 mm button-head screws | 0 | 4 | 0 | 4 | 2 | 0 | 6 | pcs | Confirm length: Arm standoffs: nominal 5.2 mm engagement after 6 mm plate + 0.8 mm washer. Measure female thread depth first. F07. |
| M4 plain full hex nuts, 7 mm AF | 4 | 4 | 0 | 8 | 2 | 0 | 10 | pcs | Trial fit: 4 cab-joint nuts + 4 stand-foot nuts. Nominal 3.2 mm height; traps are 7.3 mm AF. Do not substitute Nyloc. F05/F06. |
| M4 flat washers, about 9 mm OD x 0.8 mm | 0 | 8 | 0 | 8 | 2 | 0 | 10 | pcs | Trial fit: 4 stand attachment washers + 4 arm-standoff washers. Inside modeled 10 mm head/washer reservations. |
| M2.5 x 20 mm pan-head screws | 0 | 0 | 4 | 4 | 2 | 0 | 6 | pcs | Trial fit: Pi through-bolts: floor 6 + spacer 5 + PCB 1.6 mm. Nuts above PCB; do not overtighten. F08. |
| M2.5 plain hex nuts, 5 mm AF | 0 | 0 | 4 | 4 | 2 | 0 | 6 | pcs | Trial fit: One per Pi through-bolt, above PCB. Nominal nut height 2 mm. F08. |
| M2.5 flat washers, OD at most 6 mm | 0 | 0 | 8 | 8 | 2 | 0 | 10 | pcs | Trial fit: Two per Pi through-bolt. Underfloor head/washer reservation is 6.5 mm diameter x 3 mm high. F08. |
| Plain spacers, 5 mm long, ID 2.7 mm, OD 5 mm | 0 | 0 | 4 | 4 | 2 | 0 | 6 | pcs | Trial fit: Pi: unthreaded metal or nylon sleeves for the through-bolt scheme. Avoid two opposing screws in a 5 mm female standoff. F08. |
| Motor-to-bracket face screws, nominal M3 | 24 | 0 | 0 | 24 | 6 | 0 | 30 | pcs | Hold: Allowance only: up to 6 per motor. Actual motor thread, number of holes and safe screw length remain unknown. Reuse supplied screws. F09. |

## Components and materials

| Item | Base | Arm hardware | Pi add-on | Needed with arm + Pi | Spares | Stock | Buy | Unit | Status / use |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| Existing DC geared motors | 4 | 0 | 0 | 4 | 0 | 4 | 0 | pcs | Existing: Existing four motors from photos. Confirm voltage and stall current before sizing wires, fuses and drivers. P04. |
| Existing 60 mm wheels with hubs/retainers | 4 | 0 | 0 | 4 | 0 | 4 | 0 | pcs | Existing: Reuse complete wheel/hub assemblies. Retainer thread and shaft fit were not modeled; replace missing factory hardware to suit actual hubs. |
| Existing 40 x 43 x 3 mm motor L-brackets | 4 | 0 | 0 | 4 | 0 | 4 | 0 | pcs | Existing: 30 x 24 mm foot-hole pattern. Motor foot screws are listed on Hardware; factory motor internals are excluded. |
| goBILDA 3100-0012-0020 NiMH battery | 1 | 0 | 0 | 1 | 0 | 1 | 0 | pcs | Existing: 12 V nominal, 3000 mAh, XT30 MH-FC. Existing battery already has a 20 A ATM mini-blade fuse. P01. |
| ESP32 classic development board | 1 | 0 | 0 | 1 | 0 | 0 | 1 | pcs | Confirm variant: Separate chassis controller. Match actual USB socket, board outline and headers to CAD reservation; arm has its own controller. |
| L298N dual H-bridge modules with heatsinks | 2 | 0 | 0 | 2 | 0 | 0 | 2 | pcs | Confirm rating: Two modules for four motors. Check stall current, cooling, flyback diodes and regulator jumpers against actual modules. P04. |
| Logitech C270 USB camera | 1 | 0 | 0 | 1 | 0 | 0 | 1 | pcs | Confirm host: Camera and its captive USB lead. Pi is included as onboard USB host; an external computer is the alternative. P06. |
| HC-SR04 ultrasonic module | 1 | 0 | 0 | 1 | 0 | 0 | 1 | pcs | Confirm variant: Nominal 45 x 20 mm PCB, 26 mm transducer centres. Fit the real connector inside the recessed cab holder. P05. |
| 5 V logic buck converter, continuous current verified | 1 | 0 | 0 | 1 | 0 | 0 | 1 | pcs | Confirm rating: ESP32 and HC-SR04 rail. CAD has one nominal 50 x 27 x 22 mm converter reservation; verify load, thermal rating and actual size. |
| RoArm-M2-S complete kit with factory controller | 0 | 1 | 0 | 1 | 0 | 1 | 0 | pcs | Existing: Reuse arm, servos, supplied stand-offs and factory cabling. Only the four chassis-interface screws are added on Hardware. |
| Regulated 12 V arm supply, 5 A continuous provision | 0 | 1 | 0 | 1 | 0 | 0 | 1 | pcs | Space needed: Buck-boost for battery operation, or supplied adapter for bench work. Arm limit is 7-12.6 V. Converter/mount not reserved in RoboBin. P02. |
| Arm DC power lead matching the selected regulator | 0 | 1 | 0 | 1 | 0 | 0 | 1 | pcs | Hold: Match the arm socket, polarity and connector current rating. Verify plug size and supplied kit contents before buying. P02. |
| Raspberry Pi 4 Model B | 0 | 0 | 1 | 1 | 0 | 0 | 1 | pcs | Optional host: Included by default for the C270 onboard USB host. Set Pi inclusion to 0 if using an external host. P06. |
| Dedicated 5.1 V Pi regulator, at least 3 A continuous | 0 | 0 | 1 | 1 | 0 | 0 | 1 | pcs | Space needed: 15 W class output plus assessed peripheral demand. Extra converter and mount are not reserved in RoboBin. Do not assume a generic LM2596 is adequate. P03. |
| USB-C Pi power lead, at least 3 A rated | 0 | 0 | 1 | 1 | 0 | 0 | 1 | pcs | Confirm variant: Must work with selected regulated 5 V supply. USB-C connector implementation and voltage drop need verification. P03. |
| microSD card for Raspberry Pi OS | 0 | 0 | 1 | 1 | 0 | 0 | 1 | pcs | Planning: 32 GB planning allowance. Use capacity and performance required by the chosen OS/image. |
| Low-profile Pi 4 heatsink set | 0 | 0 | 1 | 1 | 0 | 0 | 1 | pcs | Fit check: Select after board installation and check the cooler against cable access and actual thermal load. No fan mount is provided. |
| 10-cell NiMH smart charger with mating XT30 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | pcs | Hold: Match the actual pack label: photo says 0.9 A; current manufacturer manual/charger says 1 A. Confirm acceptable charge rate before purchase. P01. |
| XT30 FH-MC mating battery pigtail, 16 AWG | 1 | 0 | 0 | 1 | 0 | 0 | 1 | pcs | Confirm connector: Battery uses MH-FC. Match physical housing, contacts and polarity; vendor male/female naming can differ. P01. |
| Insulated DC power distribution block | 1 | 0 | 0 | 1 | 0 | 0 | 1 | pcs | Space needed: Branch distribution; inline fuse holders are counted separately. If using a fused distribution board, omit duplicate holders. Current and mount need checking. P04. |
| Main DC isolation switch and insulated terminals | 1 | 0 | 0 | 1 | 0 | 0 | 1 | pcs | Hold: Select DC voltage/current rating for actual maximum current and existing 20 A battery fuse. Cutout/mount not modeled. P04. |
| Latching motion-stop circuit, DC rated | 1 | 0 | 0 | 1 | 0 | 0 | 1 | set | Hold: Switch motor/arm power directly only if rated, otherwise use a suitable relay/contactor. Specify after current test; mount not modeled. P04. |
| Inline branch-fuse holders | 3 | 1 | 1 | 5 | 0 | 0 | 5 | pcs | Confirm rating: Two motor-driver branches + logic branch; one additional branch each for arm and Pi. Select fuse types and mounting space. P04. |
| Branch fuses sized to loads and wire ratings | 3 | 1 | 1 | 5 | 2 | 0 | 7 | pcs | Hold: Ratings cannot be fixed until motor stall and converter input currents are known. Battery main fuse is already fitted. P04. |
| 20 A ATM mini-blade replacement fuses | 2 | 0 | 0 | 2 | 0 | 0 | 2 | pcs | Service spare: Two service spares for existing battery fuse. Do not increase the pack fuse rating. P01. |
| Red stranded power wire, 16 AWG | 2 | 0 | 0 | 2 | 0 | 0 | 2 | m | Allowance: Planning length for short main/branch runs. Validate gauge, insulation and route against measured current. P04. |
| Black stranded power wire, 16 AWG | 2 | 0 | 0 | 2 | 0 | 0 | 2 | m | Allowance: Planning length for power returns. Keep logic grounding and motor return paths deliberate. P04. |
| Two-core motor cable, 18 AWG provision | 2 | 0 | 0 | 2 | 0 | 0 | 2 | m | Allowance: Four short motor runs. Confirm terminal acceptance, stall current and flexing before cutting. P04. |
| 24 AWG flexible signal wire, assorted colours | 6 | 0 | 0 | 6 | 0 | 0 | 6 | m | Allowance: Total conductor length, not six metres per colour. Leave service loops for the removable cab and hood. |
| Motor quick-disconnect connector pairs | 4 | 0 | 0 | 4 | 1 | 0 | 5 | pairs | Hold: Two-pole, keyed and current-rated for each motor stall current. Do not select low-current signal connectors for motor power. P04. |
| Removable cab signal connector and crimp contacts | 1 | 0 | 0 | 1 | 0 | 0 | 1 | set | Confirm pinout: Planning: 10-12 signal positions for driver and sensor wiring. High-current power uses a separate connector; final pinout remains to define. |
| 2.54 mm female header/crimp connector kit | 1 | 0 | 0 | 1 | 0 | 0 | 1 | kit | Planning: For ESP32/HC-SR04 signal headers. Match actual board pin count and add strain relief. Do not carry traction current. |
| ESP32 USB data/programming cable | 1 | 0 | 0 | 1 | 0 | 0 | 1 | pcs | Confirm connector: USB-C or micro-USB to suit the actual classic ESP32 board. Confirm it carries data, not charging only. |
| 1 kOhm resistor, 1%, for Echo divider | 1 | 0 | 0 | 1 | 4 | 0 | 5 | pcs | Planning: Upper divider resistor. Use with 2 kOhm lower resistor to reduce nominal 5 V Echo to about 3.3 V. Verify actual signal before connecting. P05. |
| 2 kOhm resistor, 1%, for Echo divider | 1 | 0 | 0 | 1 | 4 | 0 | 5 | pcs | Planning: Lower divider resistor to ground. A suitable 5 V-to-3.3 V logic translator can replace this resistor pair. P05. |
| Insulated small divider/perfboard or solder sleeves | 1 | 0 | 0 | 1 | 0 | 0 | 1 | set | Fit check: For Echo level conditioning and protected joins. Place within allocated sensor wire space; exact assembly not modeled. P05. |
| Wire ferrule assortment for screw terminals | 1 | 0 | 0 | 1 | 0 | 0 | 1 | kit | Planning: Sizes matched to chosen wire cross-sections and terminal blocks. Use ferrules where accepted by the terminal manufacturer. |
| Heat-shrink tubing assortment | 1 | 0 | 0 | 1 | 0 | 0 | 1 | kit | Planning: Insulate solder joints and connector backs. Choose sizes to suit actual wire and connector diameters. |
| Flexible cable sleeving, nominal 4-6 mm | 2 | 0 | 0 | 2 | 0 | 0 | 2 | m | Allowance: Protect looms while retaining cab separation and hood removal service loops. |
| Soft U-channel edge trim for 2.4 mm panels | 1 | 0 | 0 | 1 | 0 | 0 | 1 | m | Fit check: For rectangular cable windows. Check trim grip and inside bend radius; round grommet holes were not designed. |
| Nonconductive lacing cord, about 1 mm | 5 | 0 | 0 | 5 | 0 | 0 | 5 | m | Planning: For ESP32, buck and L298N tray slots. These are only 2.4-2.5 mm wide; ordinary 2.5 mm ties may not fit. F10. |
| Cable ties, 2.5 mm wide x 150 mm | 40 | 0 | 0 | 40 | 0 | 0 | 40 | pcs | Planning: General loom/HC-SR04 strain relief through slots at least 3 mm wide. Use lacing cord for narrower PCB tie slots. F10. |
| Cable ties, 2.5 mm wide x 250 mm | 4 | 0 | 0 | 4 | 2 | 0 | 6 | pcs | Fit check: C270 shelf retention; keep ties clear of camera controls and lens. Confirm actual clip/camera orientation. |
| Battery straps, 6-8 mm wide x about 250 mm | 2 | 0 | 0 | 2 | 0 | 0 | 2 | pcs | Fit check: Strap slots are only 9 mm long. Standard 10-20 mm wide straps will not fit without changing CAD. F10. |
| Closed-cell battery pad, 45 x 125 x 2 mm | 1 | 0 | 0 | 1 | 0 | 0 | 1 | pcs | Fit check: Matches the 2 mm allowance below the battery case. Check strap tension and fit inside 50 x 130 mm tray. |
| 1.75 mm printer filament | 1 | 0 | 0 | 1 | 0 | 0 | 1 | lot | Slice first: Material/colours to choose. Enter slicer grams on Printed parts; quantity of spools cannot be inferred from CAD solid volume. P07. |
| Recycling labels or paint for raised bin text | 1 | 0 | 0 | 1 | 0 | 0 | 1 | set | Optional finish: Plastic, glass, paper and cans. Raised material text is already modeled; colour/labels are optional. |

## Printed parts

All files are STEP solids. Dimensions below are envelope sizes, not guaranteed print orientations. The arm stand is included and prints separately.

| Part | Quantity | Envelope (mm) | Configuration |
| --- | ---: | --- | --- |
| [01_ONE_PIECE_REAR_CHASSIS](../CAD/Parts/01_ONE_PIECE_REAR_CHASSIS.step) | 1 | 285 × 225 × 70 | Always |
| [02_ONE_PIECE_PICKUP_BED_DECK](../CAD/Parts/02_ONE_PIECE_PICKUP_BED_DECK.step) | 1 | 285 × 225 × 31 | Always |
| [03_Bin_PLASTIC](../CAD/Parts/03_Bin_PLASTIC.step) | 1 | 75 × 100.5 × 125 | Always |
| [03_Bin_GLASS](../CAD/Parts/03_Bin_GLASS.step) | 1 | 75 × 100.5 × 125 | Always |
| [03_Bin_PAPER](../CAD/Parts/03_Bin_PAPER.step) | 1 | 75 × 100.5 × 125 | Always |
| [03_Bin_CANS](../CAD/Parts/03_Bin_CANS.step) | 1 | 75 × 100.5 × 125 | Always |
| [04_ONE_PIECE_STRUCTURAL_CAB_FLOOR](../CAD/Parts/04_ONE_PIECE_STRUCTURAL_CAB_FLOOR.step) | 1 | 224 × 225 × 76 | Always |
| [05_ONE_PIECE_LONG_CAB_HOOD](../CAD/Parts/05_ONE_PIECE_LONG_CAB_HOOD.step) | 1 | 180 × 225 × 127 | Always |
| [06_UNIVERSAL_L298N_LIFT_OUT_TRAY](../CAD/Parts/06_UNIVERSAL_L298N_LIFT_OUT_TRAY.step) | 2 | 70 × 70 × 4 | Always |
| [07_BOLT_ON_ARM_STAND](../CAD/Parts/07_BOLT_ON_ARM_STAND.step) | 1 | 112 × 94 × 90 | Arm |

## Fit and power checks

These notes are part of the BOM. Specific screw-clearance and power-module checks are listed below alongside their assembly actions.

| ID | Check | Detail | Basis recorded in BOM |
| --- | --- | --- | --- |
| F00 | Screw conventions | Use metric machine threads: M3 x 0.5, M4 x 0.7 and M2.5 x 0.45. Countersunk lengths include the head; button/pan lengths are measured below the head. CAD bores are clearances, not threads. No heat-set inserts assumed. | Metric thread conventions; RoboBin clearance bores |
| F01 | Motor bracket screws | 16 x M3 x 12 countersunk with plain M3 nuts and one thin washer. Test one joint, retention method and motor-body tip clearance before ordering all lengths. | RoboBin CAD: motor holes and 6 mm lands; supplied bracket drawing: 3 mm foot |
| F02 | Upper deck hardware clearance | Six long M3 bolts are required. At (8,8) and (8,217), a 7 mm OD underside washer overlaps the cab tongue edge by 1.5 mm. Plain nuts also need clearance. Add local tongue relief or revise fastening before final assembly. | RoboBin CAD: deck holes and tongue rectangle x=-40..40, y=10..215 |
| F03 | Cab driver tray hardware clearance | At (-43,75) and (-43,135), a 7 mm OD underside washer reaches 0.5 mm into the tongue starting at x=-40. Provide local washer/tool clearance. Fastener solids were not included in the earlier tray check. | RoboBin CAD: tray support centres and cab splice tongue |
| F04 | Hood bolt length | Two front posts have a 36 mm stack. Two rear posts have a 42 mm stack including the tongue. Four M3 x 50 button-head bolts allow ordinary washers and Nyloc nuts; check real head and nut height. | RoboBin CAD: hood tabs z32..36, floor/bosses, tongue z=-6..0 |
| F05 | Cab splice | Four M4 x 16 countersunk bolts into plain captive nuts. Total plastic stack is 12 mm. Nut traps are 7.3 mm AF x 3.4 mm deep. No Nyloc nuts in these traps. | RoboBin CAD: four cab-joint holes and hex nut traps |
| F06 | stand attachment | Four M4 x 16 button-head bolts from below, one washer each, into top-loaded plain M4 nuts. Stand-foot traps are 7.3 mm AF x 3.2 mm deep. Heads plus washers must fit the 10 mm diameter x 4 mm reservation. | RoboBin CAD: stand mounts and head reservations |
| F07 | Arm female standoff depth | M4 x 12 is provisional: 12 - 6 mm plate - 0.8 mm washer = 5.2 mm engagement. Measure usable thread depth. M4 x 10 gives about 3.2 mm engagement; choose after measurement. | User: M4 standoffs on 60 x 50 mm centres; RoboBin plate 6 mm |
| F08 | Pi mounting scheme | Use four continuous M2.5 through-bolts, 5 mm plain sleeves and nuts above the PCB. This fits the modeled clearance bores. Do not use two opposing screws in the same short female spacer without checking tip collision. | RoboBin CAD: four Pi holes, 5 mm spacer and head reservations |
| F09 | Motor face and wheel retainers | Motor face screws are not dimensioned in this CAD. Six bracket face holes per motor give only a 24-screw maximum allowance. Measure actual thread, usable depth and hub-retainer specification. | User bracket drawing and existing motor/wheel photos |
| F10 | Straps and narrow tie slots | Battery straps must be narrower than 9 mm. PCB tie slots are 2.4-2.5 mm, so use about 1 mm nonconductive lacing cord or verified narrow ties. Camera/sensor/general slots accept 2.5 mm ties where at least 3 mm wide. | RoboBin CAD: battery strap, PCB tie and camera tie slot features |
| P01 | Battery, connector, fuse and charger | Battery is 12 V nominal NiMH, 3000 mAh, XT30 MH-FC with fitted 20 A ATM fuse. Match the mating pigtail and polarity. Photo label says 0.9 A charge; confirm before using a manufacturer-listed 1 A charger. | https://www.gobilda.com/content/user_manuals/3100-0012-0020_user-manual.pdf |
| P02 | Arm power | RoArm-M2-S input range is 7-12.6 V; manufacturer recommends 12 V, 5 A. A nominal-12 V NiMH pack is not a regulated rail. Measure its maximum charged voltage and use a suitable regulator for battery-powered arm operation. Its converter/mount is not in RoboBin. | https://www.waveshare.com/wiki/RoArm-M2-S |
| P03 | Pi power | Pi 4 supply provision is 5.1 V / 3 A. Check actual USB/peripheral load, cable drop and converter continuous thermal rating. The extra Pi supply and mounting space have not been designed in RoboBin. | https://www.raspberrypi.com/products/type-c-power-supply/ |
| P04 | Current-dependent parts | Motor stall currents and exact L298N variants are unknown. These determine wire sizes, connectors, branch fuses, isolation/stop circuit and cooling. Size the listed electrical items from the measured currents. | User motor photos and L298N choice; RoboBin generic component envelopes |
| P05 | HC-SR04 logic levels | HC-SR04 Echo is a 5 V signal. A 1 kOhm upper and 2 kOhm lower divider gives about 3.3 V at nominal 5 V. Verify voltage against the actual controller limits before connecting, or use a suitable logic translator. | https://make.cs.umass.edu/uc/ultrasonic.html |
| P06 | USB camera host | The C270 needs a USB host. Pi is enabled by default as the onboard host; choose an external host if omitting it. The classic ESP32 board is not a substitute for a USB camera host. | User C270 choice and Raspberry Pi option |
| P07 | Filament quantity | Sliced mass and supports are not known. Enter grams per piece on Printed parts. CAD solid volume is not the purchased filament mass. Do not order a stated spool count from that volume alone. | RoboBin design-checks.json and part-volume-comparison.csv |
| S01 | Button-head envelope | ISO 7380 reference dimensions: M3 head 5.7 mm diameter x 1.65 mm high; M4 head 7.6 mm x 2.2 mm. Verify supplier drawing and add washer thickness when checking head reservations. | https://www.aspenfasteners.com/content/pdf/Metric_ISO_7380_spec.pdf |
| S02 | Plain hex nut dimensions | DIN 934 reference: M3 5.5 mm AF x 2.4 mm high; M4 7 mm AF x 3.2 mm high; M2.5 5 mm AF x 2 mm high. Printed nut traps need a sample fit before assembly. | https://www.aanddfasteners.co.uk/uploads/media/CVwuYn-media-DIN934Fullnutspecification.pdf |
| S03 | Printer and filament | Raise3D E2 uses 1.75 mm filament. Nominal dual-extruder build envelope is 295 x 240 x 240 mm; single-extruder envelope is 330 x 240 x 240 mm. Printed filament quantity still needs slicing. | https://support.raise3d.com/E2/quick-start-guide-20-1019.html |
| T01 | Assembly tools | 2 mm and 2.5 mm hex keys, small cross-head driver, 5 / 5.5 / 7 mm nut tools, calipers, wire stripper, ferrule/connector crimpers, soldering iron and multimeter. Check existing tools before buying. | Tool allowance, not additional CAD parts |

See the [design review](../docs/Design_Review.md) and [prototype plan](../docs/Prototype_Plan.md) for the work remaining before fabrication.
