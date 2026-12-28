# Design decisions

Design rev B, 27 December 2026. Calculated and simulated, nothing built yet. This page explains the reasoning behind the design.

[Back to the README](../README.md)

## How it stays up

The main idea is that **the stand must never need its motors to stay standing.** Motors, sensors and programs can all fail. So safety comes in three layers, slowest last.

| Layer | How fast | What it handles |
|---|---|---|
| 1. The pose and the weight | Instant, no power | Taps, presses and small bumps. The stand only rests in poses that survive 1.5 times a firm press |
| 2. Slip clutches | Instant, no power | Hard pushes and hand adjustment. In portrait, the screen usually gives way before the base tips |
| 3. Sensing and motors | About 0.3 to 4 s | Being moved, a tilted surface, a steady push, a knocked joint, a different device |

### Adapting when it is touched or moved

| What happens | What the stand does |
|---|---|
| You tap or swipe | Nothing. The pose already allows for it, and motors that buzz at every tap would be annoying |
| A knock shifts a joint | Waits until the touch ends, then puts the screen back where it was |
| You slowly turn the screen by hand | Treats it as a request, keeps the new angle and re-balances around it |
| Someone leans on it | After 0.25 s it moves weight against the push, and returns when the push ends |
| The table tilts | Finds a new steady pose and keeps the screen at the chosen angle, measured from true level |
| You pick it up | Joints hold still so nothing pinches your hand. It re-balances once it is set down |
| You add a case or swap devices | The jaw closes on the new size by itself. The stand weighs it, works out its height and finds a new pose |

A quick knock and a slow hand movement look alike to the sensors. The program separates them by time: contact longer than 1.5 s that moves the screen more than 4 degrees counts as a request. That limit is a first guess to tune with real people.

## The grip: is a ledge enough?

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../3%20Drawings/Pictures/Dark/Sheet%207%20Cradle%20and%20latch.png">
  <img src="../3%20Drawings/Pictures/Sheet%207%20Cradle%20and%20latch.png" alt="Drawing of the cradle, ledge and top jaw" width="100%">
</picture>

Many stands hold the device at the bottom only. That is simpler, so it was tested first. In this test the device sits loose in the cradle, held only by contact, friction and the spring. Each grip was tried with five devices at eight screen angles, which makes 40 runs per column.

| Grip | Standing still | Bumped, 0.3 g | Carried | Top edge pulled, 10 N |
|---|---|---|---|---|
| Ledge only, 5 mm lip | 5 lost | 23 lost | 18 lost | 40 lost |
| Ledge only, 12 mm lip | 4 lost | 19 lost | 15 lost | 34 lost |
| The first design: 5 N latch, 10 degree face | 0 lost | 0 lost | 0 lost | 40 lost |
| **Chosen: 13 N jaw, 30 degree face** | **0 lost** | **0 lost** | **0 lost** | **0 lost** |

**A ledge alone is not enough, because this stand moves.** Up to 60 degrees it survived everything except being pulled. From 70 degrees up, a bump was enough to lose the device, and with the normal 5 mm lip, leaning forward to 100 degrees lost every device with no bump at all. Pulling the top edge is also how people turn a screen by hand, and that took the device out at every angle. A ledge alone would only suit a simpler version that stays below 60 degrees and is always moved by its frame.

The test also showed that **the first latch was too weak.** It held in a bump but let go when the screen was pulled by hand.

### How it adapts

- **One moving part.** The ledge is fixed. The top jaw slides in a slot in the cradle, and two springs pull it down with a steady 13 N. It closes on anything from 64 to 288 mm tall.
- **Any thickness.** The face of the jaw slopes at 30 degrees, so the pull of the springs also presses the device back against the pads. That works for anything up to 15 mm thick.
- **Any width.** Two long pads close to the centre support every phone. Four outer pads support tablets. Nothing grips the sides, where the buttons are.
- **Cameras stay clear.** The jaw has two fingers with a 28 mm gap between them for the front camera.
- **The program adapts too.** Nobody has to tell the stand what it holds. It finds the balance point, and because phones and tablets balance near their middle, that gives the height.

**To fit a device,** put its top edge under the jaw, slide it up, then drop the lower edge behind the ledge. It takes about 13 N, plus the weight of the device.

| Device | Upright | Sideways |
|---|---|---|
| 13-inch iPad Air | Fits, 281 mm | Fits, 215 mm |
| iPad mini | Fits, 195 mm | Fits, 135 mm |
| iPhone 18 Pro Max | Fits, 163 mm | Fits, 78 mm |
| iPhone 13 mini | Fits, 132 mm | Fits, 64 mm, the smallest |
| 14.6-inch Galaxy Tab S11 Ultra | Too tall, 326 mm | Fits, 209 mm |

### Other ideas that were rejected

| Idea | Why not |
|---|---|
| Both jaws move and centre the device | The lower jaw would carry the weight, so the springs would have to be much stronger. The charging gap would move too |
| A motor for the jaw | It would not adjust with a flat battery, and it adds weight at the worst place |
| A ratchet or screw clamp | It holds harder, but you would have to set it every time |
| Magnets | Strength and layout differ between devices, and cases weaken them |
| A longer slide for 326 mm | It needs a third sliding stage and adds play, for a size that already fits sideways |

**Limits to know about.** With an iPad sideways, the jaw sits where an Apple Pencil charges on the top edge, so take the Pencil off or charge it separately. A small phone sideways leaves the top of the cradle showing above it. The catalogue life of the springs is about 4,000 full strokes, so they must be easy to replace.

## Why it is designed this way

| Choice | Instead of | Reason |
|---|---|---|
| Three motorised joints | One or two | The screen angle uses one joint. The other two move the weight over the feet, which an ordinary folding stand leaves to the user |
| Heavy steel plate, 1.28 kg | A much larger base | Weight placed low resists tipping without taking up the desk |
| Shallow worm gears | Ordinary gears or servos | They hold still with no power, so the battery is only used while moving. The cost is speed and some noise |
| A slip clutch in each joint | A rigid drive | Allows hand movement with no charge, and protects the gears and fingers |
| Load cells in the feet | A camera or a list of devices | They measure the balance point directly, for any device and case |
| Angle sensor after the clutch | Counting motor turns | The stand still knows its pose after a hand move or a slip |
| Sprung jaw at the top | Ledge only | A ledge lets go when the stand is bumped or the screen is pulled by hand. See [The grip](#the-grip-is-a-ledge-enough) |
| Dial on the side | App only | It works straight away and rolls the same way the screen tilts |
| Rules first, learning second | Learning only | Known physics gives a safe, explainable starting point. Learning can then improve it |

### How it differs from ordinary folding stands

This design has a sensing base, enclosed drives with forked links, an open cradle instead of a solid plate, a sprung top jaw and a dial. Folding arms and ledges are common ideas, and no patent search has been done.
