<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Docs/Art/banner-dark.svg">
  <img src="Docs/Art/banner-light.svg" alt="Smart iPad stand. Set the angle and it finds its own balance. Tested in simulation, not built yet" width="100%">
</picture>

Folding stands can tip when you change the angle, because the weight moves and the base does not. This one weighs the device, works out where its balance point is, and moves three motorised joints to keep it steady.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Docs/Art/figures-dark.svg">
  <img src="Docs/Art/figures-light.svg" alt="64 to 288 mm device height. 20 to 100 degree screen angle. No falls in 246 simulated test runs. 3.3 kg" width="100%">
</picture>

**[Try to upset it](#try-to-upset-it)** · **[The grip](#one-grip-any-size)** · **[Inside](#whats-inside)** · **[How it decides](#how-it-decides)** · **[Drawings](#engineering-drawings)** · **[Status](#where-it-stands)**

## Try to upset it

The desk tips by 12 degrees. One stand adapts and the other does not.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Docs/Art/replay-dark.svg">
  <img src="Docs/Art/replay-light.svg" alt="Simulation replay. With adapting off the screen drifts to 82 degrees. With adapting on it comes back to about 70 degrees" width="100%">
</picture>

**Now pick one yourself.** Each opens a replay of the physics simulation, in real time.

<details>
<summary><b>Tap the screen</b></summary>
<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Docs/Art/tap-dark.svg">
  <img src="Docs/Art/tap-light.svg" alt="Simulation replay. Six taps move the screen by half a degree at most" width="100%">
</picture>

</details>

<details>
<summary><b>Knock it</b></summary>
<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Docs/Art/knock-dark.svg">
  <img src="Docs/Art/knock-light.svg" alt="Simulation replay. A knock turns the screen by 23 degrees and the stand puts it back" width="100%">
</picture>

</details>

<details>
<summary><b>Turn it by hand</b></summary>
<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Docs/Art/turn-dark.svg">
  <img src="Docs/Art/turn-light.svg" alt="Simulation replay. The screen is turned by hand from 70 to 47 degrees and the stand keeps the new angle" width="100%">
</picture>

</details>

<details>
<summary><b>Pick it up and put it on a slope</b></summary>
<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Docs/Art/carry-dark.svg">
  <img src="Docs/Art/carry-light.svg" alt="Simulation replay. The stand is lifted, moved to a 6 degree slope and set down, and returns to the chosen angle" width="100%">
</picture>

</details>

## One grip, any size

<table>
<tr>
<td width="50%"><img src="Docs/Art/concept-sideways.jpg" alt="Concept image of the stand holding an iPad sideways" width="100%"></td>
<td width="50%"><img src="Docs/Art/concept-jaw.jpg" alt="Concept image of the top jaw holding the edge of an iPad" width="100%"></td>
</tr>
</table>

<sub>AI-generated, for illustrative purposes only.</sub>

A sprung jaw closes on the top edge by itself, from a small iPhone on its side to a 13-inch iPad. It needs no motor and no power. A simpler bottom ledge was tested first, and it lost the device in about half of the bump and carry tests. [See the comparison](Docs/Design%20decisions.md#the-grip-is-a-ledge-enough).

## What's inside

<img align="right" src="Docs/Art/concept-exploded.jpg" alt="Concept image of the whole stand taken apart" width="46%">

**It never needs its motors to stay standing.** Worm gears hold every joint with no power, and slip clutches let you move it by hand with a flat battery.

- **Four load cells** in the feet find the balance point.
- **Three worm-gear joints** set the angle and shift the weight.
- **A slip clutch in each joint** protects gears and fingers.
- **A 1.28 kg steel plate** keeps the weight low.
- **An ESP32-S3** checks the balance 100 times a second.
- **Two 18650 cells** charge over USB-C.

[Every part, with prices](Docs/Materials%20list.md)

<sub>Image: AI-generated, for illustrative purposes only.</sub>

<br clear="both">

## How it decides

```mermaid
flowchart TB
    subgraph A[" "]
        direction LR
        W["<b>Weigh</b><br>Four feet find the mass and balance point"] --> P["<b>Plan</b><br>Pick the steadiest pose at your angle"]
        P --> M["<b>Move</b><br>Three joints arrive together"]
    end
    A --> K["<b>Watch</b><br>100 times a second"]
    K -->|"Tap"| I["<b>Ignore it</b><br>The pose already allows for it"]
    K -->|"Knock"| B["<b>Put it back</b>"]
    K -->|"Slope, long push<br>or new angle"| R["<b>Plan again</b>"]
    K -->|"Lifted"| H["<b>Hold still</b><br>Plan again once set down"]
    classDef step fill:#1E2229,stroke:#FF6B00,stroke-width:2px,color:#F3F4F6
    classDef react fill:#1E2229,stroke:#3B82F6,stroke-width:2px,color:#F3F4F6
    class W,P,M,K step
    class I,B,R,H react
    style A fill:none,stroke:#8B949E,stroke-dasharray:4 4
    linkStyle default stroke:#8B949E,stroke-width:2px
```

<details>
<summary><b>The maths behind a steady pose</b></summary>
<br>

For every pose the arm can reach at the chosen angle, the program works out two margins: the push at the edge of the screen that would lift a foot, $F_{tip}$ in newtons, and the extra slope it could survive, $\theta$ in degrees. The weaker one counts.

$$
score = \min\left(F_{tip},\ 0.75\,\theta\right)
$$

A resting pose must also meet three rules. Here $\tau_i$ is the load on joint $i$, including a firm 5 N press.

$$
F_{tip} \ge 7.5\ \text{N} \qquad \theta \ge 10^\circ \qquad |\tau_i| \le \frac{0.85\ \tau_{slip,i}}{1.1}
$$

The 0.85 allows for the weakest clutch the specification accepts, and the 1.1 adds a further margin. When two poses score about the same, the program prefers the shorter move and the lighter load on the shoulder. The code is in [geometry.py](4%20Simulation/geometry.py).

</details>

## Engineering drawings

<a href="3%20Drawings/Pictures/Sheet%201%20General%20arrangement.png"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="3%20Drawings/Pictures/Dark/Sheet%201%20General%20arrangement.png">
  <img src="3%20Drawings/Pictures/Sheet%201%20General%20arrangement.png" alt="Drawing sheet 1, general arrangement" width="100%">
</picture></a>

Eight A3 sheets, also as a [PDF](3%20Drawings/Smart%20stand%20drawings.pdf) and as [DXF files](3%20Drawings/DXF) for CAD.

<details>
<summary><b>Range of motion</b></summary>
<br>

<a href="3%20Drawings/Pictures/Sheet%202%20Range%20of%20motion.png"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="3%20Drawings/Pictures/Dark/Sheet%202%20Range%20of%20motion.png">
  <img src="3%20Drawings/Pictures/Sheet%202%20Range%20of%20motion.png" alt="Drawing sheet 2, range of motion" width="100%">
</picture></a>

</details>

<details>
<summary><b>Base assembly</b></summary>
<br>

<a href="3%20Drawings/Pictures/Sheet%203%20Base%20assembly.png"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="3%20Drawings/Pictures/Dark/Sheet%203%20Base%20assembly.png">
  <img src="3%20Drawings/Pictures/Sheet%203%20Base%20assembly.png" alt="Drawing sheet 3, base assembly" width="100%">
</picture></a>

</details>

<details>
<summary><b>Ballast plate</b></summary>
<br>

<a href="3%20Drawings/Pictures/Sheet%204%20Ballast%20plate.png"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="3%20Drawings/Pictures/Dark/Sheet%204%20Ballast%20plate.png">
  <img src="3%20Drawings/Pictures/Sheet%204%20Ballast%20plate.png" alt="Drawing sheet 4, ballast plate" width="100%">
</picture></a>

</details>

<details>
<summary><b>Links</b></summary>
<br>

<a href="3%20Drawings/Pictures/Sheet%205%20Links.png"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="3%20Drawings/Pictures/Dark/Sheet%205%20Links.png">
  <img src="3%20Drawings/Pictures/Sheet%205%20Links.png" alt="Drawing sheet 5, links" width="100%">
</picture></a>

</details>

<details>
<summary><b>Joint section</b></summary>
<br>

<a href="3%20Drawings/Pictures/Sheet%206%20Joint%20section.png"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="3%20Drawings/Pictures/Dark/Sheet%206%20Joint%20section.png">
  <img src="3%20Drawings/Pictures/Sheet%206%20Joint%20section.png" alt="Drawing sheet 6, joint section" width="100%">
</picture></a>

</details>

<details>
<summary><b>Cradle, ledge and top jaw</b></summary>
<br>

<a href="3%20Drawings/Pictures/Sheet%207%20Cradle%20and%20latch.png"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="3%20Drawings/Pictures/Dark/Sheet%207%20Cradle%20and%20latch.png">
  <img src="3%20Drawings/Pictures/Sheet%207%20Cradle%20and%20latch.png" alt="Drawing sheet 7, cradle, ledge and top jaw" width="100%">
</picture></a>

</details>

<details>
<summary><b>Electrical block diagram</b></summary>
<br>

<a href="3%20Drawings/Pictures/Sheet%208%20Electrical%20block%20diagram.png"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="3%20Drawings/Pictures/Dark/Sheet%208%20Electrical%20block%20diagram.png">
  <img src="3%20Drawings/Pictures/Sheet%208%20Electrical%20block%20diagram.png" alt="Drawing sheet 8, electrical block diagram" width="100%">
</picture></a>

</details>

## Where it stands

**This is a design, not a finished product.** Nothing has been built, and every result here is calculated or simulated. The product images show the look it is aiming for, and some of their details are wrong.

| Stage | Work |
|---|---|
| Done | Specifications, drawings, materials list, control program, simulated tests |
| Next | 3D model |
| Then | Reinforcement learning on top of the control program, circuit design, first prototype |

**What it can't do yet:** a hard shove of about 20 N at the top can tip it. On a 12 degree slope, the screen can end up to 12 degrees off at the flattest and steepest settings. Friction and gear play still need measuring on real parts.

## Go deeper

| If you want to see | Open |
|---|---|
| Mechanical design | [Design decisions](Docs/Design%20decisions.md) · [Specifications](Docs/Design%20specifications.md) · [Materials list](Docs/Materials%20list.md) |
| Control and simulation | [Program and results](Docs/Control%20program%20and%20results.md) · [controller.py](4%20Simulation/controller.py) · [stand_sim.py](4%20Simulation/stand_sim.py) |
| Testing and planning | [Test plan](Docs/Test%20plan.md) · [Risks and next steps](Docs/Risks%20and%20next%20steps.md) · [Sources](Docs/Sources.md) |

<details>
<summary><b>Run the simulation yourself</b></summary>
<br>

You need Python 3.10 or newer. The physics runs on [MuJoCo](https://mujoco.org).

```bash
cd "4 Simulation"
pip install -r requirements.txt
python run_tests.py     # all simulated tests, about 2 minutes on 4 cores
python grip_test.py     # compares ways of holding the device, about a minute
```

All shared sizes, masses and limits are in [params.py](4%20Simulation/params.py), so start there to change the design.

</details>
