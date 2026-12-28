# Risks and next steps

Design rev B, 27 December 2026. Calculated and simulated, nothing built yet.

[Back to the README](../README.md)

## Risks and open questions

| Risk | Plan |
|---|---|
| A hard shove still tips it | Try a wider base or more ballast. This is the main trade-off to settle before the 3D model is final |
| Worm gears can creep when vibrated | Test T-02. The backup is an even shallower worm or a small brake |
| Shoulder margin is thin | Measure the real clutch spread in T-04, then choose between a larger wheel and a counter-spring |
| 3.3 kg is heavy to carry | Now a design goal, because ordinary stands are light. See [Lighter and cheaper](#lighter-and-cheaper) |
| Parts cost is high | Shared parts, printed or cast housings, stock gears. Get quotes before any promise on price |
| Lithium battery and radio rules | Before selling, expect battery tests (UN 38.3, IEC 62133-2), product safety (IEC 62368-1) and FCC checks. A certified radio module does not cover the rest of the product. Confirm the list with a test lab |

**One small-phone result to watch:** in one case, a small phone at 70 degrees, the stand resisted a press on a 24 degree slope with adapting on and 28 with it off. Both are far steeper than any desk.

**If you build it:** use a lithium battery pack with its own protection board, and make the first power-up on a current-limited bench supply. Keep fingers out of the arm, because the pinch protection has not been designed or tested yet.

**Patents:** no patent search has been done.

## What comes next

### 3D model

Import the DXF sheets into CAD at full size and model the ballast plate, base, one joint, both links and the cradle, in that order. Check the elbow and wrist for contact through the full travel. Drawing the parts already revealed one collision between the cradle and the upper link, which is now blocked by a wrist limit of 95 to 178 degrees. Replace the estimated masses with the CAD values and run the simulation again.

### Lighter and cheaper

The stand is about 3.3 kg, and 1.28 kg of that is the steel plate. One prototype costs about US$919 in parts. Both should come down, without giving up the safety margin. The materials being compared are in [Material choices](Material%20choices.md).

| Question | How to answer it |
|---|---|
| How much ballast is really needed? | Reduce the plate in steps and repeat the press, shove and slope tests in the simulation |
| Can a wider base replace weight? | Compare foot spacings at the same margin, and weigh that against desk space |
| Which parts are heavier than they need to be? | Use the CAD masses and stresses to thin the links, housings and cradle |
| Which way of making each part is cheapest? | Compare printed, machined, cast and bent sheet parts, for one prototype and for a small batch |

### Reinforcement learning

The rule-based program already balances the stand, so learning has to earn its place. The plan is for it to add small corrections on top of the existing program, an approach known as residual reinforcement learning. The safety checks stay in charge.

| Piece | Plan |
|---|---|
| What it sees | Four foot loads, surface slope, three joint angles, wanted angle, all with a short history |
| What it controls | A small speed correction for each joint, clipped by the safety checks |
| What it is rewarded for | Tipping margin and the right angle. It loses points for movement, noise, energy and falls |
| How it is trained | Random masses, friction, clutch strength, sensor noise, gear play, pushes and slopes, so that it copes with a real stand |
| How it is judged | Against the current program on pushes and slopes it has never seen. It must recover faster or resist more, with no extra falls |
| Best use | Pushes, soft surfaces and moving vehicles, where simple rules are weakest |
