# Design specifications

Design rev B, 27 December 2026. Calculated and simulated, nothing built yet.

[Back to the README](../README.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../3%20Drawings/Pictures/Dark/Sheet%201%20General%20arrangement.png">
  <img src="../3%20Drawings/Pictures/Sheet%201%20General%20arrangement.png" alt="General arrangement drawing with side, front and top views" width="100%">
</picture>

## Requirements

"Calculated" means worked out by hand formulas in [sizing.py](../4%20Simulation/sizing.py). "Simulated" means it passed in the physics simulation. "To test" needs hardware.

| No | Requirement | Target | Status |
|---|---|---|---|
| S-01 | Devices | 64 to 288 mm tall as placed, up to 15 mm thick and 1.0 kg with a case. Covers every iPhone and iPad size checked, both ways up | Simulated |
| S-02 | Screen angle | 20 to 100 degrees from the table. 90 is upright, 100 leans forward | Simulated |
| S-03 | Angle accuracy | Within 1 degree of the requested angle | Simulated: 0.6 worst on a level desk, 2.2 on a slope, more at the ends of travel. To test |
| S-04 | Firm press | 5 N at any screen edge, with 1.5 times margin, no foot lifts | Simulated, 8.0 N worst (a joint gives first) |
| S-05 | Sloped surface | Steady at 10 degrees in any pose, screen angle corrected | Simulated front to back only |
| S-06 | Settling | In a new pose within 5 s of the angle changing | Simulated for typical moves |
| S-07 | Tap behaviour | No motor movement during normal tapping | Simulated |
| S-08 | No power | Holds position. Moves by hand with one hand on the base | Calculated. To test |
| S-09 | Hand force | 10 N at the top edge to tilt, about 23 N to move the arm | Calculated. To test |
| S-10 | Battery | 10 days of normal use. Full charge in about 4 hours from USB-C | Estimated. To test |
| S-11 | Pinch safety | Motor stops within 0.1 s of a blocked joint and backs off | To design and test |
| S-12 | Noise | Under 40 dB(A) at 0.5 m while moving | To test |
| S-13 | Size and mass | Base 200 x 180 mm, about 3.3 kg | Calculated |
| S-14 | Life | 10,000 moves with no loss of holding force | To test |
| S-15 | Device care | No scratches, cameras and port clear, jaw overlaps only the outer 7 mm of the front | To test |
| S-16 | Grip | Holds a 10 N pull on the top edge and a 0.3 g bump at every angle. Adjusts by itself, with no power | Simulated |

## Drives

|  | Shoulder | Elbow | Wrist |
|---|---|---|---|
| Worst load in allowed poses | 3.86 N·m | 2.98 N·m | 1.15 N·m |
| Clutch slips at | 5.0 N·m ±15 % | 4.5 N·m ±15 % | 1.8 N·m ±15 % |
| Margin with the weakest clutch | 1.10 | 1.28 | 1.33 |
| Gear rating | 5.79 N·m | 5.79 N·m | 2.67 N·m |
| Speed limit used by the program | 9.5 deg/s | 10 deg/s | 28 deg/s |
| Motor load, share of stall | 34 % | 21 % | 10 % |

The shoulder is the tightest part of the design. Its strongest allowed clutch, 5.75 N·m, is just under the gear rating, and its weakest is just 10 % above the worst load. The program enforces this by refusing poses that need more. The earlier calculation had this margin just below 1.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../3%20Drawings/Pictures/Dark/Sheet%202%20Range%20of%20motion.png">
  <img src="../3%20Drawings/Pictures/Sheet%202%20Range%20of%20motion.png" alt="Drawing of the stand at 20, 45, 70 and 100 degrees" width="100%">
</picture>
