# Materials list

Design rev B, 27 December 2026. Calculated and simulated, nothing built yet. One prototype costs about **US$919.45** in parts. Of that cost, US$176.45 comes from prices checked on 27 December 2026. The rest are estimates that need a quote. Tax and shipping are not included.

[Back to the README](../README.md)

## What goes inside

The full list, with quantities, masses, prices and reasons, is in [2 Materials list.xlsx](../2%20Materials%20list.xlsx). The wiring is on drawing sheet 8, below.

| Function | Part | Why this one |
|---|---|---|
| Brain | ESP32-S3 module | Enough power for the balancing program, Bluetooth built in, inexpensive |
| Foot sensors | Four 5 kg load cells and an ADS131M04 converter | Reads all four feet at the same instant |
| Motion sensing | Two LSM6DSOX | Slope of the surface, true screen angle, wakes the stand when touched |
| Joint angles | Three MA732 | 0.7 degree accuracy at 25 C before calibration |
| Movement | Three 20 mm geared motors, DRV8874 drivers | The driver reports motor current, which reveals a trapped finger |
| Power | Two 18650 cells, 24 Wh, with a BQ25887 charger | Charges from any USB-C supply and balances the cells |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../3%20Drawings/Pictures/Dark/Sheet%203%20Base%20assembly.png">
  <img src="../3%20Drawings/Pictures/Sheet%203%20Base%20assembly.png" alt="Drawing of the parts inside the base" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../3%20Drawings/Pictures/Dark/Sheet%208%20Electrical%20block%20diagram.png">
  <img src="../3%20Drawings/Pictures/Sheet%208%20Electrical%20block%20diagram.png" alt="Block diagram of the electronics" width="100%">
</picture>

## Every part

### Base

| No | Part | Specification | Quantity | Cost (US$) | Price from | Why it is there |
|---|---|---|---|---|---|---|
| 1 | Ballast plate | S235 or 1018 steel, 195 x 175 x 5, laser cut, zinc plated (sheet 4) | 1 | 28.00 | Estimate, get a quote | Weight low down is what keeps the stand upright |
| 2 | Base cover | ABS or PETG, 200 x 180 x 28, 2.5 wall | 1 | 15.00 | Estimate, get a quote | Hides and insulates the electronics |
| 3 | Load cell, 5 kg bar | TAL220B, 55 x 12.7 x 12.7, two M5 holes | 4 | 62.00 | SparkFun product page | One above each foot. Together they locate the balance point |
| 4 | Foot with rubber pad | 16 dia, M5 post, rubber or polyurethane pad | 4 | 8.00 | Estimate, get a quote | Grip on the desk, and passes load to the load cell |
| 5 | Tilt dial | 26 dia aluminium knob on a rotary encoder with push button | 1 | 9.00 | Estimate, get a quote | Pick the angle without an app |
| 6 | Battery cells | Samsung 35E 18650, 3.35 Ah minimum, 8 A | 2 | 11.98 | 18650BatteryStore product page | About 10 days of use per charge (estimate). Buy genuine cells |
| 7 | Battery pack parts | 2S protection board, thermistor, 5 A fuse, nickel strip, wrap | 1 | 9.00 | Estimate, get a quote | Stops overcharge, deep discharge and short circuits |

### Shoulder drive

| No | Part | Specification | Quantity | Cost (US$) | Price from | Why it is there |
|---|---|---|---|---|---|---|
| 8 | Pedestal housing | 6061 aluminium, machined. Bolts to the ballast plate | 1 | 60.00 | Estimate, get a quote | Holds the first drive |
| 9 | Gearmotor, 156:1 | Pololu 3706, 20D, 6 V, 91 rpm, 7.9 kg cm extrapolated stall | 1 | 31.95 | Pololu product page | Drives the shoulder worm at about a third of stall |
| 10 | Worm wheel, 40 teeth | KHK BG1-40R1J8, module 1, bronze. Turn off the hub, bore to 10 | 1 | 30.00 | Estimate, get a quote | Rated 5.79 N·m at 100 rpm, above the clutch setting |
| 11 | Worm, single start | KHK SW1-R1, module 1, 16 pitch dia, 6 bore | 1 | 25.00 | Estimate, get a quote | Shallow thread holds position with no power |
| 12 | Clutch set | 2 steel plates, 2 dry friction linings, disc springs, locknut | 1 | 14.00 | Estimate, get a quote | Lets you move the joint by hand and protects the gears |
| 13 | Joint shaft and bush | 8 dia hardened steel with 7 flat, 8 x 10 polymer bush | 1 | 8.00 | Estimate, get a quote | Carries both forks |
| 14 | Bearing 688ZZ | 8 x 16 x 5 | 2 | 3.00 | Estimate, get a quote | Supports the shaft |

### Lower link and elbow drive

| No | Part | Specification | Quantity | Cost (US$) | Price from | Why it is there |
|---|---|---|---|---|---|---|
| 15 | Lower link housing | 6061 aluminium, machined (sheet 5) | 1 | 75.00 | Estimate, get a quote | 150 between axes |
| 16 | Gearmotor, 156:1 | Pololu 3706 | 1 | 31.95 | Pololu product page | Drives the elbow |
| 17 | Worm wheel, 40 teeth | KHK BG1-40R1J8, as shoulder | 1 | 30.00 | Estimate, get a quote | Same part as the shoulder, to keep the part count low |
| 18 | Worm, single start | KHK SW1-R1 | 1 | 25.00 | Estimate, get a quote | As shoulder |
| 19 | Clutch set | As shoulder, set to 4.5 N·m | 1 | 14.00 | Estimate, get a quote | As shoulder |
| 20 | Joint shaft and bush | As shoulder | 1 | 8.00 | Estimate, get a quote | As shoulder |
| 21 | Bearing 688ZZ | 8 x 16 x 5 | 2 | 3.00 | Estimate, get a quote | As shoulder |

