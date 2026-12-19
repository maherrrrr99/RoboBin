# RoboBin · Final submission

**Tatweer Hackathon Edition 2 · Track 1, Environment · 19 December 2026**

[Public repository](https://github.com/maherrrrr99/RoboBin) · [Working MVP with English subtitles](https://raw.githubusercontent.com/maherrrrr99/RoboBin/main/Media/Final/RoboBin.mp4) · [Photos](../Images/Final/) · [Source](../Software/) · [Designs](../CAD/)

## Project text

In Al Dhafra’s parks and at busy events in Liwa, visitors may have to leave their route to find a recycling point. Cleaning crews still need to collect litter left between bins. RoboBin brings a recycling point to visitors and gives crews a way to pick up light litter on the same trip.

The team designed and built a scaled prototype locally. Its pickup shape reflects Liwa’s off-road culture. Visitors can wave or press a button to request a stop. A bilingual screen shows when to wait, keep clear or use the bins. Four colours match plastic, glass, paper and cans to removable containers. The demo also shows the camera identifying packaging and the robotic arm lifting an item into a collection box in separate tests.

Two people outside the team tried wave-to-stop and deposited items indoors on the earlier build. One faced the robot wearing lighter clothing. The other approached sideways in darker clothing. They were keen to interact but wanted a clearer way to recognise it as a bin. The team changed the camera angle and driving speed, then added a screen and matching bin colours. The next test will check whether first-time visitors can choose the right bin unaided.

An interactive simulation of Al Dhafra Park shows a proposed route, bin levels, solar charging and battery swaps. A supervised pilot would compare litter counts on the same route with and without RoboBin, track staff time outdoors and check sorting accuracy. The goal is cleaner recreation areas and fewer repetitive collection trips during hot hours. Outdoor performance and savings still need field testing.

## Evidence by judging criterion

| Criterion | Points | Where to look |
| --- | ---: | --- |
| Working MVP | 30 | [Narrated video](../Media/Final/RoboBin.mp4), [screen preview](../Software/), [assembly](../CAD/RoboBin_Assembly.step) and [photo record](../Images/Final/) |
| Problem and fit | 20 | [Al Dhafra context and users](Pilot.md#the-route-between-bins) |
| Evidence from real users | 20 | [Two outside-team tests](Milestone_3_Working_Core.md) and [changes since Milestone 3](../README.md#changes-since-milestone-3) |
| Novelty | 15 | [Existing projects and the design differences](Pilot.md#what-already-exists) |
| Feasibility and impact | 15 | [Staffing, illustrative costs and measurement plan](Pilot.md#one-route-one-supervised-pilot) |

## AI tools and contributions

- **Ultralytics YOLO and PyTorch** support packaging detection in the controller. OpenCV handles camera frames and overlays. The gesture recording shows pose landmarks and a countdown. Its underlying model is outside the supplied code.
- **ChatGPT and OpenAI Codex** assisted with design iterations, software and display prototyping, presentation and repository writing, evidence organisation, and video editing and subtitles.
- **ElevenLabs** supplied the recorded keep-clear voice prompt. The demo retains the original walkthrough narration.

The team built the physical prototype, ran the trials and supplied the photos, footage and controller package. The testers were two external participants. Al Dhafra Park is a proposed pilot location. No local partnership or bonus credit is claimed.

[Return to the project](../README.md)
