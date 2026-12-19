# RoboBin operations dashboard — Al Dhafra Park simulation

![Al Dhafra Park dashboard with proposed lake route, charging station and modeled status panels](../../Images/Milestone3/dashboard-al-dhafra-park.jpg)

**Al Dhafra Park operating scenario, shown at 12:00 simulated time.** Route, battery, solar and bin values are modeled. [Full dashboard image](../../Images/Milestone3/dashboard-full-page.jpg).

[Download the clearer submission view](https://github.com/maherrrrr99/RoboBin/raw/refs/heads/main/codes/Dashboard/RoboBin_Submission_View.html), save it and open it in a browser. It has a prominent park title and larger section headings, with the original simulation script, map and default assumptions unchanged.

[Download the supplied HTML file](https://github.com/maherrrrr99/RoboBin/raw/refs/heads/main/codes/Dashboard/RoboBin-Control_updated.html), save it locally, and open it in a browser. Viewing the file on GitHub displays its source; it does not launch the dashboard.

The provided HTML is retained unchanged. Despite the title “RoboBin Control,” it is an interactive **operations simulation**, with no live robot connection or drive controls.

## What can be tried

1. Use Play/Pause, playback speed and the time slider to explore a simulated day from 06:00 to 18:00.
2. Follow the simulated robot route, station visit, operator movement and battery-pack swap on the map.
3. Inspect robot/spare-pack charge, solar power, bin levels, event messages and the table view.
4. Change pack capacity, average power draw, solar-panel size and robot speed to recalculate the simulation.

The HTML labels its data and route as simulated. It includes a satellite image attributed in the file to Google Maps, with route geometry in image coordinates and an approximate scale from the screenshot. This is not GPS positioning or measured on-site navigation. Battery, solar and bin values are modeled rather than real telemetry. The simulation's manual pack-swap scenario does not demonstrate a physical solar station or autonomous docking.

The map image is embedded. Google Fonts is an external styling dependency; system-font fallbacks are defined. No installation or backend is required to run the supplied simulation locally.

This dashboard can be used for scenario testing. The two outside-team tester records concern the physical wave-to-stop prototype; they are documented on the [Milestone 3 evidence page](../../docs/Milestone_3_Working_Core.md). Browser checks of this dashboard are recorded separately.
