![RoboBin · Mobile recycling for Al Dhafra](Images/Final/cover.svg)

<p align="center">
  <strong><a href="https://raw.githubusercontent.com/maherrrrr99/RoboBin/main/Media/Final/RoboBin.mp4">▶ Watch the subtitled demo · 2 min 20 s</a></strong> &nbsp; · &nbsp;
  <a href="https://raw.githubusercontent.com/maherrrrr99/RoboBin/main/Media/Final/RoboBin-Pitch.pptx">Download the pitch deck (PowerPoint)</a> &nbsp; &middot; &nbsp;
  <a href="docs/Final_Submission.md">Final submission</a> &nbsp; · &nbsp;
  <a href="codes/">Try the screen</a> &nbsp; · &nbsp;
  <a href="codes/Dashboard/">Explore the park</a>
</p>

**A visitor can wave to stop a passing bin. What about the wrapper already on the ground?** RoboBin brings both jobs onto one locally built, pickup-shaped platform. Visitors can deposit waste into four colour-coded bins. A robotic arm gives the same vehicle a way to collect small items from the ground.

<p align="center"><a href="https://raw.githubusercontent.com/maherrrrr99/RoboBin/main/Media/Final/RoboBin.mp4"><img src="Images/Final/preview.gif" width="720" alt="RoboBin on the bench, a visitor depositing an item and the arm moving"></a></p>
<p align="center"><em>Scaled working prototype · Indoor trials · Arm moving at 2× playback speed</em></p>

## Final submission

At a festival in Liwa or on a walk around Al Dhafra Park, the nearest recycling point may be behind you. A mobile bin could make disposal easier along the route and help crews collect litter between rounds. The pickup shape draws on Liwa’s off-road culture. The small chassis lets the team test the interaction before committing to a full-size build.

| Demo time | What to look for | Evidence |
| --- | --- | --- |
| 0:00 | The pickup body, four rims and Arabic and English display | [Photo gallery](Images/Final/) |
| 0:15 | Green for moving, amber for keep clear and red for stopped | [Display code](codes/RoboBin_Screen/) |
| 0:39 | The bilingual warning and the raised-hand countdown | [Gesture recording](Media/Milestone3/gesture-stop-countdown.mp4) |
| 0:59 | Two visitors try different approaches | [Tester record](docs/Milestone_3_Working_Core.md) |
| 1:25 | Camera labels on presented packaging | [Detection recording](Media/Milestone3/camera-litter-detection.mp4) |
| 1:40 | Arm moving | [Original 40-second clip](Media/Milestone3/robotic-arm-pick-and-place.mp4) |
| 1:56 | Four colour cues and the physical stop button | [Close-up](Images/Final/four-bins.jpg) |

