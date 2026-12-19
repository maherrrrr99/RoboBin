# A park pilot for RoboBin

## The route between bins

A family walking beside the lake at Al Dhafra Park finishes a drink. If the recycling point is behind them, they must carry the bottle or double back. A cleaner walking the same path later may find a wrapper on the ground. This example illustrates the two jobs the prototype addresses. The team has yet to measure how often either occurs at this site.

Residents and festival visitors would benefit from easier disposal. A park or event operator would decide where the robot travels, who supervises it and how to transfer the separated material to the collection service. The [park dashboard](../codes/Dashboard/) lets that operator explore a route before a field trial.

## What already exists

| Example | What it demonstrates | What RoboBin adds or changes |
| --- | --- | --- |
| [Ruwais Park 2 recycling station, Al Dhafra](https://aldhannah.ae/-/media/alruwais/newsletters/ruwais-newsletter-9th-dec-2021.ashx#page=3) | A local drop-off point for separated waste. | A moving collection point could serve the path between fixed stations and return collected material to a service point. |
| [Dubai Municipality beach cycle-track trial](https://www.youtube.com/watch?v=rsthgeg1kOs) | An electric cleaning vehicle tested on public routes. | Visitors can also request a stop and deposit waste directly, with instructions in Arabic and English. |
| [Cornell Tech TrashBots](https://news.cornell.edu/stories/2023/08/trashbots-help-brooklynites-clean-connect) | Two mobile receptacles for landfill waste and recycling in a public plaza. | A single pickup carries four removable bins and a central arm. The physical button gives visitors an alternative to a gesture. |
| [Cal Poly litter collection rover](https://digitalcommons.calpoly.edu/eesp/712/) | Camera-guided collection of small items with a gripper and ramp. | The public-facing screen also invites people to dispose of items before they become litter. |

The strongest distinction is the combination. A visitor sees a familiar pickup, signals it, waits for a red stopped message and matches an icon to a coloured rim. A technician can swap a bin or replace a printed part separately. The [display](../codes/) and [fleet concept](../codes/Dashboard/) serve different people, so visitors see a simple instruction while staff can explore routes and service intervals.

Local design and assembly allow the team to change the cab, screen mounts and container sizes after testing. The design uses commercially available parts. No regional exclusivity or local manufacture of every component is implied.

## One route, one supervised pilot

1. **Before public use**, obtain site permission and test on a closed paved route. Verify stopping distance, physical isolation of the arm, emergency shutdown, visibility, battery limits and behaviour if the camera or connection fails. Keep people outside the arm’s reach during pickup trials.
2. **During a trial**, one trained operator accompanies the robot, pauses the route when needed, records interventions and brings it back for service. The cleaning crew weighs each stream, logs contamination and empties the bins. Technical staff inspect wheel mounts, wiring and the gripper between runs.
3. **After each shift**, compare measured energy and service intervals with the simulated route. Move the collection point or change the route if visitors rarely use it. Retain aggregate counts and skip identifiable visitor footage in the proposed audit.

### What would it cost?

The [bill of materials](../BOM/BOM.md) lists quantities and fasteners. The following example shows how to budget one supervised session in AED. The assumptions are illustrative, with no supplier quotes or payroll data behind them.

| Input | Example calculation | AED |
| --- | --- | ---: |
| Operator, including setup and return | 3 hours × 40 | 120 |
| Bin servicing | 0.5 hours × 40 | 20 |
| Electricity | 0.2 kWh × 0.50 | 0.10 |
| Consumables and wear allowance | Per session | 10 |
| **Example session total** | **Before equipment and transport** | **150.10** |

Before approval, collect quotes for the arm, camera, screen, computing hardware, printed chassis, drive system, batteries and charger. Add transport, maintenance and the equipment cost divided by expected service sessions. Compare total cost per kilogram collected with the existing route. No savings are assumed.

### What would count as a better result?

| Question | Measure |
| --- | --- |
| Is the path cleaner? | Count litter per 100 metres before and after matched periods with usual service alone and with RoboBin added. Record footfall and weather. |
| Is disposal easier? | Count visitors who select the correct bin on their first attempt without help. Record missed stop requests and unnecessary stops separately. |
| Is material recoverable? | Weigh each stream and record the fraction placed in the wrong bin. Track successful pickups per attempt separately. |
| Does the service help workers? | Compare outdoor staff minutes, including supervision, in the same time windows. Record hot-hour exposure, interventions and trips to empty bins. |
| Can it keep running? | Log charging energy, downtime, swaps, repairs and cost per kilogram. Include the energy and labour used at the station. |

### Beyond the hackathon

Start with one serviceable vehicle. Gather local examples of packaging, glare, shade and dust, then test recognition on different days from those used to train it. Validate navigation, stopping and four-bin routing before adding routes. Test a charging station and shift coverage before considering round-the-clock service.

If matched trials show cleaner paths at a sustainable cost, local workshops could produce replacement components and train technicians. A second park could reuse the design with a different route and container capacity. Over time, Al Dhafra could supply parts, training and operating knowledge to other communities.

[Return to RoboBin](../README.md)
