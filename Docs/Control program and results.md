# Control program and simulation results

Design rev B, 27 December 2026. Calculated and simulated, nothing built yet.

[Back to the README](../README.md)

## The control program

A working version is in [controller.py](../4%20Simulation/controller.py). It uses only information the real sensors would give, so it can be rewritten in C++ for the ESP32-S3 later. It runs 100 times a second.

1. **Weigh.** Total foot load gives the mass. The balance point gives the height of its centre, and so its size. In the simulation it measured a 617 g iPad as 616 g and placed its centre within 2 mm.
2. **Plan.** It tries reachable poses at the chosen angle and scores each by the push needed to tip it. It rejects poses where a clutch could slip or where parts would touch if the device were the largest size.
3. **Move.** All joints arrive together. Every step on the way is checked, with a detour if the direct path is unsteady.
4. **Watch.** It compares the measured balance point with the expected one and applies the rules in [Design decisions](Design%20decisions.md#how-it-stays-up).
5. **Carried.** Motors stay off while it is lifted.

## What the simulation showed

Each test ran with six loads at five screen angles, 30 runs per test, using the weakest clutch the specification allows. The stand did not fall in any of these.

| Test | Falls | Result with adapting on |
|---|---|---|
| Ten 3 N taps, edges and corners | 0 of 30 | Screen moved 0.6 degrees at most, no motor movement |
| 5 N press at a corner, 3 s | 0 of 30 | Back within 0.6 degrees |
| 14 N knock, base held down | 0 of 30 | Joint slipped up to 31 degrees, back within 0.6 degrees. With adapting off it stayed out of place |
| Slow hand turn, about 15 degrees | 0 of 30 | Kept the new angle within 1.5 degrees |
| Surface tips 12 degrees each way | 0 of 30 | Angle held within 2.2 degrees. At 20 and 100 degrees the arm runs out of travel and is up to 12 degrees off |
| Base shoved, 15 N for 0.2 s | 0 of 30 | No lasting change |
| Lifted, moved, set on a 6 degree slope | 0 of 30 | Re-balanced within 0.6 degrees. At 20 degrees it is 6 degrees off, for the same reason |
| Device 25 mm off centre or 40 mm low | 0 of 36 | Steady, including under a 5 N press |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../4%20Simulation/results/adapting-dark.png">
  <img src="../4%20Simulation/results/adapting.png" alt="Screen angle while the desk tips, and the steepest slope survived" width="760">
</picture>

*Simulated results. Bars show the worst of three screen angles, tipping toward and away from the user.*

**Does choosing the pose matter?** Yes. The test also tried 300 random poses that the arm can reach. 41 of them, about one in seven, failed a firm 7.5 N press. The poses chosen by the stand passed every time.

**Where it fails.** With the strongest clutch, a 0.15 s shove at the top of the screen tipped the stand at 20 N in the worst cases. It survived 15 N in all of them.

### What the simulation leaves out

- Gear play, cable stiffness and wear.
- The grip and the whole stand together. The balance tests treat the device as fixed, and the grip test in [Design decisions](Design%20decisions.md#the-grip-is-a-ledge-enough) treats the cradle as fixed.
- Sideways correction. The arm moves only forward and back. If the iPad is far off to one side, the stand can warn you but not fix it.
- Soft surfaces such as a bed or a lap.
- Real friction. Foot grip of 0.6, pad and jaw grip of 0.4, and the clutch and worm friction are assumptions until tests T-02 to T-04 and T-13. The jaw also held in a check at 0.2.