### Upper link and wrist drive

| No | Part | Specification | Quantity | Cost (US$) | Price from | Why it is there |
|---|---|---|---|---|---|---|
| 22 | Upper link housing | 6061 aluminium, machined (sheet 5) | 1 | 65.00 | Estimate, get a quote | 130 between axes |
| 23 | Gearmotor, 63:1 | Pololu 3702, 20D, 6 V, 230 rpm | 1 | 31.95 | Pololu product page | Faster motor, because the wrist sets the screen angle |
| 24 | Worm wheel, 40 teeth | KHK BG0.8-40R1, module 0.8, bronze | 1 | 28.00 | Estimate, get a quote | Rated 2.67 N·m at 300 rpm |
| 25 | Worm, single start | KHK SW0.8-R1, 14 pitch dia | 1 | 23.00 | Estimate, get a quote | As shoulder |
| 26 | Clutch set | Smaller plates, set to 1.8 N·m | 1 | 12.00 | Estimate, get a quote | As shoulder |
| 27 | Joint shaft and bush | As shoulder | 1 | 8.00 | Estimate, get a quote | As shoulder |
| 28 | Bearing 688ZZ | 8 x 16 x 5 | 2 | 3.00 | Estimate, get a quote | As shoulder |

### Cradle

| No | Part | Specification | Quantity | Cost (US$) | Price from | Why it is there |
|---|---|---|---|---|---|---|
| 29 | Cradle and ledge | Aluminium plate with slot, machined fork (sheet 7) | 1 | 65.00 | Estimate, get a quote | Fixed ledge at the bottom. Open shape clears the cameras |
| 30 | Top jaw and slide | Two-stage aluminium slide, 64 to 288 mm, two silicone-faced fingers (sheet 7) | 1 | 30.00 | Estimate, get a quote | Adjusts itself to the height of the device |
| 31 | Constant-force spring | Lee Spring LCF 040 06 038S or similar, 6.6 N, on a 16 mm drum | 2 | 12.00 | Estimate, get a quote | Pulls the jaw down with the same force at every size. No power needed |
| 32 | Silicone pads | 5 thick, 40 to 50 Shore A, bonded. Two long, four small | 6 | 6.00 | Estimate, get a quote | Grip without scratching |

### Electronics (in the base)

| No | Part | Specification | Quantity | Cost (US$) | Price from | Why it is there |
|---|---|---|---|---|---|---|
| 33 | Controller module | ESP32-S3-WROOM-1-N16R8 | 1 | 3.60 | LCSC listing, "from" price | Runs the balancing program. Bluetooth for the app |
| 34 | Load cell converter | TI ADS131M04, 24 bit, 4 channels at once | 1 | 3.02 | LCSC listing, "from" price | Reads all four feet at the same instant |
| 35 | Motor driver | TI DRV8874, 4.5 to 37 V, 6 A peak | 3 | 9.00 | Estimate, get a quote | Also reports motor current, used to detect a trapped finger |
| 36 | Angle sensor | MPS MA732 on a small board, with ring magnet | 3 | 24.00 | Estimate, get a quote | Reads each joint after its clutch |
| 37 | Motion sensor | ST LSM6DSOX, one in base, one in cradle | 2 | 10.00 | Estimate, get a quote | Slope of the desk, true screen angle, wake on touch |
| 38 | Charger | TI BQ25887, 2 cell, up to 2 A, from 5 V USB | 1 | 4.00 | Estimate, get a quote | Charges from any USB-C supply and balances the cells |
| 39 | Circuit board and small parts | 63 x 120, 4 layer, buck supply, USB-C socket, status light | 1 | 60.00 | Estimate, get a quote | Prototype price for a small batch |
| 40 | Cables, screws, inserts | Flexible silicone wire, M2.5 to M5 screws | 1 | 20.00 | Estimate, get a quote |  |

## Tools and test gear

| Tool | Needed for | Note |
|---|---|---|
| CAD program (Fusion, Onshape or FreeCAD) | 3D model | The DXF sheets import at full size |
| Python with MuJoCo | Simulation and learning | Already used here. Runs on a Mac |
| ESP32-S3 development board | First sensor and motor trials | Before any custom circuit board |
| Bench power supply with current limit | Safe first power-up | Never start on the battery |
| Multimeter | Wiring checks |  |
| Soldering iron | Load cell and sensor wiring |  |
| 3D printer or print service | Fit-check parts | Print housings in PETG before paying for aluminium |
| Hex keys, circlip pliers, M8 locknut spanner | Joint assembly |  |
| Digital force gauge, 50 N | Tests T-04, T-06, T-07 | A luggage scale is a rough stand-in |
| Digital angle gauge, 0.1 deg | Tests T-05, T-10 |  |
| Tilting board with a hinge | Test T-10 | A plank and a wedge will do |
| Weights, 0.25 to 1.0 kg, and a dummy iPad | All load tests | Steel or acrylic plate, 281 x 215, 617 g. Do not risk the real one early on |