[Download the MP4](https://github.com/maherrrrr99/RoboBin/raw/refs/heads/main/Media/Final/RoboBin.mp4) · [English subtitles](Media/Final/RoboBin.en.srt) · [Project text for the submission form](docs/Final_Submission.md)

The video combines separate tests. The team has yet to measure four-way sorting accuracy, outdoor endurance or changes in litter levels. The park route and charging system are simulations.

## Changes since Milestone 3

| Earlier test | Latest build |
| --- | --- |
| Open chassis and temporary collection box | Printed pickup cab and four removable mesh bins |
| Participants wanted to recognise the bin more easily | Mounted bilingual display with material icons and matching rim colours |
| Gesture test and stop countdown | Added a physical stop button and a recorded keep-clear warning |
| Separate test clips and a screen concept | Narrated demonstration, source files and an interactive screen preview |

<p align="center">
<img src="Images/Final/pickup.jpg" width="32%" alt="Full side view of the scaled pickup"><img src="Images/Final/four-bins.jpg" width="32%" alt="Four coloured bins around the central arm"><img src="Images/Final/screen.jpg" width="32%" alt="Bilingual screen on the vehicle">
</p>

## What two visitors taught the team

Two people outside the team each waved to stop the physical prototype and deposited an item in an indoor simulation of public use. [One faced the robot in lighter clothing](Media/Milestone3/person-interaction-b.mp4). [The other approached sideways in darker clothing](Media/Milestone3/person-interaction-a.mp4). The different poses helped the team see why a single camera angle could miss some users.

The team adjusted the camera angle and driving speed after the trials. Both visitors were curious about the robot. They wanted its purpose to be clearer and suggested a screen. The latest build now shows a bottle, a glass container, paper and a can in colours that match the rims. **Can someone choose the right bin without help?** That is the next visitor test. Two trials provide useful feedback, but they cannot establish a detection rate or a reduction in litter.

## Try it without hardware

1. **[Download the screen preview](https://raw.githubusercontent.com/maherrrrr99/RoboBin/main/codes/Display-Preview.html)** and open the saved HTML file. Press the right arrow to move from red to green. Choose **Request stop** and watch it return to red. Enable sound and advance to amber to hear the warning.
2. **[Open the park simulation](codes/Dashboard/)** and follow the download instructions. Change the battery capacity or driving speed, then compare the timing of the next station visit.
3. **[Inspect the hardware](CAD/)** in a STEP viewer. Compare the original layout with the [printed parts](Images/Build/) and [current photographs](Images/Final/).

![Al Dhafra Park route, charging point and fill levels in the simulated operations dashboard](Images/Milestone3/dashboard-al-dhafra-park.jpg)

## Novelty and existing solutions

[The Ruwais Park 2 recycling station](https://aldhannah.ae/-/media/alruwais/newsletters/ruwais-newsletter-9th-dec-2021.ashx#page=3) gives residents a fixed place to recycle. [Cornell Tech’s TrashBots](https://news.cornell.edu/stories/2023/08/trashbots-help-brooklynites-clean-connect) brought mobile bins into a public plaza. [Cal Poly’s rover](https://digitalcommons.calpoly.edu/eesp/712/) explored camera-guided litter collection with a gripper. RoboBin’s contribution is how it combines these functions for Liwa.

- **Two jobs on one route.** Visitors can hand off waste before it becomes litter. The same vehicle carries an arm for items already on the ground. Separate tests show AI packaging recognition and arm movement.
- **A locally built pickup.** The team designed, printed and assembled the prototype locally using commercial components. Its shape draws on Liwa’s off-road culture. The removable bed, bins and separate arm mount allow changes without rebuilding the entire chassis.
- **Two ways to request a stop.** A button gives visitors another option if a wave is missed. Arabic and English words, material icons and matching rim colours give several ways to identify a bin.
- **One view for the operator.** The simulated dashboard connects vehicle location, charging, battery swaps and bin levels. A supervisor could use this information to schedule service trips and identify routes that need another unit.

## Impact for Al Dhafra

The intended benefits are cleaner recreation areas for families, easier recycling for visitors and fewer repetitive collection rounds for crews in the heat. A park authority could compare litter counts, correct deposits, staff time outdoors and cost per kilogram on the same route with and without RoboBin. The comparison must include supervision and maintenance time to establish whether the project actually saves labour.

A park pilot could also let residents see locally developed robotics in everyday use. If the design proves effective, Al Dhafra workshops could train technicians, make replacement parts and eventually supply equipment and expertise to other regions.

## Sustainability and scaling

Start with one supervised paved route. Replace worn printed parts individually, measure electricity use and validate the proposed solar charging and battery-swap schedule against real shifts. A local maintenance budget must cover batteries, repairs, staff and transport.

Further investment would fund local training data, technicians and outdoor trials across glare, dust and changing light. Test navigation, pickup reliability, stopping and four-bin routing before adding more vehicles. Round-the-clock coverage is a longer-term goal that depends on proven uptime, charging capacity and staffing.

[Existing projects, example costs and pilot measurements](docs/Pilot.md) · [AI tools and contributions](docs/Final_Submission.md#ai-tools-and-contributions)

## Inside the build

| Resource | Files |
| --- | --- |
| Software | [Controller, display and setup notes](codes/) · [Hardware and setup](codes/README.md#code-on-the-prototype) |
| Mechanical design | [Assembly STEP](CAD/RoboBin_Assembly.step) · [Individual STEP parts](CAD/Parts/) · [Component layout](Images/component-layout.svg) |
| Procurement | [Editable bill of materials](BOM/RoboBin_BOM.xlsx) · [Fasteners and fit checks](BOM/BOM.md) |
| Engineering notes | [Design review](docs/Design_Review.md) · [Prototype plan](docs/Prototype_Plan.md) |
| Earlier evidence | [Five recordings](Media/Milestone3/) · [Milestone 3 feedback](docs/Milestone_3_Working_Core.md) · [Early display concept](Images/Concepts/) |

The CAD and bill of materials document the earlier design. The photos show the latest physical build, including mesh containers and the mounted display. Check the actual parts before ordering or printing.
