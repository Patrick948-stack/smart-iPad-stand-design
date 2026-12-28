<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="Docs/Art/hero-still.webp">
  <img src="Docs/Art/hero.webp" alt="Smart iPad stand. Set the angle and it finds its own balance. A 3D block model of the stand moves its three joints as the screen angle changes" width="100%">
</picture>

Folding stands can tip when you change the angle, because the weight moves and the base does not. This one weighs the device, works out where its balance point is, and moves three motorised joints to keep it steady.

**It is designed and tested in simulation. It has not been built yet.** The motion above is the real control program running in the physics simulation, at twice real speed.

<img src="Docs/Art/figures.svg" alt="64 to 288 mm device height. 20 to 100 degree screen angle. No falls in 246 simulated runs. 3.3 kg, calculated" width="100%">

**[Turn it around](#turn-it-around)** · **[Steps](#step-by-step)** · **[Try to upset it](#try-to-upset-it)** · **[The grip](#one-grip-any-size)** · **[Inside](#whats-inside)** · **[How it decides](#how-it-decides)** · **[Drawings](#engineering-drawings)**

## Turn it around

Drag to rotate, scroll to zoom.

```stl
solid stand
facet normal 0 0 -1
outer loop
vertex -79 -69 0
vertex -77 -75 0
vertex -79 -81 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -85 -67 0
vertex -79 -69 0
vertex -79 -81 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -91 -69 0
vertex -85 -67 0
vertex -79 -81 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -93 -75 0
vertex -91 -69 0
vertex -79 -81 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -91 -81 0
vertex -93 -75 0
vertex -79 -81 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -85 -83 0
vertex -91 -81 0
vertex -79 -81 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79 -81 6
vertex -77 -75 6
vertex -79 -69 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79 -81 6
vertex -79 -69 6
vertex -85 -67 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79 -81 6
vertex -85 -67 6
vertex -91 -69 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79 -81 6
vertex -91 -69 6
vertex -93 -75 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79 -81 6
vertex -93 -75 6
vertex -91 -81 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79 -81 6
vertex -91 -81 6
vertex -85 -83 6
endloop
endfacet
facet normal 0.32 -0.95 0
outer loop
vertex -79 -81 6
vertex -85 -83 6
vertex -79 -81 0
endloop
endfacet
facet normal 0.32 -0.95 0
outer loop
vertex -79 -81 0
vertex -85 -83 6
vertex -85 -83 0
endloop
endfacet
facet normal -0.32 -0.95 0
outer loop
vertex -85 -83 6
vertex -91 -81 6
vertex -85 -83 0
endloop
endfacet
facet normal -0.32 -0.95 0
outer loop
vertex -85 -83 0
vertex -91 -81 6
vertex -91 -81 0
endloop
endfacet
facet normal -0.95 -0.32 0
outer loop
vertex -91 -81 6
vertex -93 -75 6
vertex -91 -81 0
endloop
endfacet
facet normal -0.95 -0.32 0
outer loop
vertex -91 -81 0
vertex -93 -75 6
vertex -93 -75 0
endloop
endfacet
facet normal -0.95 0.32 0
outer loop
vertex -93 -75 6
vertex -91 -69 6
vertex -93 -75 0
endloop
endfacet
facet normal -0.95 0.32 0
outer loop
vertex -93 -75 0
vertex -91 -69 6
vertex -91 -69 0
endloop
endfacet
facet normal -0.32 0.95 0
outer loop
vertex -91 -69 6
vertex -85 -67 6
vertex -91 -69 0
endloop
endfacet
facet normal -0.32 0.95 0
outer loop
vertex -91 -69 0
vertex -85 -67 6
vertex -85 -67 0
endloop
endfacet
facet normal 0.32 0.95 0
outer loop
vertex -85 -67 6
vertex -79 -69 6
vertex -85 -67 0
endloop
endfacet
facet normal 0.32 0.95 0
outer loop
vertex -85 -67 0
vertex -79 -69 6
vertex -79 -69 0
endloop
endfacet
facet normal 0.95 -0.32 0
outer loop
vertex -77 -75 6
vertex -79 -81 6
vertex -77 -75 0
endloop
endfacet
facet normal 0.95 -0.32 0
outer loop
vertex -77 -75 0
vertex -79 -81 6
vertex -79 -81 0
endloop
endfacet
facet normal 0.95 0.32 0
outer loop
vertex -79 -69 6
vertex -77 -75 6
vertex -79 -69 0
endloop
endfacet
facet normal 0.95 0.32 0
outer loop
vertex -79 -69 0
vertex -77 -75 6
vertex -77 -75 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -79 81 0
vertex -77 75 0
vertex -79 69 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -85 83 0
vertex -79 81 0
vertex -79 69 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -91 81 0
vertex -85 83 0
vertex -79 69 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -93 75 0
vertex -91 81 0
vertex -79 69 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -91 69 0
vertex -93 75 0
vertex -79 69 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -85 67 0
vertex -91 69 0
vertex -79 69 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79 69 6
vertex -77 75 6
vertex -79 81 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79 69 6
vertex -79 81 6
vertex -85 83 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79 69 6
vertex -85 83 6
vertex -91 81 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79 69 6
vertex -91 81 6
vertex -93 75 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79 69 6
vertex -93 75 6
vertex -91 69 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79 69 6
vertex -91 69 6
vertex -85 67 6
endloop
endfacet
facet normal 0.32 -0.95 0
outer loop
vertex -79 69 6
vertex -85 67 6
vertex -79 69 0
endloop
endfacet
facet normal 0.32 -0.95 0
outer loop
vertex -79 69 0
vertex -85 67 6
vertex -85 67 0
endloop
endfacet
facet normal -0.32 -0.95 0
outer loop
vertex -85 67 6
vertex -91 69 6
vertex -85 67 0
endloop
endfacet
facet normal -0.32 -0.95 0
outer loop
vertex -85 67 0
vertex -91 69 6
vertex -91 69 0
endloop
endfacet
facet normal -0.95 -0.32 0
outer loop
vertex -91 69 6
vertex -93 75 6
vertex -91 69 0
endloop
endfacet
facet normal -0.95 -0.32 0
outer loop
vertex -91 69 0
vertex -93 75 6
vertex -93 75 0
endloop
endfacet
facet normal -0.95 0.32 0
outer loop
vertex -93 75 6
vertex -91 81 6
vertex -93 75 0
endloop
endfacet
facet normal -0.95 0.32 0
outer loop
vertex -93 75 0
vertex -91 81 6
vertex -91 81 0
endloop
endfacet
facet normal -0.32 0.95 0
outer loop
vertex -91 81 6
vertex -85 83 6
vertex -91 81 0
endloop
endfacet
facet normal -0.32 0.95 0
outer loop
vertex -91 81 0
vertex -85 83 6
vertex -85 83 0
endloop
endfacet
facet normal 0.32 0.95 0
outer loop
vertex -85 83 6
vertex -79 81 6
vertex -85 83 0
endloop
endfacet
facet normal 0.32 0.95 0
outer loop
vertex -85 83 0
vertex -79 81 6
vertex -79 81 0
endloop
endfacet
facet normal 0.95 -0.32 0
outer loop
vertex -77 75 6
vertex -79 69 6
vertex -77 75 0
endloop
endfacet
facet normal 0.95 -0.32 0
outer loop
vertex -77 75 0
vertex -79 69 6
vertex -79 69 0
endloop
endfacet
facet normal 0.95 0.32 0
outer loop
vertex -79 81 6
vertex -77 75 6
vertex -79 81 0
endloop
endfacet
facet normal 0.95 0.32 0
outer loop
vertex -79 81 0
vertex -77 75 6
vertex -77 75 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 91 -69 0
vertex 93 -75 0
vertex 91 -81 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 85 -67 0
vertex 91 -69 0
vertex 91 -81 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 79 -69 0
vertex 85 -67 0
vertex 91 -81 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 77 -75 0
vertex 79 -69 0
vertex 91 -81 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 79 -81 0
vertex 77 -75 0
vertex 91 -81 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 85 -83 0
vertex 79 -81 0
vertex 91 -81 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 91 -81 6
vertex 93 -75 6
vertex 91 -69 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 91 -81 6
vertex 91 -69 6
vertex 85 -67 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 91 -81 6
vertex 85 -67 6
vertex 79 -69 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 91 -81 6
vertex 79 -69 6
vertex 77 -75 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 91 -81 6
vertex 77 -75 6
vertex 79 -81 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 91 -81 6
vertex 79 -81 6
vertex 85 -83 6
endloop
endfacet
facet normal 0.32 -0.95 0
outer loop
vertex 91 -81 6
vertex 85 -83 6
vertex 91 -81 0
endloop
endfacet
facet normal 0.32 -0.95 0
outer loop
vertex 91 -81 0
vertex 85 -83 6
vertex 85 -83 0
endloop
endfacet
facet normal -0.32 -0.95 0
outer loop
vertex 85 -83 6
vertex 79 -81 6
vertex 85 -83 0
endloop
endfacet
facet normal -0.32 -0.95 0
outer loop
vertex 85 -83 0
vertex 79 -81 6
vertex 79 -81 0
endloop
endfacet
facet normal -0.95 -0.32 0
outer loop
vertex 79 -81 6
vertex 77 -75 6
vertex 79 -81 0
endloop
endfacet
facet normal -0.95 -0.32 0
outer loop
vertex 79 -81 0
vertex 77 -75 6
vertex 77 -75 0
endloop
endfacet
facet normal -0.95 0.32 0
outer loop
vertex 77 -75 6
vertex 79 -69 6
vertex 77 -75 0
endloop
endfacet
facet normal -0.95 0.32 0
outer loop
vertex 77 -75 0
vertex 79 -69 6
vertex 79 -69 0
endloop
endfacet
facet normal -0.32 0.95 0
outer loop
vertex 79 -69 6
vertex 85 -67 6
vertex 79 -69 0
endloop
endfacet
facet normal -0.32 0.95 0
outer loop
vertex 79 -69 0
vertex 85 -67 6
vertex 85 -67 0
endloop
endfacet
facet normal 0.32 0.95 0
outer loop
vertex 85 -67 6
vertex 91 -69 6
vertex 85 -67 0
endloop
endfacet
facet normal 0.32 0.95 0
outer loop
vertex 85 -67 0
vertex 91 -69 6
vertex 91 -69 0
endloop
endfacet
facet normal 0.95 -0.32 0
outer loop
vertex 93 -75 6
vertex 91 -81 6
vertex 93 -75 0
endloop
endfacet
facet normal 0.95 -0.32 0
outer loop
vertex 93 -75 0
vertex 91 -81 6
vertex 91 -81 0
endloop
endfacet
facet normal 0.95 0.32 0
outer loop
vertex 91 -69 6
vertex 93 -75 6
vertex 91 -69 0
endloop
endfacet
facet normal 0.95 0.32 0
outer loop
vertex 91 -69 0
vertex 93 -75 6
vertex 93 -75 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 91 81 0
vertex 93 75 0
vertex 91 69 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 85 83 0
vertex 91 81 0
vertex 91 69 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 79 81 0
vertex 85 83 0
vertex 91 69 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 77 75 0
vertex 79 81 0
vertex 91 69 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 79 69 0
vertex 77 75 0
vertex 91 69 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 85 67 0
vertex 79 69 0
vertex 91 69 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 91 69 6
vertex 93 75 6
vertex 91 81 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 91 69 6
vertex 91 81 6
vertex 85 83 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 91 69 6
vertex 85 83 6
vertex 79 81 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 91 69 6
vertex 79 81 6
vertex 77 75 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 91 69 6
vertex 77 75 6
vertex 79 69 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 91 69 6
vertex 79 69 6
vertex 85 67 6
endloop
endfacet
facet normal 0.32 -0.95 0
outer loop
vertex 91 69 6
vertex 85 67 6
vertex 91 69 0
endloop
endfacet
facet normal 0.32 -0.95 0
outer loop
vertex 91 69 0
vertex 85 67 6
vertex 85 67 0
endloop
endfacet
facet normal -0.32 -0.95 0
outer loop
vertex 85 67 6
vertex 79 69 6
vertex 85 67 0
endloop
endfacet
facet normal -0.32 -0.95 0
outer loop
vertex 85 67 0
vertex 79 69 6
vertex 79 69 0
endloop
endfacet
facet normal -0.95 -0.32 0
outer loop
vertex 79 69 6
vertex 77 75 6
vertex 79 69 0
endloop
endfacet
facet normal -0.95 -0.32 0
outer loop
vertex 79 69 0
vertex 77 75 6
vertex 77 75 0
endloop
endfacet
facet normal -0.95 0.32 0
outer loop
vertex 77 75 6
vertex 79 81 6
vertex 77 75 0
endloop
endfacet
facet normal -0.95 0.32 0
outer loop
vertex 77 75 0
vertex 79 81 6
vertex 79 81 0
endloop
endfacet
facet normal -0.32 0.95 0
outer loop
vertex 79 81 6
vertex 85 83 6
vertex 79 81 0
endloop
endfacet
facet normal -0.32 0.95 0
outer loop
vertex 79 81 0
vertex 85 83 6
vertex 85 83 0
endloop
endfacet
facet normal 0.32 0.95 0
outer loop
vertex 85 83 6
vertex 91 81 6
vertex 85 83 0
endloop
endfacet
facet normal 0.32 0.95 0
outer loop
vertex 85 83 0
vertex 91 81 6
vertex 91 81 0
endloop
endfacet
facet normal 0.95 -0.32 0
outer loop
vertex 93 75 6
vertex 91 69 6
vertex 93 75 0
endloop
endfacet
facet normal 0.95 -0.32 0
outer loop
vertex 93 75 0
vertex 91 69 6
vertex 91 69 0
endloop
endfacet
facet normal 0.95 0.32 0
outer loop
vertex 91 81 6
vertex 93 75 6
vertex 91 81 0
endloop
endfacet
facet normal 0.95 0.32 0
outer loop
vertex 91 81 0
vertex 93 75 6
vertex 93 75 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 93 -85 6
vertex 78 -90 6
vertex -79 -90 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 98 -78 6
vertex 93 -85 6
vertex -79 -90 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 100 -69 6
vertex 98 -78 6
vertex -79 -90 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 100 69 6
vertex 100 -69 6
vertex -79 -90 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 94 84 6
vertex 100 69 6
vertex -79 -90 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 79 90 6
vertex 94 84 6
vertex -79 -90 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -78 90 6
vertex 79 90 6
vertex -79 -90 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -86 88 6
vertex -78 90 6
vertex -79 -90 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -94 84 6
vertex -86 88 6
vertex -79 -90 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -100 69 6
vertex -94 84 6
vertex -79 -90 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -100 -68 6
vertex -100 69 6
vertex -79 -90 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -98 -76 6
vertex -100 -68 6
vertex -79 -90 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -94 -84 6
vertex -98 -76 6
vertex -79 -90 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79 -90 34
vertex 78 -90 34
vertex 93 -85 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79 -90 34
vertex 93 -85 34
vertex 98 -78 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79 -90 34
vertex 98 -78 34
vertex 100 -69 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79 -90 34
vertex 100 -69 34
vertex 100 69 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79 -90 34
vertex 100 69 34
vertex 94 84 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79 -90 34
vertex 94 84 34
vertex 79 90 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79 -90 34
vertex 79 90 34
vertex -78 90 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79 -90 34
vertex -78 90 34
vertex -86 88 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79 -90 34
vertex -86 88 34
vertex -94 84 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79 -90 34
vertex -94 84 34
vertex -100 69 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79 -90 34
vertex -100 69 34
vertex -100 -68 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79 -90 34
vertex -100 -68 34
vertex -98 -76 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79 -90 34
vertex -98 -76 34
vertex -94 -84 34
endloop
endfacet
facet normal -0.37 -0.93 0
outer loop
vertex -79 -90 34
vertex -94 -84 34
vertex -79 -90 6
endloop
endfacet
facet normal -0.37 -0.93 0
outer loop
vertex -79 -90 6
vertex -94 -84 34
vertex -94 -84 6
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex -94 -84 34
vertex -98 -76 34
vertex -94 -84 6
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex -94 -84 6
vertex -98 -76 34
vertex -98 -76 6
endloop
endfacet
facet normal -0.97 -0.24 0
outer loop
vertex -98 -76 34
vertex -100 -68 34
vertex -98 -76 6
endloop
endfacet
facet normal -0.97 -0.24 0
outer loop
vertex -98 -76 6
vertex -100 -68 34
vertex -100 -68 6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -100 -68 34
vertex -100 69 34
vertex -100 -68 6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -100 -68 6
vertex -100 69 34
vertex -100 69 6
endloop
endfacet
facet normal -0.93 0.37 0
outer loop
vertex -100 69 34
vertex -94 84 34
vertex -100 69 6
endloop
endfacet
facet normal -0.93 0.37 0
outer loop
vertex -100 69 6
vertex -94 84 34
vertex -94 84 6
endloop
endfacet
facet normal -0.45 0.89 0
outer loop
vertex -94 84 34
vertex -86 88 34
vertex -94 84 6
endloop
endfacet
facet normal -0.45 0.89 0
outer loop
vertex -94 84 6
vertex -86 88 34
vertex -86 88 6
endloop
endfacet
facet normal -0.24 0.97 0
outer loop
vertex -86 88 34
vertex -78 90 34
vertex -86 88 6
endloop
endfacet
facet normal -0.24 0.97 0
outer loop
vertex -86 88 6
vertex -78 90 34
vertex -78 90 6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -78 90 34
vertex 79 90 34
vertex -78 90 6
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -78 90 6
vertex 79 90 34
vertex 79 90 6
endloop
endfacet
facet normal 0.37 0.93 0
outer loop
vertex 79 90 34
vertex 94 84 34
vertex 79 90 6
endloop
endfacet
facet normal 0.37 0.93 0
outer loop
vertex 79 90 6
vertex 94 84 34
vertex 94 84 6
endloop
endfacet
facet normal 0.93 0.37 0
outer loop
vertex 94 84 34
vertex 100 69 34
vertex 94 84 6
endloop
endfacet
facet normal 0.93 0.37 0
outer loop
vertex 94 84 6
vertex 100 69 34
vertex 100 69 6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 100 69 34
vertex 100 -69 34
vertex 100 69 6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 100 69 6
vertex 100 -69 34
vertex 100 -69 6
endloop
endfacet
facet normal 0.98 -0.22 0
outer loop
vertex 100 -69 34
vertex 98 -78 34
vertex 100 -69 6
endloop
endfacet
facet normal 0.98 -0.22 0
outer loop
vertex 100 -69 6
vertex 98 -78 34
vertex 98 -78 6
endloop
endfacet
facet normal 0.81 -0.58 0
outer loop
vertex 98 -78 34
vertex 93 -85 34
vertex 98 -78 6
endloop
endfacet
facet normal 0.81 -0.58 0
outer loop
vertex 98 -78 6
vertex 93 -85 34
vertex 93 -85 6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 78 -90 34
vertex -79 -90 34
vertex 78 -90 6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 78 -90 6
vertex -79 -90 34
vertex -79 -90 6
endloop
endfacet
facet normal 0.32 -0.95 0
outer loop
vertex 93 -85 34
vertex 78 -90 34
vertex 93 -85 6
endloop
endfacet
facet normal 0.32 -0.95 0
outer loop
vertex 93 -85 6
vertex 78 -90 34
vertex 78 -90 6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 13 -23 53
vertex 8 -23 55
vertex -32 -23 55
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -32 -23 55
vertex -35 -23 76
vertex -40 -23 86
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -32 -23 55
vertex -40 -23 86
vertex -52 -23 95
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -32 -23 55
vertex -52 -23 95
vertex -65 -23 96
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -32 -23 55
vertex -65 -23 96
vertex -76 -23 90
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -32 -23 55
vertex -76 -23 90
vertex -84 -23 80
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -32 -23 55
vertex -84 -23 80
vertex -90 -23 34
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -32 -23 55
vertex -90 -23 34
vertex 25 -23 34
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -32 -23 55
vertex 25 -23 34
vertex 13 -23 53
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -32 23 55
vertex 8 23 55
vertex 13 23 53
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -40 23 86
vertex -35 23 76
vertex -32 23 55
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -52 23 95
vertex -40 23 86
vertex -32 23 55
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -65 23 96
vertex -52 23 95
vertex -32 23 55
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -76 23 90
vertex -65 23 96
vertex -32 23 55
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -84 23 80
vertex -76 23 90
vertex -32 23 55
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -90 23 34
vertex -84 23 80
vertex -32 23 55
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 25 23 34
vertex -90 23 34
vertex -32 23 55
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 13 23 53
vertex 25 23 34
vertex -32 23 55
endloop
endfacet
facet normal 0.85 0 0.53
outer loop
vertex 13 -23 53
vertex 25 23 34
vertex 13 23 53
endloop
endfacet
facet normal 0.85 0 0.53
outer loop
vertex 25 -23 34
vertex 25 23 34
vertex 13 -23 53
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 25 -23 34
vertex -90 23 34
vertex 25 23 34
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -90 -23 34
vertex -90 23 34
vertex 25 -23 34
endloop
endfacet
facet normal -0.99 0 0.13
outer loop
vertex -90 -23 34
vertex -84 23 80
vertex -90 23 34
endloop
endfacet
facet normal -0.99 0 0.13
outer loop
vertex -84 -23 80
vertex -84 23 80
vertex -90 -23 34
endloop
endfacet
facet normal -0.78 0 0.62
outer loop
vertex -84 -23 80
vertex -76 23 90
vertex -84 23 80
endloop
endfacet
facet normal -0.78 0 0.62
outer loop
vertex -76 -23 90
vertex -76 23 90
vertex -84 -23 80
endloop
endfacet
facet normal -0.48 0 0.88
outer loop
vertex -76 -23 90
vertex -65 23 96
vertex -76 23 90
endloop
endfacet
facet normal -0.48 0 0.88
outer loop
vertex -65 -23 96
vertex -65 23 96
vertex -76 -23 90
endloop
endfacet
facet normal 0.077 0 1
outer loop
vertex -65 -23 96
vertex -52 23 95
vertex -65 23 96
endloop
endfacet
facet normal 0.077 0 1
outer loop
vertex -52 -23 95
vertex -52 23 95
vertex -65 -23 96
endloop
endfacet
facet normal 0.6 0 0.8
outer loop
vertex -52 -23 95
vertex -40 23 86
vertex -52 23 95
endloop
endfacet
facet normal 0.6 0 0.8
outer loop
vertex -40 -23 86
vertex -40 23 86
vertex -52 -23 95
endloop
endfacet
facet normal 0.89 0 0.45
outer loop
vertex -40 -23 86
vertex -35 23 76
vertex -40 23 86
endloop
endfacet
facet normal 0.89 0 0.45
outer loop
vertex -35 -23 76
vertex -35 23 76
vertex -40 -23 86
endloop
endfacet
facet normal 0.99 0 0.14
outer loop
vertex -35 -23 76
vertex -32 23 55
vertex -35 23 76
endloop
endfacet
facet normal 0.99 0 0.14
outer loop
vertex -32 -23 55
vertex -32 23 55
vertex -35 -23 76
endloop
endfacet
facet normal 0.37 0 0.93
outer loop
vertex 8 -23 55
vertex 13 23 53
vertex 8 23 55
endloop
endfacet
facet normal 0.37 0 0.93
outer loop
vertex 13 -23 53
vertex 13 23 53
vertex 8 -23 55
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -32 -23 55
vertex 8 23 55
vertex -32 23 55
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 8 -23 55
vertex 8 23 55
vertex -32 -23 55
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 19 90 9
vertex 23 90 18
vertex 19 90 27
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 19 90 9
vertex 19 90 27
vertex 10 90 31
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 19 90 9
vertex 10 90 31
vertex 1 90 27
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 19 90 9
vertex 1 90 27
vertex -3 90 18
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 19 90 9
vertex -3 90 18
vertex 1 90 9
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 19 90 9
vertex 1 90 9
vertex 10 90 5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 19 100 27
vertex 23 100 18
vertex 19 100 9
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 10 100 31
vertex 19 100 27
vertex 19 100 9
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 1 100 27
vertex 10 100 31
vertex 19 100 9
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -3 100 18
vertex 1 100 27
vertex 19 100 9
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 1 100 9
vertex -3 100 18
vertex 19 100 9
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 10 100 5
vertex 1 100 9
vertex 19 100 9
endloop
endfacet
facet normal 0.41 0 -0.91
outer loop
vertex 19 90 9
vertex 10 100 5
vertex 19 100 9
endloop
endfacet
facet normal 0.41 0 -0.91
outer loop
vertex 10 90 5
vertex 10 100 5
vertex 19 90 9
endloop
endfacet
facet normal -0.41 0 -0.91
outer loop
vertex 10 90 5
vertex 1 100 9
vertex 10 100 5
endloop
endfacet
facet normal -0.41 0 -0.91
outer loop
vertex 1 90 9
vertex 1 100 9
vertex 10 90 5
endloop
endfacet
facet normal -0.91 0 -0.41
outer loop
vertex 1 90 9
vertex -3 100 18
vertex 1 100 9
endloop
endfacet
facet normal -0.91 0 -0.41
outer loop
vertex -3 90 18
vertex -3 100 18
vertex 1 90 9
endloop
endfacet
facet normal -0.91 0 0.41
outer loop
vertex -3 90 18
vertex 1 100 27
vertex -3 100 18
endloop
endfacet
facet normal -0.91 0 0.41
outer loop
vertex 1 90 27
vertex 1 100 27
vertex -3 90 18
endloop
endfacet
facet normal -0.41 0 0.91
outer loop
vertex 1 90 27
vertex 10 100 31
vertex 1 100 27
endloop
endfacet
facet normal -0.41 0 0.91
outer loop
vertex 10 90 31
vertex 10 100 31
vertex 1 90 27
endloop
endfacet
facet normal 0.41 0 0.91
outer loop
vertex 10 90 31
vertex 19 100 27
vertex 10 100 31
endloop
endfacet
facet normal 0.41 0 0.91
outer loop
vertex 19 90 27
vertex 19 100 27
vertex 10 90 31
endloop
endfacet
facet normal 0.91 0 -0.41
outer loop
vertex 23 90 18
vertex 19 100 9
vertex 23 100 18
endloop
endfacet
facet normal 0.91 0 -0.41
outer loop
vertex 19 90 9
vertex 19 100 9
vertex 23 90 18
endloop
endfacet
facet normal 0.91 0 0.41
outer loop
vertex 19 90 27
vertex 23 100 18
vertex 19 100 27
endloop
endfacet
facet normal 0.91 0 0.41
outer loop
vertex 23 90 18
vertex 23 100 18
vertex 19 90 27
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -54 -30 64
vertex -51 -30 70
vertex -54 -30 76
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -54 -30 64
vertex -54 -30 76
vertex -60 -30 79
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -54 -30 64
vertex -60 -30 79
vertex -66 -30 76
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -54 -30 64
vertex -66 -30 76
vertex -69 -30 70
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -54 -30 64
vertex -69 -30 70
vertex -66 -30 64
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -54 -30 64
vertex -66 -30 64
vertex -60 -30 61
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -54 30 76
vertex -51 30 70
vertex -54 30 64
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -60 30 79
vertex -54 30 76
vertex -54 30 64
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -66 30 76
vertex -60 30 79
vertex -54 30 64
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -69 30 70
vertex -66 30 76
vertex -54 30 64
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -66 30 64
vertex -69 30 70
vertex -54 30 64
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -60 30 61
vertex -66 30 64
vertex -54 30 64
endloop
endfacet
facet normal 0.45 0 -0.89
outer loop
vertex -54 -30 64
vertex -60 30 61
vertex -54 30 64
endloop
endfacet
facet normal 0.45 0 -0.89
outer loop
vertex -60 -30 61
vertex -60 30 61
vertex -54 -30 64
endloop
endfacet
facet normal -0.45 0 -0.89
outer loop
vertex -60 -30 61
vertex -66 30 64
vertex -60 30 61
endloop
endfacet
facet normal -0.45 0 -0.89
outer loop
vertex -66 -30 64
vertex -66 30 64
vertex -60 -30 61
endloop
endfacet
facet normal -0.89 0 -0.45
outer loop
vertex -66 -30 64
vertex -69 30 70
vertex -66 30 64
endloop
endfacet
facet normal -0.89 0 -0.45
outer loop
vertex -69 -30 70
vertex -69 30 70
vertex -66 -30 64
endloop
endfacet
facet normal -0.89 0 0.45
outer loop
vertex -69 -30 70
vertex -66 30 76
vertex -69 30 70
endloop
endfacet
facet normal -0.89 0 0.45
outer loop
vertex -66 -30 76
vertex -66 30 76
vertex -69 -30 70
endloop
endfacet
facet normal -0.45 0 0.89
outer loop
vertex -66 -30 76
vertex -60 30 79
vertex -66 30 76
endloop
endfacet
facet normal -0.45 0 0.89
outer loop
vertex -60 -30 79
vertex -60 30 79
vertex -66 -30 76
endloop
endfacet
facet normal 0.45 0 0.89
outer loop
vertex -60 -30 79
vertex -54 30 76
vertex -60 30 79
endloop
endfacet
facet normal 0.45 0 0.89
outer loop
vertex -54 -30 76
vertex -54 30 76
vertex -60 -30 79
endloop
endfacet
facet normal 0.89 0 -0.45
outer loop
vertex -51 -30 70
vertex -54 30 64
vertex -51 30 70
endloop
endfacet
facet normal 0.89 0 -0.45
outer loop
vertex -54 -30 64
vertex -54 30 64
vertex -51 -30 70
endloop
endfacet
facet normal 0.89 0 0.45
outer loop
vertex -54 -30 76
vertex -51 30 70
vertex -54 30 76
endloop
endfacet
facet normal 0.89 0 0.45
outer loop
vertex -51 -30 70
vertex -51 30 70
vertex -54 -30 76
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -76 -23 110
vertex -76 -23 100
vertex -44 -23 100
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -76 -23 110
vertex -44 -23 100
vertex -46 -23 121
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -76 -23 110
vertex -46 -23 121
vertex -55 -23 130
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -76 -23 110
vertex -55 -23 130
vertex -61 -23 148
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -76 -23 110
vertex -61 -23 148
vertex -36 -23 212
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -76 -23 110
vertex -36 -23 212
vertex -35 -23 223
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -76 -23 110
vertex -35 -23 223
vertex -43 -23 238
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -76 -23 110
vertex -43 -23 238
vertex -58 -23 246
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -76 -23 110
vertex -58 -23 246
vertex -95 -23 245
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -76 -23 110
vertex -95 -23 245
vertex -100 -23 242
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -76 -23 110
vertex -100 -23 242
vertex -103 -23 236
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -76 -23 110
vertex -103 -23 236
vertex -88 -23 145
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -44 23 100
vertex -76 23 100
vertex -76 23 110
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -46 23 121
vertex -44 23 100
vertex -76 23 110
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -55 23 130
vertex -46 23 121
vertex -76 23 110
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -61 23 148
vertex -55 23 130
vertex -76 23 110
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -36 23 212
vertex -61 23 148
vertex -76 23 110
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35 23 223
vertex -36 23 212
vertex -76 23 110
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -43 23 238
vertex -35 23 223
vertex -76 23 110
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -58 23 246
vertex -43 23 238
vertex -76 23 110
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -95 23 245
vertex -58 23 246
vertex -76 23 110
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -100 23 242
vertex -95 23 245
vertex -76 23 110
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -103 23 236
vertex -100 23 242
vertex -76 23 110
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -88 23 145
vertex -103 23 236
vertex -76 23 110
endloop
endfacet
facet normal -0.99 0 -0.16
outer loop
vertex -88 -23 145
vertex -103 23 236
vertex -88 23 145
endloop
endfacet
facet normal -0.99 0 -0.16
outer loop
vertex -103 -23 236
vertex -103 23 236
vertex -88 -23 145
endloop
endfacet
facet normal -0.89 0 0.45
outer loop
vertex -103 -23 236
vertex -100 23 242
vertex -103 23 236
endloop
endfacet
facet normal -0.89 0 0.45
outer loop
vertex -100 -23 242
vertex -100 23 242
vertex -103 -23 236
endloop
endfacet
facet normal -0.51 0 0.86
outer loop
vertex -100 -23 242
vertex -95 23 245
vertex -100 23 242
endloop
endfacet
facet normal -0.51 0 0.86
outer loop
vertex -95 -23 245
vertex -95 23 245
vertex -100 -23 242
endloop
endfacet
facet normal -0.027 0 1
outer loop
vertex -95 -23 245
vertex -58 23 246
vertex -95 23 245
endloop
endfacet
facet normal -0.027 0 1
outer loop
vertex -58 -23 246
vertex -58 23 246
vertex -95 -23 245
endloop
endfacet
facet normal 0.47 0 0.88
outer loop
vertex -58 -23 246
vertex -43 23 238
vertex -58 23 246
endloop
endfacet
facet normal 0.47 0 0.88
outer loop
vertex -43 -23 238
vertex -43 23 238
vertex -58 -23 246
endloop
endfacet
facet normal 0.88 0 0.47
outer loop
vertex -43 -23 238
vertex -35 23 223
vertex -43 23 238
endloop
endfacet
facet normal 0.88 0 0.47
outer loop
vertex -35 -23 223
vertex -35 23 223
vertex -43 -23 238
endloop
endfacet
facet normal 1 0 -0.091
outer loop
vertex -35 -23 223
vertex -36 23 212
vertex -35 23 223
endloop
endfacet
facet normal 1 0 -0.091
outer loop
vertex -36 -23 212
vertex -36 23 212
vertex -35 -23 223
endloop
endfacet
facet normal 0.93 0 -0.36
outer loop
vertex -36 -23 212
vertex -61 23 148
vertex -36 23 212
endloop
endfacet
facet normal 0.93 0 -0.36
outer loop
vertex -61 -23 148
vertex -61 23 148
vertex -36 -23 212
endloop
endfacet
facet normal 0.95 0 0.32
outer loop
vertex -61 -23 148
vertex -55 23 130
vertex -61 23 148
endloop
endfacet
facet normal 0.95 0 0.32
outer loop
vertex -55 -23 130
vertex -55 23 130
vertex -61 -23 148
endloop
endfacet
facet normal 0.71 0 0.71
outer loop
vertex -55 -23 130
vertex -46 23 121
vertex -55 23 130
endloop
endfacet
facet normal 0.71 0 0.71
outer loop
vertex -46 -23 121
vertex -46 23 121
vertex -55 -23 130
endloop
endfacet
facet normal 1 0 0.095
outer loop
vertex -46 -23 121
vertex -44 23 100
vertex -46 23 121
endloop
endfacet
facet normal 1 0 0.095
outer loop
vertex -44 -23 100
vertex -44 23 100
vertex -46 -23 121
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -44 -23 100
vertex -76 23 100
vertex -44 23 100
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -76 -23 100
vertex -76 23 100
vertex -44 -23 100
endloop
endfacet
facet normal -0.95 0 -0.32
outer loop
vertex -76 -23 110
vertex -88 23 145
vertex -76 23 110
endloop
endfacet
facet normal -0.95 0 -0.32
outer loop
vertex -88 -23 145
vertex -88 23 145
vertex -76 -23 110
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -76 -23 100
vertex -76 23 110
vertex -76 23 100
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -76 -23 110
vertex -76 23 110
vertex -76 -23 100
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -46 24 59
vertex -42 24 70
vertex -46 24 121
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -46 24 59
vertex -46 24 121
vertex -54 24 130
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -46 24 59
vertex -54 24 130
vertex -66 24 130
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -46 24 59
vertex -66 24 130
vertex -72 24 125
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -46 24 59
vertex -72 24 125
vertex -75 24 118
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -46 24 59
vertex -75 24 118
vertex -77 24 64
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -46 24 59
vertex -77 24 64
vertex -69 24 54
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -46 24 59
vertex -69 24 54
vertex -56 24 52
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -46 28 121
vertex -42 28 70
vertex -46 28 59
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -54 28 130
vertex -46 28 121
vertex -46 28 59
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -66 28 130
vertex -54 28 130
vertex -46 28 59
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -72 28 125
vertex -66 28 130
vertex -46 28 59
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -75 28 118
vertex -72 28 125
vertex -46 28 59
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -77 28 64
vertex -75 28 118
vertex -46 28 59
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -69 28 54
vertex -77 28 64
vertex -46 28 59
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -56 28 52
vertex -69 28 54
vertex -46 28 59
endloop
endfacet
facet normal 0.57 0 -0.82
outer loop
vertex -46 24 59
vertex -56 28 52
vertex -46 28 59
endloop
endfacet
facet normal 0.57 0 -0.82
outer loop
vertex -56 24 52
vertex -56 28 52
vertex -46 24 59
endloop
endfacet
facet normal -0.15 0 -0.99
outer loop
vertex -56 24 52
vertex -69 28 54
vertex -56 28 52
endloop
endfacet
facet normal -0.15 0 -0.99
outer loop
vertex -69 24 54
vertex -69 28 54
vertex -56 24 52
endloop
endfacet
facet normal -0.78 0 -0.62
outer loop
vertex -69 24 54
vertex -77 28 64
vertex -69 28 54
endloop
endfacet
facet normal -0.78 0 -0.62
outer loop
vertex -77 24 64
vertex -77 28 64
vertex -69 24 54
endloop
endfacet
facet normal -1 0 0.037
outer loop
vertex -77 24 64
vertex -75 28 118
vertex -77 28 64
endloop
endfacet
facet normal -1 0 0.037
outer loop
vertex -75 24 118
vertex -75 28 118
vertex -77 24 64
endloop
endfacet
facet normal -0.92 0 0.39
outer loop
vertex -75 24 118
vertex -72 28 125
vertex -75 28 118
endloop
endfacet
facet normal -0.92 0 0.39
outer loop
vertex -72 24 125
vertex -72 28 125
vertex -75 24 118
endloop
endfacet
facet normal -0.64 0 0.77
outer loop
vertex -72 24 125
vertex -66 28 130
vertex -72 28 125
endloop
endfacet
facet normal -0.64 0 0.77
outer loop
vertex -66 24 130
vertex -66 28 130
vertex -72 24 125
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -66 24 130
vertex -54 28 130
vertex -66 28 130
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -54 24 130
vertex -54 28 130
vertex -66 24 130
endloop
endfacet
facet normal 0.75 0 0.66
outer loop
vertex -54 24 130
vertex -46 28 121
vertex -54 28 130
endloop
endfacet
facet normal 0.75 0 0.66
outer loop
vertex -46 24 121
vertex -46 28 121
vertex -54 24 130
endloop
endfacet
facet normal 0.94 0 -0.34
outer loop
vertex -42 24 70
vertex -46 28 59
vertex -42 28 70
endloop
endfacet
facet normal 0.94 0 -0.34
outer loop
vertex -46 24 59
vertex -46 28 59
vertex -42 24 70
endloop
endfacet
facet normal 1 0 0.078
outer loop
vertex -46 24 121
vertex -42 28 70
vertex -46 28 121
endloop
endfacet
facet normal 1 0 0.078
outer loop
vertex -42 24 70
vertex -42 28 70
vertex -46 24 121
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -46 -28 59
vertex -42 -28 70
vertex -46 -28 121
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -46 -28 59
vertex -46 -28 121
vertex -54 -28 130
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -46 -28 59
vertex -54 -28 130
vertex -66 -28 130
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -46 -28 59
vertex -66 -28 130
vertex -72 -28 125
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -46 -28 59
vertex -72 -28 125
vertex -75 -28 118
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -46 -28 59
vertex -75 -28 118
vertex -77 -28 64
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -46 -28 59
vertex -77 -28 64
vertex -69 -28 54
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -46 -28 59
vertex -69 -28 54
vertex -56 -28 52
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -46 -24 121
vertex -42 -24 70
vertex -46 -24 59
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -54 -24 130
vertex -46 -24 121
vertex -46 -24 59
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -66 -24 130
vertex -54 -24 130
vertex -46 -24 59
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -72 -24 125
vertex -66 -24 130
vertex -46 -24 59
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -75 -24 118
vertex -72 -24 125
vertex -46 -24 59
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -77 -24 64
vertex -75 -24 118
vertex -46 -24 59
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -69 -24 54
vertex -77 -24 64
vertex -46 -24 59
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -56 -24 52
vertex -69 -24 54
vertex -46 -24 59
endloop
endfacet
facet normal 0.57 0 -0.82
outer loop
vertex -46 -28 59
vertex -56 -24 52
vertex -46 -24 59
endloop
endfacet
facet normal 0.57 0 -0.82
outer loop
vertex -56 -28 52
vertex -56 -24 52
vertex -46 -28 59
endloop
endfacet
facet normal -0.15 0 -0.99
outer loop
vertex -56 -28 52
vertex -69 -24 54
vertex -56 -24 52
endloop
endfacet
facet normal -0.15 0 -0.99
outer loop
vertex -69 -28 54
vertex -69 -24 54
vertex -56 -28 52
endloop
endfacet
facet normal -0.78 0 -0.62
outer loop
vertex -69 -28 54
vertex -77 -24 64
vertex -69 -24 54
endloop
endfacet
facet normal -0.78 0 -0.62
outer loop
vertex -77 -28 64
vertex -77 -24 64
vertex -69 -28 54
endloop
endfacet
facet normal -1 0 0.037
outer loop
vertex -77 -28 64
vertex -75 -24 118
vertex -77 -24 64
endloop
endfacet
facet normal -1 0 0.037
outer loop
vertex -75 -28 118
vertex -75 -24 118
vertex -77 -28 64
endloop
endfacet
facet normal -0.92 0 0.39
outer loop
vertex -75 -28 118
vertex -72 -24 125
vertex -75 -24 118
endloop
endfacet
facet normal -0.92 0 0.39
outer loop
vertex -72 -28 125
vertex -72 -24 125
vertex -75 -28 118
endloop
endfacet
facet normal -0.64 0 0.77
outer loop
vertex -72 -28 125
vertex -66 -24 130
vertex -72 -24 125
endloop
endfacet
facet normal -0.64 0 0.77
outer loop
vertex -66 -28 130
vertex -66 -24 130
vertex -72 -28 125
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -66 -28 130
vertex -54 -24 130
vertex -66 -24 130
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -54 -28 130
vertex -54 -24 130
vertex -66 -28 130
endloop
endfacet
facet normal 0.75 0 0.66
outer loop
vertex -54 -28 130
vertex -46 -24 121
vertex -54 -24 130
endloop
endfacet
facet normal 0.75 0 0.66
outer loop
vertex -46 -28 121
vertex -46 -24 121
vertex -54 -28 130
endloop
endfacet
facet normal 0.94 0 -0.34
outer loop
vertex -42 -28 70
vertex -46 -24 59
vertex -42 -24 70
endloop
endfacet
facet normal 0.94 0 -0.34
outer loop
vertex -46 -28 59
vertex -46 -24 59
vertex -42 -28 70
endloop
endfacet
facet normal 1 0 0.078
outer loop
vertex -46 -28 121
vertex -42 -24 70
vertex -46 -24 121
endloop
endfacet
facet normal 1 0 0.078
outer loop
vertex -42 -28 70
vertex -42 -24 70
vertex -46 -28 121
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -73 -28 124
vertex -76 -28 100
vertex -44 -28 100
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -73 -28 124
vertex -44 -28 100
vertex -46 -28 120
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -73 -28 124
vertex -46 -28 120
vertex -53 -28 129
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -73 -28 124
vertex -53 -28 129
vertex -61 -28 131
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -73 -28 124
vertex -61 -28 131
vertex -68 -28 129
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -44 28 100
vertex -76 28 100
vertex -73 28 124
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -46 28 120
vertex -44 28 100
vertex -73 28 124
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -53 28 129
vertex -46 28 120
vertex -73 28 124
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -61 28 131
vertex -53 28 129
vertex -73 28 124
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -68 28 129
vertex -61 28 131
vertex -73 28 124
endloop
endfacet
facet normal -0.71 0 0.71
outer loop
vertex -73 -28 124
vertex -68 28 129
vertex -73 28 124
endloop
endfacet
facet normal -0.71 0 0.71
outer loop
vertex -68 -28 129
vertex -68 28 129
vertex -73 -28 124
endloop
endfacet
facet normal -0.27 0 0.96
outer loop
vertex -68 -28 129
vertex -61 28 131
vertex -68 28 129
endloop
endfacet
facet normal -0.27 0 0.96
outer loop
vertex -61 -28 131
vertex -61 28 131
vertex -68 -28 129
endloop
endfacet
facet normal 0.24 0 0.97
outer loop
vertex -61 -28 131
vertex -53 28 129
vertex -61 28 131
endloop
endfacet
facet normal 0.24 0 0.97
outer loop
vertex -53 -28 129
vertex -53 28 129
vertex -61 -28 131
endloop
endfacet
facet normal 0.79 0 0.61
outer loop
vertex -53 -28 129
vertex -46 28 120
vertex -53 28 129
endloop
endfacet
facet normal 0.79 0 0.61
outer loop
vertex -46 -28 120
vertex -46 28 120
vertex -53 -28 129
endloop
endfacet
facet normal 1 0 0.1
outer loop
vertex -46 -28 120
vertex -44 28 100
vertex -46 28 120
endloop
endfacet
facet normal 1 0 0.1
outer loop
vertex -44 -28 100
vertex -44 28 100
vertex -46 -28 120
endloop
endfacet
facet normal -0.99 0 0.12
outer loop
vertex -76 -28 100
vertex -73 28 124
vertex -76 28 100
endloop
endfacet
facet normal -0.99 0 0.12
outer loop
vertex -73 -28 124
vertex -73 28 124
vertex -76 -28 100
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -44 -28 100
vertex -76 28 100
vertex -44 28 100
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -76 -28 100
vertex -76 28 100
vertex -44 -28 100
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -54 -30 226
vertex -61 -30 229
vertex -67 -30 226
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -54 -30 226
vertex -67 -30 226
vertex -70 -30 220
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -54 -30 226
vertex -70 -30 220
vertex -67 -30 214
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -54 -30 226
vertex -67 -30 214
vertex -61 -30 211
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -54 -30 226
vertex -61 -30 211
vertex -54 -30 214
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -54 -30 226
vertex -54 -30 214
vertex -52 -30 220
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -67 30 226
vertex -61 30 229
vertex -54 30 226
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -70 30 220
vertex -67 30 226
vertex -54 30 226
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -67 30 214
vertex -70 30 220
vertex -54 30 226
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -61 30 211
vertex -67 30 214
vertex -54 30 226
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -54 30 214
vertex -61 30 211
vertex -54 30 226
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -52 30 220
vertex -54 30 214
vertex -54 30 226
endloop
endfacet
facet normal 0.95 0 0.32
outer loop
vertex -54 -30 226
vertex -52 30 220
vertex -54 30 226
endloop
endfacet
facet normal 0.95 0 0.32
outer loop
vertex -52 -30 220
vertex -52 30 220
vertex -54 -30 226
endloop
endfacet
facet normal 0.95 0 -0.32
outer loop
vertex -52 -30 220
vertex -54 30 214
vertex -52 30 220
endloop
endfacet
facet normal 0.95 0 -0.32
outer loop
vertex -54 -30 214
vertex -54 30 214
vertex -52 -30 220
endloop
endfacet
facet normal 0.39 0 -0.92
outer loop
vertex -54 -30 214
vertex -61 30 211
vertex -54 30 214
endloop
endfacet
facet normal 0.39 0 -0.92
outer loop
vertex -61 -30 211
vertex -61 30 211
vertex -54 -30 214
endloop
endfacet
facet normal -0.45 0 -0.89
outer loop
vertex -61 -30 211
vertex -67 30 214
vertex -61 30 211
endloop
endfacet
facet normal -0.45 0 -0.89
outer loop
vertex -67 -30 214
vertex -67 30 214
vertex -61 -30 211
endloop
endfacet
facet normal -0.89 0 -0.45
outer loop
vertex -67 -30 214
vertex -70 30 220
vertex -67 30 214
endloop
endfacet
facet normal -0.89 0 -0.45
outer loop
vertex -70 -30 220
vertex -70 30 220
vertex -67 -30 214
endloop
endfacet
facet normal -0.89 0 0.45
outer loop
vertex -70 -30 220
vertex -67 30 226
vertex -70 30 220
endloop
endfacet
facet normal -0.89 0 0.45
outer loop
vertex -67 -30 226
vertex -67 30 226
vertex -70 -30 220
endloop
endfacet
facet normal 0.39 0 0.92
outer loop
vertex -61 -30 229
vertex -54 30 226
vertex -61 30 229
endloop
endfacet
facet normal 0.39 0 0.92
outer loop
vertex -54 -30 226
vertex -54 30 226
vertex -61 -30 229
endloop
endfacet
facet normal -0.45 0 0.89
outer loop
vertex -67 -30 226
vertex -61 30 229
vertex -67 30 226
endloop
endfacet
facet normal -0.45 0 0.89
outer loop
vertex -61 -30 229
vertex -61 30 229
vertex -67 -30 226
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -25 -23 170
vertex 43 -23 113
vertex 53 -23 111
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -25 -23 170
vertex 53 -23 111
vertex 60 -23 117
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -25 -23 170
vertex 60 -23 117
vertex 71 -23 149
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -25 -23 170
vertex 71 -23 149
vertex 67 -23 164
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -25 -23 170
vertex 67 -23 164
vertex 57 -23 172
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -25 -23 170
vertex 57 -23 172
vertex -7 -23 191
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -25 -23 170
vertex -7 -23 191
vertex -9 -23 205
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -25 -23 170
vertex -9 -23 205
vertex -27 -23 218
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -27 -23 218
vertex -44 -23 191
vertex -36 -23 187
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -27 -23 218
vertex -36 -23 187
vertex -25 -23 170
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 53 23 111
vertex 43 23 113
vertex -25 23 170
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 60 23 117
vertex 53 23 111
vertex -25 23 170
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 71 23 149
vertex 60 23 117
vertex -25 23 170
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 67 23 164
vertex 71 23 149
vertex -25 23 170
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 57 23 172
vertex 67 23 164
vertex -25 23 170
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -7 23 191
vertex 57 23 172
vertex -25 23 170
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -9 23 205
vertex -7 23 191
vertex -25 23 170
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -27 23 218
vertex -9 23 205
vertex -25 23 170
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -36 23 187
vertex -44 23 191
vertex -27 23 218
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -25 23 170
vertex -36 23 187
vertex -27 23 218
endloop
endfacet
facet normal -0.84 0 -0.54
outer loop
vertex -25 -23 170
vertex -36 23 187
vertex -25 23 170
endloop
endfacet
facet normal -0.84 0 -0.54
outer loop
vertex -36 -23 187
vertex -36 23 187
vertex -25 -23 170
endloop
endfacet
facet normal -0.45 0 -0.89
outer loop
vertex -36 -23 187
vertex -44 23 191
vertex -36 23 187
endloop
endfacet
facet normal -0.45 0 -0.89
outer loop
vertex -44 -23 191
vertex -44 23 191
vertex -36 -23 187
endloop
endfacet
facet normal -0.85 0 0.53
outer loop
vertex -44 -23 191
vertex -27 23 218
vertex -44 23 191
endloop
endfacet
facet normal -0.85 0 0.53
outer loop
vertex -27 -23 218
vertex -27 23 218
vertex -44 -23 191
endloop
endfacet
facet normal 0.59 0 0.81
outer loop
vertex -27 -23 218
vertex -9 23 205
vertex -27 23 218
endloop
endfacet
facet normal 0.59 0 0.81
outer loop
vertex -9 -23 205
vertex -9 23 205
vertex -27 -23 218
endloop
endfacet
facet normal 0.99 0 0.14
outer loop
vertex -9 -23 205
vertex -7 23 191
vertex -9 23 205
endloop
endfacet
facet normal 0.99 0 0.14
outer loop
vertex -7 -23 191
vertex -7 23 191
vertex -9 -23 205
endloop
endfacet
facet normal 0.28 0 0.96
outer loop
vertex -7 -23 191
vertex 57 23 172
vertex -7 23 191
endloop
endfacet
facet normal 0.28 0 0.96
outer loop
vertex 57 -23 172
vertex 57 23 172
vertex -7 -23 191
endloop
endfacet
facet normal 0.62 0 0.78
outer loop
vertex 57 -23 172
vertex 67 23 164
vertex 57 23 172
endloop
endfacet
facet normal 0.62 0 0.78
outer loop
vertex 67 -23 164
vertex 67 23 164
vertex 57 -23 172
endloop
endfacet
facet normal 0.97 0 0.26
outer loop
vertex 67 -23 164
vertex 71 23 149
vertex 67 23 164
endloop
endfacet
facet normal 0.97 0 0.26
outer loop
vertex 71 -23 149
vertex 71 23 149
vertex 67 -23 164
endloop
endfacet
facet normal 0.95 0 -0.33
outer loop
vertex 71 -23 149
vertex 60 23 117
vertex 71 23 149
endloop
endfacet
facet normal 0.95 0 -0.33
outer loop
vertex 60 -23 117
vertex 60 23 117
vertex 71 -23 149
endloop
endfacet
facet normal 0.65 0 -0.76
outer loop
vertex 60 -23 117
vertex 53 23 111
vertex 60 23 117
endloop
endfacet
facet normal 0.65 0 -0.76
outer loop
vertex 53 -23 111
vertex 53 23 111
vertex 60 -23 117
endloop
endfacet
facet normal -0.64 0 -0.77
outer loop
vertex 43 -23 113
vertex -25 23 170
vertex 43 23 113
endloop
endfacet
facet normal -0.64 0 -0.77
outer loop
vertex -25 -23 170
vertex -25 23 170
vertex 43 -23 113
endloop
endfacet
facet normal -0.2 0 -0.98
outer loop
vertex 53 -23 111
vertex 43 23 113
vertex 53 23 111
endloop
endfacet
facet normal -0.2 0 -0.98
outer loop
vertex 43 -23 113
vertex 43 23 113
vertex 53 -23 111
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -78 24 214
vertex -70 24 205
vertex -24 24 181
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -78 24 214
vertex -24 24 181
vertex -13 24 184
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -78 24 214
vertex -13 24 184
vertex -7 24 193
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -78 24 214
vertex -7 24 193
vertex -7 24 201
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -78 24 214
vertex -7 24 201
vertex -12 24 207
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -78 24 214
vertex -12 24 207
vertex -57 24 238
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -78 24 214
vertex -57 24 238
vertex -69 24 236
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -78 24 214
vertex -69 24 236
vertex -78 24 226
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -24 28 181
vertex -70 28 205
vertex -78 28 214
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -13 28 184
vertex -24 28 181
vertex -78 28 214
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -7 28 193
vertex -13 28 184
vertex -78 28 214
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -7 28 201
vertex -7 28 193
vertex -78 28 214
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -12 28 207
vertex -7 28 201
vertex -78 28 214
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -57 28 238
vertex -12 28 207
vertex -78 28 214
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -69 28 236
vertex -57 28 238
vertex -78 28 214
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -78 28 226
vertex -69 28 236
vertex -78 28 214
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -78 24 214
vertex -78 28 226
vertex -78 28 214
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -78 24 226
vertex -78 28 226
vertex -78 24 214
endloop
endfacet
facet normal -0.74 0 0.67
outer loop
vertex -78 24 226
vertex -69 28 236
vertex -78 28 226
endloop
endfacet
facet normal -0.74 0 0.67
outer loop
vertex -69 24 236
vertex -69 28 236
vertex -78 24 226
endloop
endfacet
facet normal -0.16 0 0.99
outer loop
vertex -69 24 236
vertex -57 28 238
vertex -69 28 236
endloop
endfacet
facet normal -0.16 0 0.99
outer loop
vertex -57 24 238
vertex -57 28 238
vertex -69 24 236
endloop
endfacet
facet normal 0.57 0 0.82
outer loop
vertex -57 24 238
vertex -12 28 207
vertex -57 28 238
endloop
endfacet
facet normal 0.57 0 0.82
outer loop
vertex -12 24 207
vertex -12 28 207
vertex -57 24 238
endloop
endfacet
facet normal 0.77 0 0.64
outer loop
vertex -12 24 207
vertex -7 28 201
vertex -12 28 207
endloop
endfacet
facet normal 0.77 0 0.64
outer loop
vertex -7 24 201
vertex -7 28 201
vertex -12 24 207
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -7 24 201
vertex -7 28 193
vertex -7 28 201
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -7 24 193
vertex -7 28 193
vertex -7 24 201
endloop
endfacet
facet normal 0.83 0 -0.55
outer loop
vertex -7 24 193
vertex -13 28 184
vertex -7 28 193
endloop
endfacet
facet normal 0.83 0 -0.55
outer loop
vertex -13 24 184
vertex -13 28 184
vertex -7 24 193
endloop
endfacet
facet normal 0.26 0 -0.96
outer loop
vertex -13 24 184
vertex -24 28 181
vertex -13 28 184
endloop
endfacet
facet normal 0.26 0 -0.96
outer loop
vertex -24 24 181
vertex -24 28 181
vertex -13 24 184
endloop
endfacet
facet normal -0.75 0 -0.66
outer loop
vertex -70 24 205
vertex -78 28 214
vertex -70 28 205
endloop
endfacet
facet normal -0.75 0 -0.66
outer loop
vertex -78 24 214
vertex -78 28 214
vertex -70 24 205
endloop
endfacet
facet normal -0.46 0 -0.89
outer loop
vertex -24 24 181
vertex -70 28 205
vertex -24 28 181
endloop
endfacet
facet normal -0.46 0 -0.89
outer loop
vertex -70 24 205
vertex -70 28 205
vertex -24 24 181
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -78 -28 214
vertex -70 -28 205
vertex -24 -28 181
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -78 -28 214
vertex -24 -28 181
vertex -13 -28 184
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -78 -28 214
vertex -13 -28 184
vertex -7 -28 193
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -78 -28 214
vertex -7 -28 193
vertex -7 -28 201
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -78 -28 214
vertex -7 -28 201
vertex -12 -28 207
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -78 -28 214
vertex -12 -28 207
vertex -57 -28 238
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -78 -28 214
vertex -57 -28 238
vertex -69 -28 236
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -78 -28 214
vertex -69 -28 236
vertex -78 -28 226
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -24 -24 181
vertex -70 -24 205
vertex -78 -24 214
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -13 -24 184
vertex -24 -24 181
vertex -78 -24 214
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -7 -24 193
vertex -13 -24 184
vertex -78 -24 214
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -7 -24 201
vertex -7 -24 193
vertex -78 -24 214
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -12 -24 207
vertex -7 -24 201
vertex -78 -24 214
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -57 -24 238
vertex -12 -24 207
vertex -78 -24 214
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -69 -24 236
vertex -57 -24 238
vertex -78 -24 214
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -78 -24 226
vertex -69 -24 236
vertex -78 -24 214
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -78 -28 214
vertex -78 -24 226
vertex -78 -24 214
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -78 -28 226
vertex -78 -24 226
vertex -78 -28 214
endloop
endfacet
facet normal -0.74 0 0.67
outer loop
vertex -78 -28 226
vertex -69 -24 236
vertex -78 -24 226
endloop
endfacet
facet normal -0.74 0 0.67
outer loop
vertex -69 -28 236
vertex -69 -24 236
vertex -78 -28 226
endloop
endfacet
facet normal -0.16 0 0.99
outer loop
vertex -69 -28 236
vertex -57 -24 238
vertex -69 -24 236
endloop
endfacet
facet normal -0.16 0 0.99
outer loop
vertex -57 -28 238
vertex -57 -24 238
vertex -69 -28 236
endloop
endfacet
facet normal 0.57 0 0.82
outer loop
vertex -57 -28 238
vertex -12 -24 207
vertex -57 -24 238
endloop
endfacet
facet normal 0.57 0 0.82
outer loop
vertex -12 -28 207
vertex -12 -24 207
vertex -57 -28 238
endloop
endfacet
facet normal 0.77 0 0.64
outer loop
vertex -12 -28 207
vertex -7 -24 201
vertex -12 -24 207
endloop
endfacet
facet normal 0.77 0 0.64
outer loop
vertex -7 -28 201
vertex -7 -24 201
vertex -12 -28 207
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -7 -28 201
vertex -7 -24 193
vertex -7 -24 201
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -7 -28 193
vertex -7 -24 193
vertex -7 -28 201
endloop
endfacet
facet normal 0.83 0 -0.55
outer loop
vertex -7 -28 193
vertex -13 -24 184
vertex -7 -24 193
endloop
endfacet
facet normal 0.83 0 -0.55
outer loop
vertex -13 -28 184
vertex -13 -24 184
vertex -7 -28 193
endloop
endfacet
facet normal 0.26 0 -0.96
outer loop
vertex -13 -28 184
vertex -24 -24 181
vertex -13 -24 184
endloop
endfacet
facet normal 0.26 0 -0.96
outer loop
vertex -24 -28 181
vertex -24 -24 181
vertex -13 -28 184
endloop
endfacet
facet normal -0.75 0 -0.66
outer loop
vertex -70 -28 205
vertex -78 -24 214
vertex -70 -24 205
endloop
endfacet
facet normal -0.75 0 -0.66
outer loop
vertex -78 -28 214
vertex -78 -24 214
vertex -70 -28 205
endloop
endfacet
facet normal -0.46 0 -0.89
outer loop
vertex -24 -28 181
vertex -70 -24 205
vertex -24 -24 181
endloop
endfacet
facet normal -0.46 0 -0.89
outer loop
vertex -70 -28 205
vertex -70 -24 205
vertex -24 -28 181
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -8 -28 203
vertex -27 -28 218
vertex -44 -28 191
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -8 -28 203
vertex -44 -28 191
vertex -25 -28 181
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -8 -28 203
vertex -25 -28 181
vertex -14 -28 183
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -8 -28 203
vertex -14 -28 183
vertex -9 -28 189
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -8 -28 203
vertex -9 -28 189
vertex -7 -28 196
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -44 28 191
vertex -27 28 218
vertex -8 28 203
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -25 28 181
vertex -44 28 191
vertex -8 28 203
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -14 28 183
vertex -25 28 181
vertex -8 28 203
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -9 28 189
vertex -14 28 183
vertex -8 28 203
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -7 28 196
vertex -9 28 189
vertex -8 28 203
endloop
endfacet
facet normal 0.99 0 0.14
outer loop
vertex -8 -28 203
vertex -7 28 196
vertex -8 28 203
endloop
endfacet
facet normal 0.99 0 0.14
outer loop
vertex -7 -28 196
vertex -7 28 196
vertex -8 -28 203
endloop
endfacet
facet normal 0.96 0 -0.27
outer loop
vertex -7 -28 196
vertex -9 28 189
vertex -7 28 196
endloop
endfacet
facet normal 0.96 0 -0.27
outer loop
vertex -9 -28 189
vertex -9 28 189
vertex -7 -28 196
endloop
endfacet
facet normal 0.77 0 -0.64
outer loop
vertex -9 -28 189
vertex -14 28 183
vertex -9 28 189
endloop
endfacet
facet normal 0.77 0 -0.64
outer loop
vertex -14 -28 183
vertex -14 28 183
vertex -9 -28 189
endloop
endfacet
facet normal 0.18 0 -0.98
outer loop
vertex -14 -28 183
vertex -25 28 181
vertex -14 28 183
endloop
endfacet
facet normal 0.18 0 -0.98
outer loop
vertex -25 -28 181
vertex -25 28 181
vertex -14 -28 183
endloop
endfacet
facet normal -0.47 0 -0.88
outer loop
vertex -25 -28 181
vertex -44 28 191
vertex -25 28 181
endloop
endfacet
facet normal -0.47 0 -0.88
outer loop
vertex -44 -28 191
vertex -44 28 191
vertex -25 -28 181
endloop
endfacet
facet normal 0.62 0 0.78
outer loop
vertex -27 -28 218
vertex -8 28 203
vertex -27 28 218
endloop
endfacet
facet normal 0.62 0 0.78
outer loop
vertex -8 -28 203
vertex -8 28 203
vertex -27 -28 218
endloop
endfacet
facet normal -0.85 0 0.53
outer loop
vertex -44 -28 191
vertex -27 28 218
vertex -44 28 191
endloop
endfacet
facet normal -0.85 0 0.53
outer loop
vertex -27 -28 218
vertex -27 28 218
vertex -44 -28 191
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 52 -30 143
vertex 58 -30 147
vertex 59 -30 154
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 52 -30 143
vertex 59 -30 154
vertex 55 -30 160
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 52 -30 143
vertex 55 -30 160
vertex 48 -30 161
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 52 -30 143
vertex 48 -30 161
vertex 42 -30 157
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 52 -30 143
vertex 42 -30 157
vertex 41 -30 150
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 52 -30 143
vertex 41 -30 150
vertex 45 -30 144
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 59 30 154
vertex 58 30 147
vertex 52 30 143
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 55 30 160
vertex 59 30 154
vertex 52 30 143
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 48 30 161
vertex 55 30 160
vertex 52 30 143
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 42 30 157
vertex 48 30 161
vertex 52 30 143
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 41 30 150
vertex 42 30 157
vertex 52 30 143
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 45 30 144
vertex 41 30 150
vertex 52 30 143
endloop
endfacet
facet normal -0.14 0 -0.99
outer loop
vertex 52 -30 143
vertex 45 30 144
vertex 52 30 143
endloop
endfacet
facet normal -0.14 0 -0.99
outer loop
vertex 45 -30 144
vertex 45 30 144
vertex 52 -30 143
endloop
endfacet
facet normal -0.83 0 -0.55
outer loop
vertex 45 -30 144
vertex 41 30 150
vertex 45 30 144
endloop
endfacet
facet normal -0.83 0 -0.55
outer loop
vertex 41 -30 150
vertex 41 30 150
vertex 45 -30 144
endloop
endfacet
facet normal -0.99 0 0.14
outer loop
vertex 41 -30 150
vertex 42 30 157
vertex 41 30 150
endloop
endfacet
facet normal -0.99 0 0.14
outer loop
vertex 42 -30 157
vertex 42 30 157
vertex 41 -30 150
endloop
endfacet
facet normal -0.55 0 0.83
outer loop
vertex 42 -30 157
vertex 48 30 161
vertex 42 30 157
endloop
endfacet
facet normal -0.55 0 0.83
outer loop
vertex 48 -30 161
vertex 48 30 161
vertex 42 -30 157
endloop
endfacet
facet normal 0.14 0 0.99
outer loop
vertex 48 -30 161
vertex 55 30 160
vertex 48 30 161
endloop
endfacet
facet normal 0.14 0 0.99
outer loop
vertex 55 -30 160
vertex 55 30 160
vertex 48 -30 161
endloop
endfacet
facet normal 0.83 0 0.55
outer loop
vertex 55 -30 160
vertex 59 30 154
vertex 55 30 160
endloop
endfacet
facet normal 0.83 0 0.55
outer loop
vertex 59 -30 154
vertex 59 30 154
vertex 55 -30 160
endloop
endfacet
facet normal 0.55 0 -0.83
outer loop
vertex 58 -30 147
vertex 52 30 143
vertex 58 30 147
endloop
endfacet
facet normal 0.55 0 -0.83
outer loop
vertex 52 -30 143
vertex 52 30 143
vertex 58 -30 147
endloop
endfacet
facet normal 0.99 0 -0.14
outer loop
vertex 59 -30 154
vertex 58 30 147
vertex 59 30 154
endloop
endfacet
facet normal 0.99 0 -0.14
outer loop
vertex 58 -30 147
vertex 58 30 147
vertex 59 -30 154
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35 24 156
vertex 35 24 147
vertex 41 24 139
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35 24 156
vertex 41 24 139
vertex 50 24 136
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35 24 156
vertex 50 24 136
vertex 80 24 147
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35 24 156
vertex 80 24 147
vertex 69 24 175
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35 24 156
vertex 69 24 175
vertex 40 24 164
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 41 28 139
vertex 35 28 147
vertex 35 28 156
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 50 28 136
vertex 41 28 139
vertex 35 28 156
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 80 28 147
vertex 50 28 136
vertex 35 28 156
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 69 28 175
vertex 80 28 147
vertex 35 28 156
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 40 28 164
vertex 69 28 175
vertex 35 28 156
endloop
endfacet
facet normal -0.8 0 -0.6
outer loop
vertex 41 24 139
vertex 35 28 147
vertex 41 28 139
endloop
endfacet
facet normal -0.8 0 -0.6
outer loop
vertex 35 24 147
vertex 35 28 147
vertex 41 24 139
endloop
endfacet
facet normal -0.32 0 -0.95
outer loop
vertex 50 24 136
vertex 41 28 139
vertex 50 28 136
endloop
endfacet
facet normal -0.32 0 -0.95
outer loop
vertex 41 24 139
vertex 41 28 139
vertex 50 24 136
endloop
endfacet
facet normal 0.34 0 -0.94
outer loop
vertex 80 24 147
vertex 50 28 136
vertex 80 28 147
endloop
endfacet
facet normal 0.34 0 -0.94
outer loop
vertex 50 24 136
vertex 50 28 136
vertex 80 24 147
endloop
endfacet
facet normal 0.93 0 0.37
outer loop
vertex 69 24 175
vertex 80 28 147
vertex 69 28 175
endloop
endfacet
facet normal 0.93 0 0.37
outer loop
vertex 80 24 147
vertex 80 28 147
vertex 69 24 175
endloop
endfacet
facet normal -0.35 0 0.93
outer loop
vertex 40 24 164
vertex 69 28 175
vertex 40 28 164
endloop
endfacet
facet normal -0.35 0 0.93
outer loop
vertex 69 24 175
vertex 69 28 175
vertex 40 24 164
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 35 24 147
vertex 35 28 156
vertex 35 28 147
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 35 24 156
vertex 35 28 156
vertex 35 24 147
endloop
endfacet
facet normal -0.85 0 0.53
outer loop
vertex 35 24 156
vertex 40 28 164
vertex 35 28 156
endloop
endfacet
facet normal -0.85 0 0.53
outer loop
vertex 40 24 164
vertex 40 28 164
vertex 35 24 156
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35 -28 156
vertex 35 -28 147
vertex 41 -28 139
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35 -28 156
vertex 41 -28 139
vertex 50 -28 136
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35 -28 156
vertex 50 -28 136
vertex 80 -28 147
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35 -28 156
vertex 80 -28 147
vertex 69 -28 175
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35 -28 156
vertex 69 -28 175
vertex 40 -28 164
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 41 -24 139
vertex 35 -24 147
vertex 35 -24 156
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 50 -24 136
vertex 41 -24 139
vertex 35 -24 156
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 80 -24 147
vertex 50 -24 136
vertex 35 -24 156
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 69 -24 175
vertex 80 -24 147
vertex 35 -24 156
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 40 -24 164
vertex 69 -24 175
vertex 35 -24 156
endloop
endfacet
facet normal -0.8 0 -0.6
outer loop
vertex 41 -28 139
vertex 35 -24 147
vertex 41 -24 139
endloop
endfacet
facet normal -0.8 0 -0.6
outer loop
vertex 35 -28 147
vertex 35 -24 147
vertex 41 -28 139
endloop
endfacet
facet normal -0.32 0 -0.95
outer loop
vertex 50 -28 136
vertex 41 -24 139
vertex 50 -24 136
endloop
endfacet
facet normal -0.32 0 -0.95
outer loop
vertex 41 -28 139
vertex 41 -24 139
vertex 50 -28 136
endloop
endfacet
facet normal 0.34 0 -0.94
outer loop
vertex 80 -28 147
vertex 50 -24 136
vertex 80 -24 147
endloop
endfacet
facet normal 0.34 0 -0.94
outer loop
vertex 50 -28 136
vertex 50 -24 136
vertex 80 -28 147
endloop
endfacet
facet normal 0.93 0 0.37
outer loop
vertex 69 -28 175
vertex 80 -24 147
vertex 69 -24 175
endloop
endfacet
facet normal 0.93 0 0.37
outer loop
vertex 80 -28 147
vertex 80 -24 147
vertex 69 -28 175
endloop
endfacet
facet normal -0.35 0 0.93
outer loop
vertex 40 -28 164
vertex 69 -24 175
vertex 40 -24 164
endloop
endfacet
facet normal -0.35 0 0.93
outer loop
vertex 69 -28 175
vertex 69 -24 175
vertex 40 -28 164
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 35 -28 147
vertex 35 -24 156
vertex 35 -24 147
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 35 -28 156
vertex 35 -24 156
vertex 35 -28 147
endloop
endfacet
facet normal -0.85 0 0.53
outer loop
vertex 35 -28 156
vertex 40 -24 164
vertex 35 -24 156
endloop
endfacet
facet normal -0.85 0 0.53
outer loop
vertex 40 -28 164
vertex 40 -24 164
vertex 35 -28 156
endloop
endfacet
facet normal 0.89 0 0.45
outer loop
vertex 111 -60 74
vertex 113 -54 70
vertex 113 54 70
endloop
endfacet
facet normal 0.94 -0.0047 0.34
outer loop
vertex 101 -59 102
vertex 111 -60 74
vertex 113 54 70
endloop
endfacet
facet normal 0.91 0.021 0.41
outer loop
vertex 100 -55 104
vertex 101 -59 102
vertex 113 54 70
endloop
endfacet
facet normal 0.93 0 0.36
outer loop
vertex 100 -30 104
vertex 100 -55 104
vertex 113 54 70
endloop
endfacet
facet normal 0.94 -0.01 0.34
outer loop
vertex 74 -30 177
vertex 100 -30 104
vertex 113 54 70
endloop
endfacet
facet normal 0.97 -0.032 0.23
outer loop
vertex 72 -55 182
vertex 73 -53 178
vertex 74 -30 177
endloop
endfacet
facet normal 0.94 -0.0088 0.33
outer loop
vertex 66 -54 199
vertex 72 -55 182
vertex 74 -30 177
endloop
endfacet
facet normal 0.92 0.041 0.38
outer loop
vertex 65 -50 201
vertex 66 -54 199
vertex 74 -30 177
endloop
endfacet
facet normal 0.94 0 0.35
outer loop
vertex 65 -30 201
vertex 65 -50 201
vertex 74 -30 177
endloop
endfacet
facet normal 0.93 -0.12 0.35
outer loop
vertex 64 -26 205
vertex 65 -30 201
vertex 74 -30 177
endloop
endfacet
facet normal 0.94 0 0.34
outer loop
vertex 64 26 205
vertex 64 -26 205
vertex 74 -30 177
endloop
endfacet
facet normal 0.96 0.034 0.27
outer loop
vertex 65 30 201
vertex 64 26 205
vertex 74 -30 177
endloop
endfacet
facet normal 0.92 -0.022 0.4
outer loop
vertex 66 53 200
vertex 65 30 201
vertex 74 -30 177
endloop
endfacet
facet normal 0.97 0.023 0.25
outer loop
vertex 67 55 196
vertex 66 53 200
vertex 74 -30 177
endloop
endfacet
facet normal 0.94 0.0034 0.33
outer loop
vertex 73 53 179
vertex 67 55 196
vertex 74 -30 177
endloop
endfacet
facet normal 0.89 0 0.45
outer loop
vertex 74 30 177
vertex 73 53 179
vertex 74 -30 177
endloop
endfacet
facet normal 0.94 0 0.34
outer loop
vertex 100 30 104
vertex 74 30 177
vertex 74 -30 177
endloop
endfacet
facet normal 0.89 0 0.45
outer loop
vertex 101 59 102
vertex 100 55 104
vertex 100 30 104
endloop
endfacet
facet normal 0.94 -0.0086 0.34
outer loop
vertex 112 59 72
vertex 101 59 102
vertex 100 30 104
endloop
endfacet
facet normal 0.93 0.034 0.38
outer loop
vertex 113 54 70
vertex 112 59 72
vertex 100 30 104
endloop
endfacet
facet normal 0.86 0.19 0.47
outer loop
vertex 74 -30 177
vertex 113 54 70
vertex 100 30 104
endloop
endfacet
facet normal -0.98 0 -0.2
outer loop
vertex 108 54 68
vertex 108 -54 68
vertex 107 -60 73
endloop
endfacet
facet normal -0.94 -0.007 -0.35
outer loop
vertex 108 54 68
vertex 107 -60 73
vertex 97 -59 100
endloop
endfacet
facet normal -0.95 0.002 -0.32
outer loop
vertex 108 54 68
vertex 97 -59 100
vertex 96 -55 103
endloop
endfacet
facet normal -0.95 0 -0.32
outer loop
vertex 108 54 68
vertex 96 -55 103
vertex 96 -30 103
endloop
endfacet
facet normal -0.94 -0.013 -0.35
outer loop
vertex 108 54 68
vertex 96 -30 103
vertex 69 -30 175
endloop
endfacet
facet normal -0.89 -0.04 -0.46
outer loop
vertex 69 -30 175
vertex 69 -53 177
vertex 67 -55 181
endloop
endfacet
facet normal -0.94 -0.0092 -0.35
outer loop
vertex 69 -30 175
vertex 67 -55 181
vertex 61 -54 197
endloop
endfacet
facet normal -0.92 -0.041 -0.38
outer loop
vertex 69 -30 175
vertex 61 -54 197
vertex 60 -50 199
endloop
endfacet
facet normal -0.94 0 -0.35
outer loop
vertex 69 -30 175
vertex 60 -50 199
vertex 60 -30 199
endloop
endfacet
facet normal -0.93 0.12 -0.35
outer loop
vertex 69 -30 175
vertex 60 -30 199
vertex 59 -26 203
endloop
endfacet
facet normal -0.94 0 -0.34
outer loop
vertex 69 -30 175
vertex 59 -26 203
vertex 59 26 203
endloop
endfacet
facet normal -0.96 -0.034 -0.27
outer loop
vertex 69 -30 175
vertex 59 26 203
vertex 60 30 199
endloop
endfacet
facet normal -0.92 0.022 -0.4
outer loop
vertex 69 -30 175
vertex 60 30 199
vertex 61 53 198
endloop
endfacet
facet normal -0.97 -0.023 -0.25
outer loop
vertex 69 -30 175
vertex 61 53 198
vertex 62 55 194
endloop
endfacet
facet normal -0.92 0.0092 -0.38
outer loop
vertex 69 -30 175
vertex 62 55 194
vertex 69 53 177
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 69 -30 175
vertex 69 53 177
vertex 69 30 175
endloop
endfacet
facet normal -0.94 0 -0.35
outer loop
vertex 69 -30 175
vertex 69 30 175
vertex 96 30 103
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 96 30 103
vertex 96 55 103
vertex 96 59 101
endloop
endfacet
facet normal -0.93 -0.025 -0.36
outer loop
vertex 96 30 103
vertex 96 59 101
vertex 108 59 70
endloop
endfacet
facet normal -0.96 0.1 -0.26
outer loop
vertex 96 30 103
vertex 108 59 70
vertex 108 54 68
endloop
endfacet
facet normal -0.96 0.21 -0.19
outer loop
vertex 96 30 103
vertex 108 54 68
vertex 69 -30 175
endloop
endfacet
facet normal 0.18 -0.65 -0.74
outer loop
vertex 107 -60 73
vertex 108 -54 68
vertex 111 -60 74
endloop
endfacet
facet normal 0.3 -0.6 -0.75
outer loop
vertex 111 -60 74
vertex 108 -54 68
vertex 113 -54 70
endloop
endfacet
facet normal -0.016 -1 0.031
outer loop
vertex 97 -59 100
vertex 107 -60 73
vertex 101 -59 102
endloop
endfacet
facet normal -0.0082 -1 0.033
outer loop
vertex 101 -59 102
vertex 107 -60 73
vertex 111 -60 74
endloop
endfacet
facet normal -0.19 -0.62 0.76
outer loop
vertex 96 -55 103
vertex 97 -59 100
vertex 100 -55 104
endloop
endfacet
facet normal -0.39 -0.49 0.78
outer loop
vertex 100 -55 104
vertex 97 -59 100
vertex 101 -59 102
endloop
endfacet
facet normal -0.24 0 0.97
outer loop
vertex 96 -30 103
vertex 96 -55 103
vertex 100 -30 104
endloop
endfacet
facet normal -0.24 0 0.97
outer loop
vertex 100 -30 104
vertex 96 -55 103
vertex 100 -55 104
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 69 -30 175
vertex 96 -30 103
vertex 74 -30 177
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 74 -30 177
vertex 96 -30 103
vertex 100 -30 104
endloop
endfacet
facet normal 0.24 -0.084 -0.97
outer loop
vertex 69 -53 177
vertex 69 -30 175
vertex 73 -53 178
endloop
endfacet
facet normal 0.37 -0.056 -0.93
outer loop
vertex 73 -53 178
vertex 69 -30 175
vertex 74 -30 177
endloop
endfacet
facet normal 0.082 -0.91 -0.41
outer loop
vertex 67 -55 181
vertex 69 -53 177
vertex 72 -55 182
endloop
endfacet
facet normal 0.11 -0.9 -0.42
outer loop
vertex 72 -55 182
vertex 69 -53 177
vertex 73 -53 178
endloop
endfacet
facet normal -0.022 -1 0.054
outer loop
vertex 61 -54 197
vertex 67 -55 181
vertex 66 -54 199
endloop
endfacet
facet normal -0.011 -1 0.055
outer loop
vertex 66 -54 199
vertex 67 -55 181
vertex 72 -55 182
endloop
endfacet
facet normal -0.32 -0.49 0.81
outer loop
vertex 60 -50 199
vertex 61 -54 197
vertex 65 -50 201
endloop
endfacet
facet normal -0.32 -0.49 0.81
outer loop
vertex 65 -50 201
vertex 61 -54 197
vertex 66 -54 199
endloop
endfacet
facet normal -0.37 0 0.93
outer loop
vertex 60 -30 199
vertex 60 -50 199
vertex 65 -30 201
endloop
endfacet
facet normal -0.37 0 0.93
outer loop
vertex 65 -30 201
vertex 60 -50 199
vertex 65 -50 201
endloop
endfacet
facet normal -0.26 -0.71 0.65
outer loop
vertex 59 -26 203
vertex 60 -30 199
vertex 64 -26 205
endloop
endfacet
facet normal -0.26 -0.71 0.65
outer loop
vertex 64 -26 205
vertex 60 -30 199
vertex 65 -30 201
endloop
endfacet
facet normal -0.37 0 0.93
outer loop
vertex 59 26 203
vertex 59 -26 203
vertex 64 26 205
endloop
endfacet
facet normal -0.37 0 0.93
outer loop
vertex 64 26 205
vertex 59 -26 203
vertex 64 -26 205
endloop
endfacet
facet normal -0.26 0.71 0.65
outer loop
vertex 60 30 199
vertex 59 26 203
vertex 65 30 201
endloop
endfacet
facet normal -0.26 0.71 0.65
outer loop
vertex 65 30 201
vertex 59 26 203
vertex 64 26 205
endloop
endfacet
facet normal -0.37 0.056 0.93
outer loop
vertex 61 53 198
vertex 60 30 199
vertex 66 53 200
endloop
endfacet
facet normal -0.37 0.056 0.93
outer loop
vertex 66 53 200
vertex 60 30 199
vertex 65 30 201
endloop
endfacet
facet normal -0.16 0.9 0.41
outer loop
vertex 62 55 194
vertex 61 53 198
vertex 67 55 196
endloop
endfacet
facet normal -0.16 0.9 0.41
outer loop
vertex 67 55 196
vertex 61 53 198
vertex 66 53 200
endloop
endfacet
facet normal 0.048 0.99 -0.097
outer loop
vertex 69 53 177
vertex 62 55 194
vertex 73 53 179
endloop
endfacet
facet normal 0.041 0.99 -0.1
outer loop
vertex 73 53 179
vertex 62 55 194
vertex 67 55 196
endloop
endfacet
facet normal 0.37 0.08 -0.93
outer loop
vertex 69 30 175
vertex 69 53 177
vertex 74 30 177
endloop
endfacet
facet normal 0.45 0.097 -0.89
outer loop
vertex 74 30 177
vertex 69 53 177
vertex 73 53 179
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 96 30 103
vertex 69 30 175
vertex 100 30 104
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 100 30 104
vertex 69 30 175
vertex 74 30 177
endloop
endfacet
facet normal -0.24 0 0.97
outer loop
vertex 96 55 103
vertex 96 30 103
vertex 100 55 104
endloop
endfacet
facet normal -0.24 0 0.97
outer loop
vertex 100 55 104
vertex 96 30 103
vertex 100 30 104
endloop
endfacet
facet normal -0.18 0.44 0.88
outer loop
vertex 96 59 101
vertex 96 55 103
vertex 101 59 102
endloop
endfacet
facet normal -0.21 0.48 0.85
outer loop
vertex 101 59 102
vertex 96 55 103
vertex 100 55 104
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 108 59 70
vertex 96 59 101
vertex 112 59 72
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 112 59 72
vertex 96 59 101
vertex 101 59 102
endloop
endfacet
facet normal 0.37 0 -0.93
outer loop
vertex 108 -54 68
vertex 108 54 68
vertex 113 -54 70
endloop
endfacet
facet normal 0.37 0 -0.93
outer loop
vertex 113 -54 70
vertex 108 54 68
vertex 113 54 70
endloop
endfacet
facet normal 0.35 0.35 -0.87
outer loop
vertex 108 54 68
vertex 108 59 70
vertex 113 54 70
endloop
endfacet
facet normal 0.41 0.41 -0.82
outer loop
vertex 113 54 70
vertex 108 59 70
vertex 112 59 72
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 77 -26 97
vertex 85 -26 73
vertex 93 -26 66
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 77 -26 97
vertex 93 -26 66
vertex 109 -26 69
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 77 -26 97
vertex 109 -26 69
vertex 90 -26 122
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 77 -26 97
vertex 90 -26 122
vertex 87 -26 121
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 93 26 66
vertex 85 26 73
vertex 77 26 97
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 109 26 69
vertex 93 26 66
vertex 77 26 97
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 90 26 122
vertex 109 26 69
vertex 77 26 97
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 87 26 121
vertex 90 26 122
vertex 77 26 97
endloop
endfacet
facet normal -0.66 0 -0.75
outer loop
vertex 93 -26 66
vertex 85 26 73
vertex 93 26 66
endloop
endfacet
facet normal -0.66 0 -0.75
outer loop
vertex 85 -26 73
vertex 85 26 73
vertex 93 -26 66
endloop
endfacet
facet normal 0.18 0 -0.98
outer loop
vertex 109 -26 69
vertex 93 26 66
vertex 109 26 69
endloop
endfacet
facet normal 0.18 0 -0.98
outer loop
vertex 93 -26 66
vertex 93 26 66
vertex 109 -26 69
endloop
endfacet
facet normal 0.94 0 0.34
outer loop
vertex 90 -26 122
vertex 109 26 69
vertex 90 26 122
endloop
endfacet
facet normal 0.94 0 0.34
outer loop
vertex 109 -26 69
vertex 109 26 69
vertex 90 -26 122
endloop
endfacet
facet normal -0.32 0 0.95
outer loop
vertex 87 -26 121
vertex 90 26 122
vertex 87 26 121
endloop
endfacet
facet normal -0.32 0 0.95
outer loop
vertex 90 -26 122
vertex 90 26 122
vertex 87 -26 121
endloop
endfacet
facet normal -0.95 0 -0.32
outer loop
vertex 85 -26 73
vertex 77 26 97
vertex 85 26 73
endloop
endfacet
facet normal -0.95 0 -0.32
outer loop
vertex 77 -26 97
vertex 77 26 97
vertex 85 -26 73
endloop
endfacet
facet normal -0.92 0 0.38
outer loop
vertex 77 -26 97
vertex 87 26 121
vertex 77 26 97
endloop
endfacet
facet normal -0.92 0 0.38
outer loop
vertex 87 -26 121
vertex 87 26 121
vertex 77 -26 97
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 130 -60 80
vertex 107 -60 72
vertex 108 -60 68
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 130 -60 80
vertex 108 -60 68
vertex 136 -60 78
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 130 -60 80
vertex 136 -60 78
vertex 132 -60 86
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 130 -60 80
vertex 132 -60 86
vertex 129 -60 85
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 108 -20 68
vertex 107 -20 72
vertex 130 -20 80
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 136 -20 78
vertex 108 -20 68
vertex 130 -20 80
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 132 -20 86
vertex 136 -20 78
vertex 130 -20 80
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 129 -20 85
vertex 132 -20 86
vertex 130 -20 80
endloop
endfacet
facet normal -0.97 0 -0.24
outer loop
vertex 108 -60 68
vertex 107 -20 72
vertex 108 -20 68
endloop
endfacet
facet normal -0.97 0 -0.24
outer loop
vertex 107 -60 72
vertex 107 -20 72
vertex 108 -60 68
endloop
endfacet
facet normal 0.34 0 -0.94
outer loop
vertex 136 -60 78
vertex 108 -20 68
vertex 136 -20 78
endloop
endfacet
facet normal 0.34 0 -0.94
outer loop
vertex 108 -60 68
vertex 108 -20 68
vertex 136 -60 78
endloop
endfacet
facet normal 0.89 0 0.45
outer loop
vertex 132 -60 86
vertex 136 -20 78
vertex 132 -20 86
endloop
endfacet
facet normal 0.89 0 0.45
outer loop
vertex 136 -60 78
vertex 136 -20 78
vertex 132 -60 86
endloop
endfacet
facet normal -0.32 0 0.95
outer loop
vertex 129 -60 85
vertex 132 -20 86
vertex 129 -20 85
endloop
endfacet
facet normal -0.32 0 0.95
outer loop
vertex 132 -60 86
vertex 132 -20 86
vertex 129 -60 85
endloop
endfacet
facet normal -0.33 0 0.94
outer loop
vertex 107 -60 72
vertex 130 -20 80
vertex 107 -20 72
endloop
endfacet
facet normal -0.33 0 0.94
outer loop
vertex 130 -60 80
vertex 130 -20 80
vertex 107 -60 72
endloop
endfacet
facet normal -0.98 0 -0.2
outer loop
vertex 130 -60 80
vertex 129 -20 85
vertex 130 -20 80
endloop
endfacet
facet normal -0.98 0 -0.2
outer loop
vertex 129 -60 85
vertex 129 -20 85
vertex 130 -60 80
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 8 -28 346
vertex 11 -28 339
vertex 19 -28 342
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 8 -28 346
vertex 19 -28 342
vertex 38 -28 339
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 8 -28 346
vertex 38 -28 339
vertex 41 -28 345
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 8 -28 346
vertex 41 -28 345
vertex 37 -28 357
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 19 -14 342
vertex 11 -14 339
vertex 8 -14 346
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 38 -14 339
vertex 19 -14 342
vertex 8 -14 346
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 41 -14 345
vertex 38 -14 339
vertex 8 -14 346
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 37 -14 357
vertex 41 -14 345
vertex 8 -14 346
endloop
endfacet
facet normal 0.35 0 -0.94
outer loop
vertex 19 -28 342
vertex 11 -14 339
vertex 19 -14 342
endloop
endfacet
facet normal 0.35 0 -0.94
outer loop
vertex 11 -28 339
vertex 11 -14 339
vertex 19 -28 342
endloop
endfacet
facet normal -0.16 0 -0.99
outer loop
vertex 38 -28 339
vertex 19 -14 342
vertex 38 -14 339
endloop
endfacet
facet normal -0.16 0 -0.99
outer loop
vertex 19 -28 342
vertex 19 -14 342
vertex 38 -28 339
endloop
endfacet
facet normal 0.89 0 -0.45
outer loop
vertex 41 -28 345
vertex 38 -14 339
vertex 41 -14 345
endloop
endfacet
facet normal 0.89 0 -0.45
outer loop
vertex 38 -28 339
vertex 38 -14 339
vertex 41 -28 345
endloop
endfacet
facet normal 0.95 0 0.32
outer loop
vertex 37 -28 357
vertex 41 -14 345
vertex 37 -14 357
endloop
endfacet
facet normal 0.95 0 0.32
outer loop
vertex 41 -28 345
vertex 41 -14 345
vertex 37 -28 357
endloop
endfacet
facet normal -0.92 0 -0.39
outer loop
vertex 11 -28 339
vertex 8 -14 346
vertex 11 -14 339
endloop
endfacet
facet normal -0.92 0 -0.39
outer loop
vertex 8 -28 346
vertex 8 -14 346
vertex 11 -28 339
endloop
endfacet
facet normal -0.35 0 0.93
outer loop
vertex 8 -28 346
vertex 37 -14 357
vertex 8 -14 346
endloop
endfacet
facet normal -0.35 0 0.93
outer loop
vertex 37 -28 357
vertex 37 -14 357
vertex 8 -28 346
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 130 20 80
vertex 107 20 72
vertex 108 20 68
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 130 20 80
vertex 108 20 68
vertex 136 20 78
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 130 20 80
vertex 136 20 78
vertex 132 20 86
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 130 20 80
vertex 132 20 86
vertex 129 20 85
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 108 60 68
vertex 107 60 72
vertex 130 60 80
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 136 60 78
vertex 108 60 68
vertex 130 60 80
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 132 60 86
vertex 136 60 78
vertex 130 60 80
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 129 60 85
vertex 132 60 86
vertex 130 60 80
endloop
endfacet
facet normal -0.97 0 -0.24
outer loop
vertex 108 20 68
vertex 107 60 72
vertex 108 60 68
endloop
endfacet
facet normal -0.97 0 -0.24
outer loop
vertex 107 20 72
vertex 107 60 72
vertex 108 20 68
endloop
endfacet
facet normal 0.34 0 -0.94
outer loop
vertex 136 20 78
vertex 108 60 68
vertex 136 60 78
endloop
endfacet
facet normal 0.34 0 -0.94
outer loop
vertex 108 20 68
vertex 108 60 68
vertex 136 20 78
endloop
endfacet
facet normal 0.89 0 0.45
outer loop
vertex 132 20 86
vertex 136 60 78
vertex 132 60 86
endloop
endfacet
facet normal 0.89 0 0.45
outer loop
vertex 136 20 78
vertex 136 60 78
vertex 132 20 86
endloop
endfacet
facet normal -0.32 0 0.95
outer loop
vertex 129 20 85
vertex 132 60 86
vertex 129 60 85
endloop
endfacet
facet normal -0.32 0 0.95
outer loop
vertex 132 20 86
vertex 132 60 86
vertex 129 20 85
endloop
endfacet
facet normal -0.33 0 0.94
outer loop
vertex 107 20 72
vertex 130 60 80
vertex 107 60 72
endloop
endfacet
facet normal -0.33 0 0.94
outer loop
vertex 130 20 80
vertex 130 60 80
vertex 107 20 72
endloop
endfacet
facet normal -0.98 0 -0.2
outer loop
vertex 130 20 80
vertex 129 60 85
vertex 130 60 80
endloop
endfacet
facet normal -0.98 0 -0.2
outer loop
vertex 129 20 85
vertex 129 60 85
vertex 130 20 80
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 8 14 346
vertex 11 14 339
vertex 19 14 342
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 8 14 346
vertex 19 14 342
vertex 38 14 339
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 8 14 346
vertex 38 14 339
vertex 41 14 345
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 8 14 346
vertex 41 14 345
vertex 37 14 357
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 19 28 342
vertex 11 28 339
vertex 8 28 346
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 38 28 339
vertex 19 28 342
vertex 8 28 346
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 41 28 345
vertex 38 28 339
vertex 8 28 346
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 37 28 357
vertex 41 28 345
vertex 8 28 346
endloop
endfacet
facet normal 0.35 0 -0.94
outer loop
vertex 19 14 342
vertex 11 28 339
vertex 19 28 342
endloop
endfacet
facet normal 0.35 0 -0.94
outer loop
vertex 11 14 339
vertex 11 28 339
vertex 19 14 342
endloop
endfacet
facet normal -0.16 0 -0.99
outer loop
vertex 38 14 339
vertex 19 28 342
vertex 38 28 339
endloop
endfacet
facet normal -0.16 0 -0.99
outer loop
vertex 19 14 342
vertex 19 28 342
vertex 38 14 339
endloop
endfacet
facet normal 0.89 0 -0.45
outer loop
vertex 41 14 345
vertex 38 28 339
vertex 41 28 345
endloop
endfacet
facet normal 0.89 0 -0.45
outer loop
vertex 38 14 339
vertex 38 28 339
vertex 41 14 345
endloop
endfacet
facet normal 0.95 0 0.32
outer loop
vertex 37 14 357
vertex 41 28 345
vertex 37 28 357
endloop
endfacet
facet normal 0.95 0 0.32
outer loop
vertex 41 14 345
vertex 41 28 345
vertex 37 14 357
endloop
endfacet
facet normal -0.92 0 -0.39
outer loop
vertex 11 14 339
vertex 8 28 346
vertex 11 28 339
endloop
endfacet
facet normal -0.92 0 -0.39
outer loop
vertex 8 14 346
vertex 8 28 346
vertex 11 14 339
endloop
endfacet
facet normal -0.35 0 0.93
outer loop
vertex 8 14 346
vertex 37 28 357
vertex 8 28 346
endloop
endfacet
facet normal -0.35 0 0.93
outer loop
vertex 37 14 357
vertex 37 28 357
vertex 8 14 346
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 37 -28 357
vertex 8 -28 346
vertex 10 -28 341
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 37 -28 357
vertex 10 -28 341
vertex 39 -28 351
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 10 28 341
vertex 8 28 346
vertex 37 28 357
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 39 28 351
vertex 10 28 341
vertex 37 28 357
endloop
endfacet
facet normal 0.95 0 0.32
outer loop
vertex 37 -28 357
vertex 39 28 351
vertex 37 28 357
endloop
endfacet
facet normal 0.95 0 0.32
outer loop
vertex 39 -28 351
vertex 39 28 351
vertex 37 -28 357
endloop
endfacet
facet normal 0.33 0 -0.95
outer loop
vertex 39 -28 351
vertex 10 28 341
vertex 39 28 351
endloop
endfacet
facet normal 0.33 0 -0.95
outer loop
vertex 10 -28 341
vertex 10 28 341
vertex 39 -28 351
endloop
endfacet
facet normal -0.35 0 0.93
outer loop
vertex 8 -28 346
vertex 37 28 357
vertex 8 28 346
endloop
endfacet
facet normal -0.35 0 0.93
outer loop
vertex 37 -28 357
vertex 37 28 357
vertex 8 -28 346
endloop
endfacet
facet normal -0.93 0 -0.37
outer loop
vertex 10 -28 341
vertex 8 28 346
vertex 10 28 341
endloop
endfacet
facet normal -0.93 0 -0.37
outer loop
vertex 8 -28 346
vertex 8 28 346
vertex 10 -28 341
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 25 -11 309
vertex 22 -11 307
vertex 60 -11 202
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 25 -11 309
vertex 60 -11 202
vertex 64 -11 204
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 60 11 202
vertex 22 11 307
vertex 25 11 309
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 64 11 204
vertex 60 11 202
vertex 25 11 309
endloop
endfacet
facet normal 0.94 0 0.35
outer loop
vertex 25 -11 309
vertex 64 11 204
vertex 25 11 309
endloop
endfacet
facet normal 0.94 0 0.35
outer loop
vertex 64 -11 204
vertex 64 11 204
vertex 25 -11 309
endloop
endfacet
facet normal 0.45 0 -0.89
outer loop
vertex 64 -11 204
vertex 60 11 202
vertex 64 11 204
endloop
endfacet
facet normal 0.45 0 -0.89
outer loop
vertex 60 -11 202
vertex 60 11 202
vertex 64 -11 204
endloop
endfacet
facet normal -0.55 0 0.83
outer loop
vertex 22 -11 307
vertex 25 11 309
vertex 22 11 307
endloop
endfacet
facet normal -0.55 0 0.83
outer loop
vertex 25 -11 309
vertex 25 11 309
vertex 22 -11 307
endloop
endfacet
facet normal -0.94 0 -0.34
outer loop
vertex 60 -11 202
vertex 22 11 307
vertex 60 11 202
endloop
endfacet
facet normal -0.94 0 -0.34
outer loop
vertex 22 -11 307
vertex 22 11 307
vertex 60 -11 202
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 10 -7 347
vertex 8 -7 347
vertex 23 -7 307
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 10 -7 347
vertex 23 -7 307
vertex 25 -7 307
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 23 7 307
vertex 8 7 347
vertex 10 7 347
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 25 7 307
vertex 23 7 307
vertex 10 7 347
endloop
endfacet
facet normal 0.94 0 0.35
outer loop
vertex 10 -7 347
vertex 25 7 307
vertex 10 7 347
endloop
endfacet
facet normal 0.94 0 0.35
outer loop
vertex 25 -7 307
vertex 25 7 307
vertex 10 -7 347
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 25 -7 307
vertex 23 7 307
vertex 25 7 307
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 23 -7 307
vertex 23 7 307
vertex 25 -7 307
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 8 -7 347
vertex 10 7 347
vertex 8 7 347
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 -7 347
vertex 10 7 347
vertex 8 -7 347
endloop
endfacet
facet normal -0.94 0 -0.35
outer loop
vertex 23 -7 307
vertex 8 7 347
vertex 23 7 307
endloop
endfacet
facet normal -0.94 0 -0.35
outer loop
vertex 8 -7 347
vertex 8 7 347
vertex 23 -7 307
endloop
endfacet
facet normal 0.97 0 0.24
outer loop
vertex 122 -92 77
vertex 122 90 77
vertex 121 102 81
endloop
endfacet
facet normal 0.9 -0.0043 0.44
outer loop
vertex 121 -99 79
vertex 122 -92 77
vertex 121 102 81
endloop
endfacet
facet normal 0.93 -0.0037 0.37
outer loop
vertex 119 -105 84
vertex 121 -99 79
vertex 121 102 81
endloop
endfacet
facet normal 0.95 -0.0046 0.32
outer loop
vertex 116 -107 93
vertex 119 -105 84
vertex 121 102 81
endloop
endfacet
facet normal 0.94 -0.0029 0.34
outer loop
vertex 32 -107 325
vertex 116 -107 93
vertex 121 102 81
endloop
endfacet
facet normal 0.94 0.0087 0.35
outer loop
vertex 29 -105 333
vertex 32 -107 325
vertex 121 102 81
endloop
endfacet
facet normal 0.93 0.018 0.36
outer loop
vertex 27 -100 338
vertex 29 -105 333
vertex 121 102 81
endloop
endfacet
facet normal 0.94 -0.0074 0.34
outer loop
vertex 26 -90 341
vertex 27 -100 338
vertex 121 102 81
endloop
endfacet
facet normal 0.94 0 0.34
outer loop
vertex 26 90 341
vertex 26 -90 341
vertex 121 102 81
endloop
endfacet
facet normal 0.94 -0.032 0.34
outer loop
vertex 27 98 339
vertex 26 90 341
vertex 121 102 81
endloop
endfacet
facet normal 0.94 -0.024 0.34
outer loop
vertex 29 105 334
vertex 27 98 339
vertex 121 102 81
endloop
endfacet
facet normal 0.93 0.12 0.34
outer loop
vertex 32 107 325
vertex 29 105 334
vertex 121 102 81
endloop
endfacet
facet normal 0.94 -0.0024 0.34
outer loop
vertex 117 107 92
vertex 32 107 325
vertex 121 102 81
endloop
endfacet
facet normal -0.97 0 -0.24
outer loop
vertex 115 102 79
vertex 116 90 75
vertex 116 -92 75
endloop
endfacet
facet normal -1 -0.0048 -0.017
outer loop
vertex 115 102 79
vertex 116 -92 75
vertex 116 -99 77
endloop
endfacet
facet normal -0.93 -0.00091 -0.37
outer loop
vertex 115 102 79
vertex 116 -99 77
vertex 114 -105 82
endloop
endfacet
facet normal -0.95 0 -0.32
outer loop
vertex 115 102 79
vertex 114 -105 82
vertex 111 -107 91
endloop
endfacet
facet normal -0.94 -0.0018 -0.34
outer loop
vertex 115 102 79
vertex 111 -107 91
vertex 26 -107 323
endloop
endfacet
facet normal -0.94 -0.0087 -0.35
outer loop
vertex 115 102 79
vertex 26 -107 323
vertex 23 -105 331
endloop
endfacet
facet normal -0.93 -0.018 -0.36
outer loop
vertex 115 102 79
vertex 23 -105 331
vertex 21 -100 336
endloop
endfacet
facet normal -0.94 0.0074 -0.34
outer loop
vertex 115 102 79
vertex 21 -100 336
vertex 20 -90 339
endloop
endfacet
facet normal -0.94 0 -0.34
outer loop
vertex 115 102 79
vertex 20 -90 339
vertex 20 90 339
endloop
endfacet
facet normal -0.94 0.032 -0.34
outer loop
vertex 115 102 79
vertex 20 90 339
vertex 21 98 337
endloop
endfacet
facet normal -0.94 0.024 -0.34
outer loop
vertex 115 102 79
vertex 21 98 337
vertex 23 105 332
endloop
endfacet
facet normal -0.93 -0.12 -0.34
outer loop
vertex 115 102 79
vertex 23 105 332
vertex 26 107 323
endloop
endfacet
facet normal -0.94 0.0024 -0.34
outer loop
vertex 115 102 79
vertex 26 107 323
vertex 111 107 90
endloop
endfacet
facet normal 0.32 0 -0.95
outer loop
vertex 116 -92 75
vertex 116 90 75
vertex 122 -92 77
endloop
endfacet
facet normal 0.32 0 -0.95
outer loop
vertex 122 -92 77
vertex 116 90 75
vertex 122 90 77
endloop
endfacet
facet normal 0.36 -0.26 -0.9
outer loop
vertex 116 -99 77
vertex 116 -92 75
vertex 121 -99 79
endloop
endfacet
facet normal 0.3 -0.3 -0.9
outer loop
vertex 121 -99 79
vertex 116 -92 75
vertex 122 -92 77
endloop
endfacet
facet normal 0.28 -0.67 -0.69
outer loop
vertex 114 -105 82
vertex 116 -99 77
vertex 119 -105 84
endloop
endfacet
facet normal 0.28 -0.67 -0.69
outer loop
vertex 119 -105 84
vertex 116 -99 77
vertex 121 -99 79
endloop
endfacet
facet normal 0.077 -0.98 -0.19
outer loop
vertex 111 -107 91
vertex 114 -105 82
vertex 116 -107 93
endloop
endfacet
facet normal 0.077 -0.98 -0.19
outer loop
vertex 116 -107 93
vertex 114 -105 82
vertex 119 -105 84
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 26 -107 323
vertex 111 -107 91
vertex 32 -107 325
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 32 -107 325
vertex 111 -107 91
vertex 116 -107 93
endloop
endfacet
facet normal -0.072 -0.97 0.22
outer loop
vertex 23 -105 331
vertex 26 -107 323
vertex 29 -105 333
endloop
endfacet
facet normal -0.072 -0.97 0.22
outer loop
vertex 29 -105 333
vertex 26 -107 323
vertex 32 -107 325
endloop
endfacet
facet normal -0.22 -0.73 0.65
outer loop
vertex 21 -100 336
vertex 23 -105 331
vertex 27 -100 338
endloop
endfacet
facet normal -0.22 -0.73 0.65
outer loop
vertex 27 -100 338
vertex 23 -105 331
vertex 29 -105 333
endloop
endfacet
facet normal -0.3 -0.3 0.9
outer loop
vertex 20 -90 339
vertex 21 -100 336
vertex 26 -90 341
endloop
endfacet
facet normal -0.3 -0.3 0.9
outer loop
vertex 26 -90 341
vertex 21 -100 336
vertex 27 -100 338
endloop
endfacet
facet normal -0.32 0 0.95
outer loop
vertex 20 90 339
vertex 20 -90 339
vertex 26 90 341
endloop
endfacet
facet normal -0.32 0 0.95
outer loop
vertex 26 90 341
vertex 20 -90 339
vertex 26 -90 341
endloop
endfacet
facet normal -0.3 0.27 0.91
outer loop
vertex 21 98 337
vertex 20 90 339
vertex 27 98 339
endloop
endfacet
facet normal -0.3 0.27 0.91
outer loop
vertex 27 98 339
vertex 20 90 339
vertex 26 90 341
endloop
endfacet
facet normal -0.25 0.61 0.75
outer loop
vertex 23 105 332
vertex 21 98 337
vertex 29 105 334
endloop
endfacet
facet normal -0.25 0.61 0.75
outer loop
vertex 29 105 334
vertex 21 98 337
vertex 27 98 339
endloop
endfacet
facet normal -0.065 0.98 0.2
outer loop
vertex 26 107 323
vertex 23 105 332
vertex 32 107 325
endloop
endfacet
facet normal -0.065 0.98 0.2
outer loop
vertex 32 107 325
vertex 23 105 332
vertex 29 105 334
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 111 107 90
vertex 26 107 323
vertex 117 107 92
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 117 107 92
vertex 26 107 323
vertex 32 107 325
endloop
endfacet
facet normal 0.3 0.32 -0.9
outer loop
vertex 116 90 75
vertex 115 102 79
vertex 122 90 77
endloop
endfacet
facet normal 0.3 0.32 -0.9
outer loop
vertex 122 90 77
vertex 115 102 79
vertex 121 102 81
endloop
endfacet
facet normal 0.12 0.92 -0.37
outer loop
vertex 115 102 79
vertex 111 107 90
vertex 121 102 81
endloop
endfacet
facet normal 0.12 0.92 -0.37
outer loop
vertex 121 102 81
vertex 111 107 90
vertex 117 107 92
endloop
endfacet
endsolid stand
```

A simple block model, extruded from the outlines on the drawings. The detailed 3D design is the next step.

## Step by step

<img src="Docs/Art/timeline.svg" alt="Done: idea, drawings, control, simulation. Next: 3D design. Later: learning, electronics, prototype" width="100%">

Open a step to see what it covers.

<details>
<summary><b>1. Idea ✓</b></summary>
<br>

A stand that finds its own balance instead of leaving that to you. Ideas that were tried and rejected are in [Design decisions](Docs/Design%20decisions.md).

</details>

<details>
<summary><b>2. Drawings ✓</b></summary>
<br>

Eight A3 sheets and a priced parts list, drawn by code from the same numbers the simulation uses. [Specifications](Docs/Design%20specifications.md) · [Materials list](Docs/Materials%20list.md)

</details>

<details>
<summary><b>3. Control ✓</b></summary>
<br>

A program that weighs the device, plans a steady pose and reacts to touch. It uses only what the real sensors would give, so it can be rewritten in C++ for the ESP32-S3. [controller.py](4%20Simulation/controller.py)

</details>

<details>
<summary><b>4. Simulation ✓</b></summary>
<br>

246 test runs in a physics engine: taps, knocks, slopes, shoves and lifts. [Results](Docs/Control%20program%20and%20results.md)

</details>

<details>
<summary><b>5. 3D design, next</b></summary>
<br>

Model every part in CAD, starting with the ballast plate and base. Check that nothing touches through the full travel, replace the estimated masses with CAD values, and run the simulation again.

</details>

<details>
<summary><b>6. Learning</b></summary>
<br>

Add reinforcement learning on top of the control program. It makes small corrections while the safety checks stay in charge, and it has to beat the current program on pushes and slopes it has never seen.

</details>

<details>
<summary><b>7. Electronics</b></summary>
<br>

Turn the block diagram into a circuit design: four load cells, three motors, a dial, an ESP32-S3 and a two-cell battery.

</details>

<details>
<summary><b>8. Prototype</b></summary>
<br>

Build one and run the [22 bench tests](Docs/Test%20plan.md), beginning with a dummy plate instead of a real iPad.

</details>

## Try to upset it

The desk tips by 12 degrees. One stand adapts and the other does not.

<img src="Docs/Art/replay.svg" alt="Simulation replay. With adapting off the screen drifts to 82 degrees. With adapting on it comes back to about 70 degrees" width="100%">

**Now pick one yourself.** Each opens a replay of the physics simulation, in real time.

<details>
<summary><b>Tap the screen</b></summary>
<br>

<img src="Docs/Art/tap.svg" alt="Simulation replay. Six taps move the screen by half a degree at most" width="100%">

</details>

<details>
<summary><b>Knock it</b></summary>
<br>

<img src="Docs/Art/knock.svg" alt="Simulation replay. A knock turns the screen by 23 degrees and the stand puts it back" width="100%">

</details>

<details>
<summary><b>Turn it by hand</b></summary>
<br>

<img src="Docs/Art/turn.svg" alt="Simulation replay. The screen is turned by hand from 70 to 47 degrees and the stand keeps the new angle" width="100%">

</details>

<details>
<summary><b>Pick it up and put it on a slope</b></summary>
<br>

<img src="Docs/Art/carry.svg" alt="Simulation replay. The stand is lifted, moved to a 6 degree slope and set down, and returns to the chosen angle" width="100%">

</details>

**What still beats it:** a hard shove of about 20 N at the top can tip it. On a 12 degree slope, the screen can end up to 12 degrees off at the flattest and steepest settings. Friction and gear play still need measuring on real parts.

## One grip, any size

<table>
<tr>
<td width="50%"><img src="Docs/Art/concept-sideways.jpg" alt="Concept image of the stand holding an iPad sideways" width="100%"></td>
<td width="50%"><img src="Docs/Art/concept-jaw.jpg" alt="Concept image of the top jaw holding the edge of an iPad" width="100%"></td>
</tr>
</table>

<sub>AI-generated, for illustrative purposes only. Some details differ from the design.</sub>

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
    classDef step fill:#E4E6E9,stroke:#8E959E,stroke-width:1.5px,color:#17191C
    classDef react fill:#F3F4F6,stroke:#2B5FC4,stroke-width:2px,color:#17191C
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

Eight A3 sheets. Click one for full size, or get the [PDF](3%20Drawings/Smart%20stand%20drawings.pdf) or the [DXF files](3%20Drawings/DXF) for CAD.

<table>
<tr>
<td width="50%"><a href="3%20Drawings/Pictures/Sheet%201%20General%20arrangement.png"><img src="Docs/Art/sheet-1.webp" alt="Drawing sheet 1, general arrangement" width="100%"></a><br><sub>1. General arrangement</sub></td>
<td width="50%"><a href="3%20Drawings/Pictures/Sheet%202%20Range%20of%20motion.png"><img src="Docs/Art/sheet-2.webp" alt="Drawing sheet 2, range of motion" width="100%"></a><br><sub>2. Range of motion</sub></td>
</tr>
<tr>
<td width="50%"><a href="3%20Drawings/Pictures/Sheet%203%20Base%20assembly.png"><img src="Docs/Art/sheet-3.webp" alt="Drawing sheet 3, base assembly" width="100%"></a><br><sub>3. Base assembly</sub></td>
<td width="50%"><a href="3%20Drawings/Pictures/Sheet%204%20Ballast%20plate.png"><img src="Docs/Art/sheet-4.webp" alt="Drawing sheet 4, ballast plate" width="100%"></a><br><sub>4. Ballast plate</sub></td>
</tr>
</table>

<details>
<summary><b>Four more sheets: links, joint section, cradle, electronics</b></summary>
<br>

<table>
<tr>
<td width="50%"><a href="3%20Drawings/Pictures/Sheet%205%20Links.png"><img src="Docs/Art/sheet-5.webp" alt="Drawing sheet 5, links" width="100%"></a><br><sub>5. Links</sub></td>
<td width="50%"><a href="3%20Drawings/Pictures/Sheet%206%20Joint%20section.png"><img src="Docs/Art/sheet-6.webp" alt="Drawing sheet 6, joint section" width="100%"></a><br><sub>6. Joint section</sub></td>
</tr>
<tr>
<td width="50%"><a href="3%20Drawings/Pictures/Sheet%207%20Cradle%20and%20latch.png"><img src="Docs/Art/sheet-7.webp" alt="Drawing sheet 7, cradle, ledge and top jaw" width="100%"></a><br><sub>7. Cradle, ledge and top jaw</sub></td>
<td width="50%"><a href="3%20Drawings/Pictures/Sheet%208%20Electrical%20block%20diagram.png"><img src="Docs/Art/sheet-8.webp" alt="Drawing sheet 8, electrical block diagram" width="100%"></a><br><sub>8. Electrical block diagram</sub></td>
</tr>
</table>

</details>

## Go deeper

| To see | Open |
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
