# Material choices

Calculated only. **No material is final yet.** The parts list and drawings use a working choice for each part, so that masses and prices could be estimated. This page shows those choices and what would change them.

[Back to the README](../README.md)

## Working choices

| Part | Working choice | Why it is a sensible start | Also considering | The trade-off |
|---|---|---|---|---|
| Arm links and pedestal | 6061 aluminium, machined | Stiff, easy to machine, holds bearings well | Printed PA12 nylon, magnesium or aluminium die casting | Plastic is lighter and flexes more. Casting needs a mould, so it only pays off in volume |
| Ballast plate | Mild steel, 5 mm | Dense and cheap, laser cut from sheet | Less steel with a wider base | Weight against desk space |
| Cradle and ledge | Aluminium plate | Thin and stiff behind the device | Bent sheet, printed nylon | Weight high up tips the stand most easily, but the plate must not bow |
| Base cover | ABS or PETG | Light, insulates, lets the radio through | Bent aluminium sheet | Looks and feel against cost and radio signal |
| Worm wheels | Bronze on a steel worm | The usual pair for sliding gears, with a published rating | Acetal (POM) | Quieter and cheaper against load rating and wear |
| Pads and jaw faces | Silicone | Soft, grips glass and metal | TPU, printed | Grip against ease of making |

## First comparison: the arm links

[materials.py](../4%20Simulation/materials.py) treats each link as a closed box, 46 x 27 mm with a 3 mm wall, bent by the worst load the design allows.

| Material | Density, g/cm³ | Stiffness, GPa | Both housings | Flex at the screen |
|---|---|---|---|---|
| 6061 aluminium | 2.70 | 68.9 | 304 g | 0.02° |
| AZ91D magnesium | 1.81 | 45 | 204 g | 0.03° |
| PA12 nylon, printed | 0.93 | 1.65 | 105 g | 0.75° |
| PETG, printed | 1.27 | 1.5 | 143 g | 0.83° |

What this says:

- **Stress is not the problem.** It is about 1 MPa in every case, far below what any of these can take. The aluminium links are stronger than they need to be, so a thinner wall is worth trying.
- **Flex is.** The screen angle has to be within 1 degree, and plastic would use most of that. The motion sensor in the cradle could measure the flex and correct for it.
- **The arm is not where most of the weight is.** Changing it from aluminium to nylon saves about 200 g. The steel plate alone is 1,280 g.

What it leaves out: openings, bearing seats, screws, and plastic slowly creeping under a steady load. Real links will flex more than this.

## How the choice will be made

1. Model the parts in 3D with the working choices, to get real masses.
2. Check the links and cradle under load, then thin the walls.
3. Print the links in plastic first. It is a cheap fit check and shows the real flex.
4. Compare quotes for one stand and for a small batch.
5. Put the new masses in the simulation and repeat the press, shove and slope tests.

## Where the numbers come from

- [6061-T6 aluminium, ASM data sheet](https://quickparts.com/wp-content/uploads/2024/05/Aluminum-6061.pdf)
- [AZ91D density, AZoM](https://www.azom.com/article.aspx?ArticleID=9219) and [stiffness, Total Materia](https://www.totalmateria.com/en-us/material/3308656)
- [PA12 (EOS PA 2200) data sheet](https://www.shapeways.com/wp-content/uploads/sites/3/2021/10/Material-Data-sheet-Nylon-12-PA2200.pdf)
- [PETG stiffness, Prusament data sheet](https://www.3dprintergear.com.au/assets/files/technical-data-sheet%20(1).pdf) and [density, MG Chemicals](https://mgchemicals.com/downloads/tds/tds-3d-filaments-petg.pdf)
