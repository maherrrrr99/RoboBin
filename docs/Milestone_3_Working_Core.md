# Milestone 3: Working core — Environment

**RoboBin · Evidence recorded for 15 December 2026**<br>
[Project repository](https://github.com/maherrrrr99/RoboBin) · [Submission text](Milestone_3_Submission.md) · [Five original videos](../Media/Milestone3/README.md)

RoboBin brings a mobile collection point closer to people and uses a robotic arm to collect litter. The working core includes physical collection interactions, an arm pickup-and-deposit trial, camera litter recognition and a gesture-stop display.

> **This is an intentionally scaled-down prototype before the final design.** The open chassis and temporary collection box demonstrate the working core. The final body, labelled bins and collection capacity are later design work.

## Al Dhafra Park: dashboard and proposed route

![RoboBin dashboard explicitly showing Al Dhafra Park, the proposed route, charging station, battery and bin panels; simulation at 12:00](../Images/Milestone3/dashboard-al-dhafra-park.jpg)

**What the image shows:** the Al Dhafra park satellite map, a proposed route around the lake, a charging-station location, operator base, battery-pack status and four bin levels. The screenshot is paused at **12:00 simulated time**.

**How it relates to the project:** the dashboard explores a possible public-park operating scenario. Route, robot position, battery, solar and bin values are **simulated**, not live robot measurements. The physical trials below took place indoors; they are not an Al Dhafra deployment. Map scale comes from the supplied image, not GPS tracking.

[Open the full-size dashboard image](../Images/Milestone3/dashboard-al-dhafra-park.jpg) · [Full dashboard with charts and assumptions](../Images/Milestone3/dashboard-full-page.jpg) · [Download/open the interactive dashboard](../Dashboard/README.md)

## See the physical working core

![Six stills from the original recordings: arm sequence, two outside-team wave-to-stop testers, litter recognition and STOP countdown](../Images/Milestone3/working-core-video-stills.jpg)

**These are stills from the supplied recordings.** The two people personally tested wave-to-stop with the scaled physical robot in a staged indoor simulation of public use. Open the videos to see motion and the full sequence.

| Demonstration | What works / what is visible | Original video |
| --- | --- | --- |
| Robotic arm | Grasp, lift, transfer and release of a lightweight item into the temporary box. | [Watch pickup and deposit · 40 s](../Media/Milestone3/robotic-arm-pick-and-place.mp4) |
| Tester 1 | Lighter clothing, face-on approach, hand signal and item deposit; wave-to-stop task confirmed by the team. | [Watch tester 1 · 17 s](../Media/Milestone3/person-interaction-b.mp4) |
| Tester 2 | Darker clothing, sideways approach, hand signal and item deposit; wave-to-stop task confirmed by the team. | [Watch tester 2 · 14 s](../Media/Milestone3/person-interaction-a.mp4) |
| Camera recognition | Item labels, bounding boxes and confidence scores for a chocolate-bar wrapper and chip bag. | [Watch recognition · 8 s](../Media/Milestone3/camera-litter-detection.mp4) |
| Gesture-stop software | MOVING changes to a timed STOP state after a raised-hand gesture, then returns to MOVING. | [Watch stop countdown · 16 s](../Media/Milestone3/gesture-stop-countdown.mp4) |

## Who tested it

The team confirms that **two real people outside the team** used the working core themselves. Both were **external participant / wave-to-stop testers**; names are not required.

| Tester | What they operated | Recorded outcome |
| --- | --- | --- |
| Tester 1 — lighter clothing, face-on | Raised a hand while facing the robot, then used the collection box. | Team reports the wave-to-stop interaction was exercised; signal and deposit are visible in the tester 1 recording, around 5–9 s. |
| Tester 2 — darker clothing, sideways | Tested the gesture while approaching sideways, then used the collection box. | Team reports the wave-to-stop interaction was exercised; signal and deposit are visible in the tester 2 recording, around 0–7 s. |

The different clothing and poses diversified this small test sample. These two trials do not establish performance for all people or environments.

## What was learned and changed

Shared feedback and actions below were reported by the team; individual comments were not assigned to one tester.

| Feedback / learning | Action or next step |
| --- | --- |
| People were eager to interact; bringing a bin closer could reduce disposal effort. | Continue user trials. Effort reduction is qualitative feedback, not a measured result. |
| Different physiques and approach poses need better camera coverage. | The camera angle was adjusted. Repeat trials across heights and poses. |
| Approach speed affected comfort. | Movement speed was adjusted for friendlier and safer operation. Measure speed and stopping distance next. |
| Size attracted comments. | Explain that this is a **scaled-down working-core prototype**, not the final size or capacity. |
| The robot needs to be more identifiable as a bin. | Labelled bins were explained to testers. Improve the body's disposal cues and category labels. |
| A screen/display was suggested. | An onboard screen is **under consideration**; the image below is a proposed concept. |

## Proposed screen — future design

<img src="../Images/Concepts/robobin-display-concept-bilingual.png" alt="Proposed Arabic-and-English screen showing stopped state and labelled waste categories" width="660">

**Concept only, not installed on the filmed robot.** This AI-generated illustration shows bilingual instructions and plastic, glass, paper and cans categories. Planned labelled bins were explained during testing; the temporary box is not the final bin design. [Display concept notes](../Images/Concepts/README.md).

## Evidence limits and next checks

- **Physical prototype:** the recordings show arm transfer to one box and collection interactions. Autonomous sorting into four bins is not demonstrated.
- **Vision and stopping:** confidence scores are not an accuracy test. Camera-to-litter distance accuracy, stopping distance/latency and hardware emergency-stop behavior still need measured tests.
- **Dashboard:** the route, solar station and manual pack swaps are an operating simulation, not proof of physical charging, autonomous docking or on-site navigation.

Browser checks confirmed time-slider updates, Play/Pause and solar-assumption recalculation. At noon, changing the panel input from 60 W to 120 W changed modeled output accordingly; it was then restored. These checks are separate from the two human trials. Original HTML and videos are preserved unchanged; the screenshot uses a presentation copy with clearer headings and the same simulation code. [Image sources and capture notes](../Images/Milestone3/README.md).

**Submission:** use this evidence-page link in the programme form. The supplied deadline is **15 December 2026, 23:59 UAE time (UTC+4)**. A team member must save the form; publishing this page does not submit it. Commits use the connected project owner's team-member account, `maherrrrr99`.
