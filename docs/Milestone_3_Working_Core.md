# Milestone 3: Working core — Environment

**Project:** RoboBin  
**Repository:** https://github.com/maherrrrr99/RoboBin  
**Prototype stage:** intentionally scaled-down working-core demonstration before the final design  
**Evidence checkpoint:** 15 December 2026  
**Submission deadline supplied by the programme:** 15 December 2026, 23:59 UAE time (UTC+4)

## What the working core does today

RoboBin has progressed from CAD and printed parts to a physical mobile prototype with a robotic arm and a temporary collection box. The recordings show an arm picking up and depositing one lightweight test item, two person–robot collection interactions, a camera litter-detection display and a gesture-stop/countdown display. The team confirms that the two outside-team participants personally tested the wave-to-stop interaction. A separate interactive dashboard runs an explicitly labelled operations simulation.

**The robot in these videos is a scaled-down prototype used to demonstrate the working core.** Its size, temporary collection box and open chassis represent this development stage. The final body, bin capacity, labelling and any onboard display are part of the next design work.

The two participant trials were staged indoors using the physical prototype to **simulate a public-use scenario**. They are not an on-site deployment in Al Dhafra. The browser dashboard is a separate software simulation of park operations.

## Links that show it working

| Evidence | Open the recording | Observed sequence |
| --- | --- | --- |
| Physical arm pickup and deposit | [M3-V1: robotic arm](../Media/Milestone3/robotic-arm-pick-and-place.mp4) | Approximately 0–8 s: arm lowers and grips an item on the floor. 8–16 s: item is lifted. 16–36 s: arm rotates and approaches the box. By 40 s: the item is in the box and the gripper is empty. |
| Wave-to-stop trial: darker clothing and sideways walking | [M3-V2: participant interaction A](../Media/Milestone3/person-interaction-a.mp4) | Approximately 0–4 s: participant and mobile robot approach position; a hand signal is visible. 5–7 s: participant places an item into the box. |
| Wave-to-stop trial: lighter clothing and face-on approach | [M3-V3: participant interaction B](../Media/Milestone3/person-interaction-b.mp4) | Approximately 0–5 s: participant and robot are visible, with a raised-hand signal. 7–9 s: participant deposits an item into the box. |
| Camera litter recognition | [M3-V4: detection display](../Media/Milestone3/camera-litter-detection.mp4) | Approximately 1–3 s: “Chocolate bar” bounding box and confidence display. 5–8 s: “Chip bag” bounding box/confidence display as the presented item changes. |
| Gesture-stop software state | [M3-V5: stop/countdown](../Media/Milestone3/gesture-stop-countdown.mp4) | MOVING is visible at the start; a raised-hand gesture is followed by a STOP countdown. By approximately 11.7 s MOVING returns; another STOP state appears near 15 s. |
| Interactive operations simulation | [Dashboard instructions and HTML](../Dashboard/README.md) | Play/pause, time/speed controls, route animation, modeled batteries/solar/bins, and editable assumptions. Download and open locally to try it. |

## Who tested it and what was learned

The team confirms that **two real people outside the team** used the physical working core themselves. Their role in these trials was **external participant / wave-to-stop tester**. Names are omitted; the recordings identify the corresponding trials.

| Tester role | Scenario and personal use | Outcome and evidence |
| --- | --- | --- |
| External tester 1 — lighter clothing, face-on approach | Personally tested the wave-to-stop gesture while looking toward the robot, then used the collection box. This varied pose/clothing relative to the second trial. | The team reports the gesture-stop interaction was exercised. A hand signal, approach and deposit are visible in [M3-V3](../Media/Milestone3/person-interaction-b.mp4), approximately 5–9 s. |
| External tester 2 — darker clothing, sideways walking | Personally tested wave-to-stop while approaching/walking sideways in darker clothing, then used the collection box. | The team reports the gesture-stop interaction was exercised. A hand signal, approach and deposit are visible in [M3-V2](../Media/Milestone3/person-interaction-a.mp4), approximately 0–7 s. |

The trials simulated a public interaction with a **scaled physical prototype**. The different poses and clothing were used to diversify the small test sample; two trials do not establish performance across all users or conditions.

### Feedback and resulting actions

