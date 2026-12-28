# Test plan

These are the tests to run on the first real prototype. None has been run yet.

[Back to the README](../README.md)

Use a dummy plate with the size and mass of an iPad until T-01 to T-12 have passed. Run each test at least five times and write down every result, including failures.

| No | Test | How | Pass |
|---|---|---|---|
| T-01 | Foot sensors | Known weights at marked points on the base | Mass within 10 g, balance point within 2 mm |
| T-02 | Worm holding and efficiency | Load each joint with power off for 24 h, then with a phone vibrating on it. Measure motor current while lifting | No movement over 0.5 degrees |
| T-03 | Foot grip | Pull the base with a force gauge on wood, glass and laminate | Friction at least 0.5 on each |
| T-04 | Clutch slip torque | Force gauge on a 100 mm lever. Repeat after 100 slips | Within 15 % of the setting |
| T-05 | Screen angle | Digital angle gauge at 20 to 100 degrees | Within 1 degree |
| T-06 | Press to tip | Force gauge at each edge and corner, all devices | No foot lifts below 7.5 N |
| T-07 | Shove to tip | Measured 0.15 s pushes, rising in 2.5 N steps, over foam | Survives 15 N. Record where it fails |
| T-08 | Tapping | Type and swipe for 10 minutes | No motor movement, wobble under 1 degree |
| T-09 | Knock and recover | Push a joint until it slips, then let go | Back within 1 degree in 5 s |
| T-10 | Tilting surface | Hinged board, 12 degrees each way, and side to side | Stays up, angle within 2.5 degrees between 45 and 90 degrees |
| T-11 | Carry and set down | Lift, walk, set down on a level desk, a slope and a cushion | No joint moves in the air, steady after 5 s |
| T-12 | Pinch | Soft test finger in every gap while moving | Stops within 0.1 s. Set the force limit with a safety standard |
| T-13 | Grip | Shake at 0.3 g, tilt to 100 degrees, then pull the top edge with a force gauge | Stays in, and holds a 10 N pull |
| T-14 | No power | Remove the battery in every pose, then adjust by hand | Holds. Adjusts with one hand on the base |
| T-15 | Sensor failure | Unplug each sensor in turn while moving | Motors stop, red light |
| T-16 | Battery | Scripted day of 40 moves and 4 h of watching | At least 7 days |
| T-17 | Charging | Watch cell temperature and voltage for a full charge | Within the cell datasheet limits |
| T-18 | Noise | Sound meter at 0.5 m | Under 40 dB(A) |
| T-19 | Life | 10,000 moves with 1.0 kg, then repeat T-02 and T-04 | Still passes |
| T-20 | People | Five people place, tilt, knock and move it without instructions | No drops, and they can explain the dial |
| T-21 | Sizes | Every phone and tablet available, both ways up, with and without a case | Fits, camera clear, no button pressed |
| T-22 | Jaw life | 4,000 full strokes, then repeat T-13. Measure the pull before and after | Pull within 10 % |
