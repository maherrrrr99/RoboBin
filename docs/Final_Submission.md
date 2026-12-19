# RoboBin · Final submission

**Tatweer Hackathon Edition 2 · Track 1, Environment · 19 December 2026**

[Public repository](https://github.com/maherrrrr99/RoboBin) · [Working MVP with English subtitles](https://raw.githubusercontent.com/maherrrrr99/RoboBin/main/Media/Final/RoboBin.mp4) · [Photos](../Images/Final/) · [Source](../codes/) · [Designs](../CAD/)

## Project text

At the Liwa Festival and in Al Dhafra’s parks, visitors may have to leave their route to find a recycling bin. Cleaning crews then spend time walking the same paths to collect litter, sometimes during the hottest hours.

RoboBin combines two jobs on one vehicle. It brings a recycling point to visitors and uses a robotic arm to pick up litter already on the ground. The team designed and built the scaled prototype locally, taking inspiration from Liwa’s pickup trucks. Fixed recycling stations, mobile bins and litter-collection robots already exist. RoboBin brings these ideas together with bilingual guidance and four removable bins on a repairable, 3D-printed chassis.

Visitors can wave or press a button to request a stop. An Arabic and English display shows when to wait, keep clear or use the bins. Icons and matching rim colours guide visitors to plastic, glass, paper or cans. Separate tests show AI identifying packaging and the arm lifting a lightweight item into a collection box.

Two people outside the team tried wave-to-stop indoors and deposited items. One faced the robot in lighter clothing. The other approached sideways in darker clothing. Their feedback led the team to adjust the camera angle and driving speed. They wanted RoboBin to be easier to recognise as a bin, so the team added the screen and colour cues.

A simulated Al Dhafra Park dashboard shows how operators could track location, bin levels, solar charging and battery swaps. A supervised pilot would compare litter counts, sorting accuracy, costs and staff time outdoors with and without RoboBin. If trials show cleaner paths and less work in the heat, local workshops could maintain more units and supply other communities. Round-the-clock service would require reliable navigation, charging and field testing.

## Evidence by judging criterion

| Criterion | Points | Where to look |
| --- | ---: | --- |
| Working MVP | 30 | [Narrated video](../Media/Final/RoboBin.mp4), [screen preview](../codes/), [assembly](../CAD/RoboBin_Assembly.step) and [photo record](../Images/Final/) |
| Problem and fit | 20 | [Al Dhafra context and users](Pilot.md#the-route-between-bins) |
| Evidence from real users | 20 | [Two outside-team tests](Milestone_3_Working_Core.md) and [changes since Milestone 3](../README.md#changes-since-milestone-3) |
| Novelty | 15 | [Existing projects and the design differences](Pilot.md#what-already-exists) |
| Feasibility and impact | 15 | [Staffing, illustrative costs and measurement plan](Pilot.md#one-route-one-supervised-pilot) |

## AI tools and contributions

- **Ultralytics YOLO and PyTorch** support packaging detection in the controller. OpenCV handles camera frames and overlays. The gesture recording shows pose landmarks and a countdown. The updated [wave detection code](../codes/RoboBin_Screen/wave_stop.py) uses MediaPipe Hand Landmarker in a separate implementation.
- **ChatGPT and OpenAI Codex** assisted with design iterations, software and display prototyping, presentation and repository writing, evidence organisation, and video editing and subtitles.
- **ElevenLabs** supplied the recorded keep-clear voice prompt. The demo retains the original walkthrough narration.

The team built the physical prototype, ran the trials and supplied the photos, footage and controller package. The testers were two external participants. Al Dhafra Park is a proposed pilot location. The team has no local partnership for this submission.

[Return to the project](../README.md)