The following feedback and changes were reported by the team across the two trials. The comments were supplied collectively and are not attributed to a specific participant.

| Feedback or observation | What was learned | Change or design response |
| --- | --- | --- |
| People were eager to interact and interested in using the robot. | The interaction attracted engagement in this small demonstration. | Continue testing with new users and make the interaction instructions and robot state easy to understand. |
| The interaction needed to accommodate different physiques, heights and approach poses. | Camera coverage affects whether the gesture remains visible. | The camera angle was adjusted, as reported by the team. Repeat the pose/height trials with the new angle. |
| Participants commented on the robot's movement speed. | The approach should feel friendly and allow comfortable interaction. | Movement speed was adjusted for friendlier and safer operation, as reported by the team. Measure approach speed and stopping behavior in follow-up trials. |
| Feedback suggested the robot could reduce the effort of disposing of waste. | Bringing a collection point closer to a person may make disposal easier. | Treat this as qualitative feedback and a hypothesis to evaluate; no measured effort reduction is claimed. |
| Comments were received about the robot's size. | Prototype scale needs to be explained when interpreting collection capacity and appearance. | Emphasize that this is an intentionally scaled-down demonstration before the final design. Future body/capacity choices will use further testing. |
| The robot should be more readily identifiable as a bin. | People need clear waste-disposal cues as well as robotic movement. | Labelled bins were explained as part of the planned design. Improve recognizable bin identity and category labels in the next body design. |
| A screen or display was suggested. | A visible status/instruction display may help explain when to approach and where to deposit waste. | An onboard display is **under consideration**. A bilingual concept is included below; no physical screen implementation is claimed. |

Follow-up trials will record camera-angle settings, drive speed and stopping distance so that the changes can be evaluated quantitatively.

## Proposed display and labelled bins

![Proposed Arabic-and-English information screen](../Images/Concepts/robobin-display-concept-bilingual.png)

**Proposed concept under consideration.** The image is an AI-generated design illustration, separate from the working-core evidence. It shows a stopped-state message, a wave-to-stop instruction and four labelled waste categories. Only the screen is bilingual; this report remains in English. The planned physical bins will be labelled for plastic, glass, paper and cans, as explained during the participant trials. The labels and screen are not presented as completed features of the filmed temporary box.

See the [display concept notes](../Images/Concepts/README.md).

## What the recordings establish

- **Arm:** physical grasp, lift, transfer and release into one collection box are visible. The clip does not establish autonomous material-based selection of four destinations.
- **Mobility and interaction:** the physical prototype moves during the participant trials, and each tester deposits an item. The team confirms their wave-to-stop task; stopping latency and distance were not measured in the supplied records.
- **Vision:** item labels, bounding boxes and confidence scores are visible. Confidence scores are not a measured classification-accuracy result, and metric camera-to-litter distance accuracy is not established by this footage.
- **Stopping display:** the camera/pose recording changes between MOVING and a timed STOP state. Hardware emergency-stop behavior needs its own test.
- **Dashboard:** route, location, batteries, solar charging, bin levels and station/operator behavior are modeled. They are not live telemetry or demonstrated physical solar charging/autonomous docking.

## Dashboard check

The supplied HTML was opened in a browser without changing its source. The time slider moved the display to 12:00 and updated the map, charts, bins and event log. Changing the solar-panel assumption from 60 W to 120 W changed the displayed noon solar output from 60 W to 120 W; the input was restored. Play advanced simulated time, and Pause stopped playback. These software checks are separate from the two outside-team participant trials.

## Submission checklist

- [x] Environment-track GitHub repository and working-core evidence page.
- [x] Five original demonstration recordings and the supplied HTML prototype added with descriptive links.
- [x] Physical prototype, staged public-use scenario, software simulation and future display concept clearly distinguished.
- [x] Two outside-team testers confirmed by the team, with their roles and personal use recorded.
- [x] Outcomes, shared feedback, learning and resulting changes recorded from the team's account.
- [ ] Team member saves the repository link and evidence-page link in the Milestone 3 dashboard before the deadline.

This page records the working core and testing evidence. Saving the programme submission form is a separate step for the team. This repository update uses the connected project owner's member account, `maherrrrr99`, for the commit author and committer.
