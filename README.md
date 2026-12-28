<p>
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="Docs/Art/hero-still.webp">
  <img src="Docs/Art/hero.webp" alt="Smart iPad stand. Set the angle and it finds its own balance. A 3D block model of the stand moves its three joints as the screen angle changes" width="100%">
</picture>
</p>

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
vertex -102 25 0
vertex -106 20 0
vertex -112 19 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -104 31 0
vertex -102 25 0
vertex -112 19 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -109 34 0
vertex -104 31 0
vertex -112 19 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -115 33 0
vertex -109 34 0
vertex -112 19 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -118 28 0
vertex -115 33 0
vertex -112 19 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -117 22 0
vertex -118 28 0
vertex -112 19 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -112 19 6
vertex -106 20 6
vertex -102 25 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -112 19 6
vertex -102 25 6
vertex -104 31 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -112 19 6
vertex -104 31 6
vertex -109 34 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -112 19 6
vertex -109 34 6
vertex -115 33 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -112 19 6
vertex -115 33 6
vertex -118 28 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -112 19 6
vertex -118 28 6
vertex -117 22 6
endloop
endfacet
facet normal -0.51 -0.86 0
outer loop
vertex -112 19 6
vertex -117 22 6
vertex -112 19 0
endloop
endfacet
facet normal -0.51 -0.86 0
outer loop
vertex -112 19 0
vertex -117 22 6
vertex -117 22 0
endloop
endfacet
facet normal -0.99 -0.16 0
outer loop
vertex -117 22 6
vertex -118 28 6
vertex -117 22 0
endloop
endfacet
facet normal -0.99 -0.16 0
outer loop
vertex -117 22 0
vertex -118 28 6
vertex -118 28 0
endloop
endfacet
facet normal -0.86 0.51 0
outer loop
vertex -118 28 6
vertex -115 33 6
vertex -118 28 0
endloop
endfacet
facet normal -0.86 0.51 0
outer loop
vertex -118 28 0
vertex -115 33 6
vertex -115 33 0
endloop
endfacet
facet normal -0.16 0.99 0
outer loop
vertex -115 33 6
vertex -109 34 6
vertex -115 33 0
endloop
endfacet
facet normal -0.16 0.99 0
outer loop
vertex -115 33 0
vertex -109 34 6
vertex -109 34 0
endloop
endfacet
facet normal 0.51 0.86 0
outer loop
vertex -109 34 6
vertex -104 31 6
vertex -109 34 0
endloop
endfacet
facet normal 0.51 0.86 0
outer loop
vertex -109 34 0
vertex -104 31 6
vertex -104 31 0
endloop
endfacet
facet normal 0.95 0.32 0
outer loop
vertex -104 31 6
vertex -102 25 6
vertex -104 31 0
endloop
endfacet
facet normal 0.95 0.32 0
outer loop
vertex -104 31 0
vertex -102 25 6
vertex -102 25 0
endloop
endfacet
facet normal 0.16 -0.99 0
outer loop
vertex -106 20 6
vertex -112 19 6
vertex -106 20 0
endloop
endfacet
facet normal 0.16 -0.99 0
outer loop
vertex -106 20 0
vertex -112 19 6
vertex -112 19 0
endloop
endfacet
facet normal 0.78 -0.62 0
outer loop
vertex -102 25 6
vertex -106 20 6
vertex -102 25 0
endloop
endfacet
facet normal 0.78 -0.62 0
outer loop
vertex -102 25 0
vertex -106 20 6
vertex -106 20 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 21 111 0
vertex 17 106 0
vertex 11 105 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 19 117 0
vertex 21 111 0
vertex 11 105 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 14 121 0
vertex 19 117 0
vertex 11 105 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 8 119 0
vertex 14 121 0
vertex 11 105 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 5 114 0
vertex 8 119 0
vertex 11 105 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 6 108 0
vertex 5 114 0
vertex 11 105 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11 105 6
vertex 17 106 6
vertex 21 111 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11 105 6
vertex 21 111 6
vertex 19 117 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11 105 6
vertex 19 117 6
vertex 14 121 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11 105 6
vertex 14 121 6
vertex 8 119 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11 105 6
vertex 8 119 6
vertex 5 114 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11 105 6
vertex 5 114 6
vertex 6 108 6
endloop
endfacet
facet normal -0.51 -0.86 0
outer loop
vertex 11 105 6
vertex 6 108 6
vertex 11 105 0
endloop
endfacet
facet normal -0.51 -0.86 0
outer loop
vertex 11 105 0
vertex 6 108 6
vertex 6 108 0
endloop
endfacet
facet normal -0.99 -0.16 0
outer loop
vertex 6 108 6
vertex 5 114 6
vertex 6 108 0
endloop
endfacet
facet normal -0.99 -0.16 0
outer loop
vertex 6 108 0
vertex 5 114 6
vertex 5 114 0
endloop
endfacet
facet normal -0.86 0.51 0
outer loop
vertex 5 114 6
vertex 8 119 6
vertex 5 114 0
endloop
endfacet
facet normal -0.86 0.51 0
outer loop
vertex 5 114 0
vertex 8 119 6
vertex 8 119 0
endloop
endfacet
facet normal -0.32 0.95 0
outer loop
vertex 8 119 6
vertex 14 121 6
vertex 8 119 0
endloop
endfacet
facet normal -0.32 0.95 0
outer loop
vertex 8 119 0
vertex 14 121 6
vertex 14 121 0
endloop
endfacet
facet normal 0.62 0.78 0
outer loop
vertex 14 121 6
vertex 19 117 6
vertex 14 121 0
endloop
endfacet
facet normal 0.62 0.78 0
outer loop
vertex 14 121 0
vertex 19 117 6
vertex 19 117 0
endloop
endfacet
facet normal 0.95 0.32 0
outer loop
vertex 19 117 6
vertex 21 111 6
vertex 19 117 0
endloop
endfacet
facet normal 0.95 0.32 0
outer loop
vertex 19 117 0
vertex 21 111 6
vertex 21 111 0
endloop
endfacet
facet normal 0.16 -0.99 0
outer loop
vertex 17 106 6
vertex 11 105 6
vertex 17 106 0
endloop
endfacet
facet normal 0.16 -0.99 0
outer loop
vertex 17 106 0
vertex 11 105 6
vertex 11 105 0
endloop
endfacet
facet normal 0.78 -0.62 0
outer loop
vertex 21 111 6
vertex 17 106 6
vertex 21 111 0
endloop
endfacet
facet normal 0.78 -0.62 0
outer loop
vertex 21 111 0
vertex 17 106 6
vertex 17 106 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -5 -114 0
vertex -8 -119 0
vertex -14 -121 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -6 -108 0
vertex -5 -114 0
vertex -14 -121 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -11 -105 0
vertex -6 -108 0
vertex -14 -121 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -17 -106 0
vertex -11 -105 0
vertex -14 -121 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -21 -111 0
vertex -17 -106 0
vertex -14 -121 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -19 -117 0
vertex -21 -111 0
vertex -14 -121 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -14 -121 6
vertex -8 -119 6
vertex -5 -114 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -14 -121 6
vertex -5 -114 6
vertex -6 -108 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -14 -121 6
vertex -6 -108 6
vertex -11 -105 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -14 -121 6
vertex -11 -105 6
vertex -17 -106 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -14 -121 6
vertex -17 -106 6
vertex -21 -111 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -14 -121 6
vertex -21 -111 6
vertex -19 -117 6
endloop
endfacet
facet normal -0.62 -0.78 0
outer loop
vertex -14 -121 6
vertex -19 -117 6
vertex -14 -121 0
endloop
endfacet
facet normal -0.62 -0.78 0
outer loop
vertex -14 -121 0
vertex -19 -117 6
vertex -19 -117 0
endloop
endfacet
facet normal -0.95 -0.32 0
outer loop
vertex -19 -117 6
vertex -21 -111 6
vertex -19 -117 0
endloop
endfacet
facet normal -0.95 -0.32 0
outer loop
vertex -19 -117 0
vertex -21 -111 6
vertex -21 -111 0
endloop
endfacet
facet normal -0.78 0.62 0
outer loop
vertex -21 -111 6
vertex -17 -106 6
vertex -21 -111 0
endloop
endfacet
facet normal -0.78 0.62 0
outer loop
vertex -21 -111 0
vertex -17 -106 6
vertex -17 -106 0
endloop
endfacet
facet normal -0.16 0.99 0
outer loop
vertex -17 -106 6
vertex -11 -105 6
vertex -17 -106 0
endloop
endfacet
facet normal -0.16 0.99 0
outer loop
vertex -17 -106 0
vertex -11 -105 6
vertex -11 -105 0
endloop
endfacet
facet normal 0.51 0.86 0
outer loop
vertex -11 -105 6
vertex -6 -108 6
vertex -11 -105 0
endloop
endfacet
facet normal 0.51 0.86 0
outer loop
vertex -11 -105 0
vertex -6 -108 6
vertex -6 -108 0
endloop
endfacet
facet normal 0.99 0.16 0
outer loop
vertex -6 -108 6
vertex -5 -114 6
vertex -6 -108 0
endloop
endfacet
facet normal 0.99 0.16 0
outer loop
vertex -6 -108 0
vertex -5 -114 6
vertex -5 -114 0
endloop
endfacet
facet normal 0.32 -0.95 0
outer loop
vertex -8 -119 6
vertex -14 -121 6
vertex -8 -119 0
endloop
endfacet
facet normal 0.32 -0.95 0
outer loop
vertex -8 -119 0
vertex -14 -121 6
vertex -14 -121 0
endloop
endfacet
facet normal 0.86 -0.51 0
outer loop
vertex -5 -114 6
vertex -8 -119 6
vertex -5 -114 0
endloop
endfacet
facet normal 0.86 -0.51 0
outer loop
vertex -5 -114 0
vertex -8 -119 6
vertex -8 -119 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 118 -28 0
vertex 115 -33 0
vertex 109 -34 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 117 -22 0
vertex 118 -28 0
vertex 109 -34 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 112 -19 0
vertex 117 -22 0
vertex 109 -34 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 106 -20 0
vertex 112 -19 0
vertex 109 -34 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 102 -25 0
vertex 106 -20 0
vertex 109 -34 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 104 -31 0
vertex 102 -25 0
vertex 109 -34 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 109 -34 6
vertex 115 -33 6
vertex 118 -28 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 109 -34 6
vertex 118 -28 6
vertex 117 -22 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 109 -34 6
vertex 117 -22 6
vertex 112 -19 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 109 -34 6
vertex 112 -19 6
vertex 106 -20 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 109 -34 6
vertex 106 -20 6
vertex 102 -25 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 109 -34 6
vertex 102 -25 6
vertex 104 -31 6
endloop
endfacet
facet normal -0.51 -0.86 0
outer loop
vertex 109 -34 6
vertex 104 -31 6
vertex 109 -34 0
endloop
endfacet
facet normal -0.51 -0.86 0
outer loop
vertex 109 -34 0
vertex 104 -31 6
vertex 104 -31 0
endloop
endfacet
facet normal -0.95 -0.32 0
outer loop
vertex 104 -31 6
vertex 102 -25 6
vertex 104 -31 0
endloop
endfacet
facet normal -0.95 -0.32 0
outer loop
vertex 104 -31 0
vertex 102 -25 6
vertex 102 -25 0
endloop
endfacet
facet normal -0.78 0.62 0
outer loop
vertex 102 -25 6
vertex 106 -20 6
vertex 102 -25 0
endloop
endfacet
facet normal -0.78 0.62 0
outer loop
vertex 102 -25 0
vertex 106 -20 6
vertex 106 -20 0
endloop
endfacet
facet normal -0.16 0.99 0
outer loop
vertex 106 -20 6
vertex 112 -19 6
vertex 106 -20 0
endloop
endfacet
facet normal -0.16 0.99 0
outer loop
vertex 106 -20 0
vertex 112 -19 6
vertex 112 -19 0
endloop
endfacet
facet normal 0.51 0.86 0
outer loop
vertex 112 -19 6
vertex 117 -22 6
vertex 112 -19 0
endloop
endfacet
facet normal 0.51 0.86 0
outer loop
vertex 112 -19 0
vertex 117 -22 6
vertex 117 -22 0
endloop
endfacet
facet normal 0.99 0.16 0
outer loop
vertex 117 -22 6
vertex 118 -28 6
vertex 117 -22 0
endloop
endfacet
facet normal 0.99 0.16 0
outer loop
vertex 117 -22 0
vertex 118 -28 6
vertex 118 -28 0
endloop
endfacet
facet normal 0.16 -0.99 0
outer loop
vertex 115 -33 6
vertex 109 -34 6
vertex 115 -33 0
endloop
endfacet
facet normal 0.16 -0.99 0
outer loop
vertex 115 -33 0
vertex 109 -34 6
vertex 109 -34 0
endloop
endfacet
facet normal 0.86 -0.51 0
outer loop
vertex 118 -28 6
vertex 115 -33 6
vertex 118 -28 0
endloop
endfacet
facet normal 0.86 -0.51 0
outer loop
vertex 118 -28 0
vertex 115 -33 6
vertex 115 -33 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -16 -124 6
vertex -29 -116 6
vertex -119 13 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -8 -125 6
vertex -16 -124 6
vertex -119 13 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 0 -122 6
vertex -8 -125 6
vertex -119 13 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 114 -42 6
vertex 0 -122 6
vertex -119 13 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 122 -29 6
vertex 114 -42 6
vertex -119 13 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 119 -13 6
vertex 122 -29 6
vertex -119 13 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 29 116 6
vertex 119 -13 6
vertex -119 13 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 23 121 6
vertex 29 116 6
vertex -119 13 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 15 125 6
vertex 23 121 6
vertex -119 13 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 0 122 6
vertex 15 125 6
vertex -119 13 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -113 43 6
vertex 0 122 6
vertex -119 13 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -119 37 6
vertex -113 43 6
vertex -119 13 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -122 29 6
vertex -119 37 6
vertex -119 13 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -119 13 34
vertex -29 -116 34
vertex -16 -124 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -119 13 34
vertex -16 -124 34
vertex -8 -125 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -119 13 34
vertex -8 -125 34
vertex 0 -122 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -119 13 34
vertex 0 -122 34
vertex 114 -42 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -119 13 34
vertex 114 -42 34
vertex 122 -29 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -119 13 34
vertex 122 -29 34
vertex 119 -13 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -119 13 34
vertex 119 -13 34
vertex 29 116 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -119 13 34
vertex 29 116 34
vertex 23 121 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -119 13 34
vertex 23 121 34
vertex 15 125 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -119 13 34
vertex 15 125 34
vertex 0 122 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -119 13 34
vertex 0 122 34
vertex -113 43 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -119 13 34
vertex -113 43 34
vertex -119 37 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -119 13 34
vertex -119 37 34
vertex -122 29 34
endloop
endfacet
facet normal -0.98 -0.18 0
outer loop
vertex -119 13 34
vertex -122 29 34
vertex -119 13 6
endloop
endfacet
facet normal -0.98 -0.18 0
outer loop
vertex -119 13 6
vertex -122 29 34
vertex -122 29 6
endloop
endfacet
facet normal -0.94 0.35 0
outer loop
vertex -122 29 34
vertex -119 37 34
vertex -122 29 6
endloop
endfacet
facet normal -0.94 0.35 0
outer loop
vertex -122 29 6
vertex -119 37 34
vertex -119 37 6
endloop
endfacet
facet normal -0.71 0.71 0
outer loop
vertex -119 37 34
vertex -113 43 34
vertex -119 37 6
endloop
endfacet
facet normal -0.71 0.71 0
outer loop
vertex -119 37 6
vertex -113 43 34
vertex -113 43 6
endloop
endfacet
facet normal -0.57 0.82 0
outer loop
vertex -113 43 34
vertex 0 122 34
vertex -113 43 6
endloop
endfacet
facet normal -0.57 0.82 0
outer loop
vertex -113 43 6
vertex 0 122 34
vertex 0 122 6
endloop
endfacet
facet normal -0.2 0.98 0
outer loop
vertex 0 122 34
vertex 15 125 34
vertex 0 122 6
endloop
endfacet
facet normal -0.2 0.98 0
outer loop
vertex 0 122 6
vertex 15 125 34
vertex 15 125 6
endloop
endfacet
facet normal 0.45 0.89 0
outer loop
vertex 15 125 34
vertex 23 121 34
vertex 15 125 6
endloop
endfacet
facet normal 0.45 0.89 0
outer loop
vertex 15 125 6
vertex 23 121 34
vertex 23 121 6
endloop
endfacet
facet normal 0.64 0.77 0
outer loop
vertex 23 121 34
vertex 29 116 34
vertex 23 121 6
endloop
endfacet
facet normal 0.64 0.77 0
outer loop
vertex 23 121 6
vertex 29 116 34
vertex 29 116 6
endloop
endfacet
facet normal 0.82 0.57 0
outer loop
vertex 29 116 34
vertex 119 -13 34
vertex 29 116 6
endloop
endfacet
facet normal 0.82 0.57 0
outer loop
vertex 29 116 6
vertex 119 -13 34
vertex 119 -13 6
endloop
endfacet
facet normal 0.98 0.18 0
outer loop
vertex 119 -13 34
vertex 122 -29 34
vertex 119 -13 6
endloop
endfacet
facet normal 0.98 0.18 0
outer loop
vertex 119 -13 6
vertex 122 -29 34
vertex 122 -29 6
endloop
endfacet
facet normal 0.85 -0.52 0
outer loop
vertex 122 -29 34
vertex 114 -42 34
vertex 122 -29 6
endloop
endfacet
facet normal 0.85 -0.52 0
outer loop
vertex 122 -29 6
vertex 114 -42 34
vertex 114 -42 6
endloop
endfacet
facet normal 0.57 -0.82 0
outer loop
vertex 114 -42 34
vertex 0 -122 34
vertex 114 -42 6
endloop
endfacet
facet normal 0.57 -0.82 0
outer loop
vertex 114 -42 6
vertex 0 -122 34
vertex 0 -122 6
endloop
endfacet
facet normal 0.35 -0.94 0
outer loop
vertex 0 -122 34
vertex -8 -125 34
vertex 0 -122 6
endloop
endfacet
facet normal 0.35 -0.94 0
outer loop
vertex 0 -122 6
vertex -8 -125 34
vertex -8 -125 6
endloop
endfacet
facet normal -0.12 -0.99 0
outer loop
vertex -8 -125 34
vertex -16 -124 34
vertex -8 -125 6
endloop
endfacet
facet normal -0.12 -0.99 0
outer loop
vertex -8 -125 6
vertex -16 -124 34
vertex -16 -124 6
endloop
endfacet
facet normal -0.82 -0.57 0
outer loop
vertex -29 -116 34
vertex -119 13 34
vertex -29 -116 6
endloop
endfacet
facet normal -0.82 -0.57 0
outer loop
vertex -29 -116 6
vertex -119 13 34
vertex -119 13 6
endloop
endfacet
facet normal -0.52 -0.85 0
outer loop
vertex -16 -124 34
vertex -29 -116 34
vertex -16 -124 6
endloop
endfacet
facet normal -0.52 -0.85 0
outer loop
vertex -16 -124 6
vertex -29 -116 34
vertex -29 -116 6
endloop
endfacet
facet normal -0.78 -0.54 0.31
outer loop
vertex -12 -24 53
vertex -14 -20 55
vertex -37 13 55
endloop
endfacet
facet normal -0.83 -0.56 -0.026
outer loop
vertex -37 13 55
vertex -39 15 76
vertex -42 19 86
endloop
endfacet
facet normal -0.87 -0.48 -0.048
outer loop
vertex -37 13 55
vertex -42 19 86
vertex -48 29 95
endloop
endfacet
facet normal -0.81 -0.59 0.013
outer loop
vertex -37 13 55
vertex -48 29 95
vertex -56 40 96
endloop
endfacet
facet normal -0.8 -0.6 0.027
outer loop
vertex -37 13 55
vertex -56 40 96
vertex -63 49 90
endloop
endfacet
facet normal -0.83 -0.55 -0.052
outer loop
vertex -37 13 55
vertex -63 49 90
vertex -67 56 80
endloop
endfacet
facet normal -0.82 -0.57 -0.0082
outer loop
vertex -37 13 55
vertex -67 56 80
vertex -70 61 34
endloop
endfacet
facet normal -0.82 -0.57 -0.014
outer loop
vertex -37 13 55
vertex -70 61 34
vertex -4 -34 34
endloop
endfacet
facet normal -0.83 -0.56 -0.056
outer loop
vertex -37 13 55
vertex -4 -34 34
vertex -12 -24 53
endloop
endfacet
facet normal 0.82 0.58 -0.048
outer loop
vertex 0 40 55
vertex 24 6 55
vertex 26 3 53
endloop
endfacet
facet normal 0.77 0.64 -0.024
outer loop
vertex -4 46 86
vertex -1 42 76
vertex 0 40 55
endloop
endfacet
facet normal 0.78 0.63 -0.021
outer loop
vertex -11 55 95
vertex -4 46 86
vertex 0 40 55
endloop
endfacet
facet normal 0.84 0.53 0.032
outer loop
vertex -18 66 96
vertex -11 55 95
vertex 0 40 55
endloop
endfacet
facet normal 0.82 0.57 -0.0029
outer loop
vertex -25 76 90
vertex -18 66 96
vertex 0 40 55
endloop
endfacet
facet normal 0.83 0.56 0.0087
outer loop
vertex -29 82 80
vertex -25 76 90
vertex 0 40 55
endloop
endfacet
facet normal 0.82 0.57 -0.0092
outer loop
vertex -33 87 34
vertex -29 82 80
vertex 0 40 55
endloop
endfacet
facet normal 0.82 0.57 -0.014
outer loop
vertex 33 -8 34
vertex -33 87 34
vertex 0 40 55
endloop
endfacet
facet normal 0.82 0.58 -0.032
outer loop
vertex 26 3 53
vertex 33 -8 34
vertex 0 40 55
endloop
endfacet
facet normal 0.48 -0.67 0.57
outer loop
vertex -12 -24 53
vertex 33 -8 34
vertex 26 3 53
endloop
endfacet
facet normal 0.48 -0.68 0.56
outer loop
vertex -4 -34 34
vertex 33 -8 34
vertex -12 -24 53
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -4 -34 34
vertex -33 87 34
vertex 33 -8 34
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -70 61 34
vertex -33 87 34
vertex -4 -34 34
endloop
endfacet
facet normal -0.57 0.81 0.14
outer loop
vertex -70 61 34
vertex -29 82 80
vertex -33 87 34
endloop
endfacet
facet normal -0.56 0.82 0.13
outer loop
vertex -67 56 80
vertex -29 82 80
vertex -70 61 34
endloop
endfacet
facet normal -0.46 0.67 0.58
outer loop
vertex -67 56 80
vertex -25 76 90
vertex -29 82 80
endloop
endfacet
facet normal -0.45 0.64 0.63
outer loop
vertex -63 49 90
vertex -25 76 90
vertex -67 56 80
endloop
endfacet
facet normal -0.26 0.36 0.9
outer loop
vertex -63 49 90
vertex -18 66 96
vertex -25 76 90
endloop
endfacet
facet normal -0.26 0.38 0.88
outer loop
vertex -56 40 96
vertex -18 66 96
vertex -63 49 90
endloop
endfacet
facet normal 0.043 -0.063 1
outer loop
vertex -56 40 96
vertex -11 55 95
vertex -18 66 96
endloop
endfacet
facet normal 0.042 -0.06 1
outer loop
vertex -48 29 95
vertex -11 55 95
vertex -56 40 96
endloop
endfacet
facet normal 0.36 -0.51 0.78
outer loop
vertex -48 29 95
vertex -4 46 86
vertex -11 55 95
endloop
endfacet
facet normal 0.35 -0.5 0.79
outer loop
vertex -42 19 86
vertex -4 46 86
vertex -48 29 95
endloop
endfacet
facet normal 0.52 -0.73 0.45
outer loop
vertex -42 19 86
vertex -1 42 76
vertex -4 46 86
endloop
endfacet
facet normal 0.52 -0.73 0.45
outer loop
vertex -39 15 76
vertex -1 42 76
vertex -42 19 86
endloop
endfacet
facet normal 0.58 -0.81 0.1
outer loop
vertex -39 15 76
vertex 0 40 55
vertex -1 42 76
endloop
endfacet
facet normal 0.58 -0.8 0.13
outer loop
vertex -37 13 55
vertex 0 40 55
vertex -39 15 76
endloop
endfacet
facet normal 0.27 -0.4 0.87
outer loop
vertex -14 -20 55
vertex 26 3 53
vertex 24 6 55
endloop
endfacet
facet normal 0.24 -0.34 0.91
outer loop
vertex -12 -24 53
vertex 26 3 53
vertex -14 -20 55
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -37 13 55
vertex 24 6 55
vertex 0 40 55
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -14 -20 55
vertex 24 6 55
vertex -37 13 55
endloop
endfacet
facet normal -0.83 -0.55 0
outer loop
vertex 85 36 9
vertex 87 33 18
vertex 85 36 27
endloop
endfacet
facet normal -0.76 -0.65 0
outer loop
vertex 85 36 9
vertex 85 36 27
vertex 79 43 31
endloop
endfacet
facet normal -0.83 -0.55 -0.053
outer loop
vertex 85 36 9
vertex 79 43 31
vertex 74 51 27
endloop
endfacet
facet normal -0.81 -0.58 -0.013
outer loop
vertex 85 36 9
vertex 74 51 27
vertex 72 54 18
endloop
endfacet
facet normal -0.81 -0.59 0.018
outer loop
vertex 85 36 9
vertex 72 54 18
vertex 74 51 9
endloop
endfacet
facet normal -0.79 -0.58 0.17
outer loop
vertex 85 36 9
vertex 74 51 9
vertex 79 43 5
endloop
endfacet
facet normal 0.83 0.55 0
outer loop
vertex 93 42 27
vertex 95 39 18
vertex 93 42 9
endloop
endfacet
facet normal 0.81 0.58 0
outer loop
vertex 88 49 31
vertex 93 42 27
vertex 93 42 9
endloop
endfacet
facet normal 0.8 0.6 -0.0079
outer loop
vertex 82 57 27
vertex 88 49 31
vertex 93 42 9
endloop
endfacet
facet normal 0.81 0.58 0.013
outer loop
vertex 80 60 18
vertex 82 57 27
vertex 93 42 9
endloop
endfacet
facet normal 0.81 0.59 -0.018
outer loop
vertex 82 57 9
vertex 80 60 18
vertex 93 42 9
endloop
endfacet
facet normal 0.81 0.59 0.027
outer loop
vertex 88 49 5
vertex 82 57 9
vertex 93 42 9
endloop
endfacet
facet normal 0.25 -0.34 -0.91
outer loop
vertex 85 36 9
vertex 88 49 5
vertex 93 42 9
endloop
endfacet
facet normal 0.22 -0.33 -0.92
outer loop
vertex 79 43 5
vertex 88 49 5
vertex 85 36 9
endloop
endfacet
facet normal -0.21 0.31 -0.93
outer loop
vertex 79 43 5
vertex 82 57 9
vertex 88 49 5
endloop
endfacet
facet normal -0.23 0.31 -0.92
outer loop
vertex 74 51 9
vertex 82 57 9
vertex 79 43 5
endloop
endfacet
facet normal -0.56 0.74 -0.37
outer loop
vertex 74 51 9
vertex 80 60 18
vertex 82 57 9
endloop
endfacet
facet normal -0.56 0.74 -0.37
outer loop
vertex 72 54 18
vertex 80 60 18
vertex 74 51 9
endloop
endfacet
facet normal -0.56 0.74 0.37
outer loop
vertex 72 54 18
vertex 82 57 27
vertex 80 60 18
endloop
endfacet
facet normal -0.56 0.74 0.37
outer loop
vertex 74 51 27
vertex 82 57 27
vertex 72 54 18
endloop
endfacet
facet normal -0.22 0.3 0.93
outer loop
vertex 74 51 27
vertex 88 49 31
vertex 82 57 27
endloop
endfacet
facet normal -0.22 0.32 0.92
outer loop
vertex 79 43 31
vertex 88 49 31
vertex 74 51 27
endloop
endfacet
facet normal 0.23 -0.35 0.91
outer loop
vertex 79 43 31
vertex 93 42 27
vertex 88 49 31
endloop
endfacet
facet normal 0.24 -0.32 0.92
outer loop
vertex 85 36 27
vertex 93 42 27
vertex 79 43 31
endloop
endfacet
facet normal 0.56 -0.74 -0.37
outer loop
vertex 87 33 18
vertex 93 42 9
vertex 95 39 18
endloop
endfacet
facet normal 0.56 -0.74 -0.37
outer loop
vertex 85 36 9
vertex 93 42 9
vertex 87 33 18
endloop
endfacet
facet normal 0.56 -0.74 0.37
outer loop
vertex 85 36 27
vertex 95 39 18
vertex 93 42 27
endloop
endfacet
facet normal 0.56 -0.74 0.37
outer loop
vertex 87 33 18
vertex 95 39 18
vertex 85 36 27
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex -55 27 64
vertex -54 25 70
vertex -55 27 76
endloop
endfacet
facet normal -0.78 -0.62 0
outer loop
vertex -55 27 64
vertex -55 27 76
vertex -59 32 79
endloop
endfacet
facet normal -0.78 -0.62 0
outer loop
vertex -55 27 64
vertex -59 32 79
vertex -63 37 76
endloop
endfacet
facet normal -0.81 -0.58 -0.058
outer loop
vertex -55 27 64
vertex -63 37 76
vertex -64 39 70
endloop
endfacet
facet normal -0.78 -0.62 0.078
outer loop
vertex -55 27 64
vertex -64 39 70
vertex -63 37 64
endloop
endfacet
facet normal -0.78 -0.62 0
outer loop
vertex -55 27 64
vertex -63 37 64
vertex -59 32 61
endloop
endfacet
facet normal 0.89 0.45 0
outer loop
vertex -6 61 76
vertex -5 59 70
vertex -6 61 64
endloop
endfacet
facet normal 0.78 0.62 0
outer loop
vertex -10 66 79
vertex -6 61 76
vertex -6 61 64
endloop
endfacet
facet normal 0.88 0.48 0.075
outer loop
vertex -13 72 76
vertex -10 66 79
vertex -6 61 64
endloop
endfacet
facet normal 0.8 0.59 -0.071
outer loop
vertex -15 74 70
vertex -13 72 76
vertex -6 61 64
endloop
endfacet
facet normal 0.84 0.53 0.1
outer loop
vertex -13 72 64
vertex -15 74 70
vertex -6 61 64
endloop
endfacet
facet normal 0.82 0.52 -0.22
outer loop
vertex -10 66 61
vertex -13 72 64
vertex -6 61 64
endloop
endfacet
facet normal 0.24 -0.35 -0.91
outer loop
vertex -55 27 64
vertex -10 66 61
vertex -6 61 64
endloop
endfacet
facet normal 0.24 -0.35 -0.91
outer loop
vertex -59 32 61
vertex -10 66 61
vertex -55 27 64
endloop
endfacet
facet normal -0.23 0.34 -0.91
outer loop
vertex -59 32 61
vertex -13 72 64
vertex -10 66 61
endloop
endfacet
facet normal -0.24 0.35 -0.91
outer loop
vertex -63 37 64
vertex -13 72 64
vertex -59 32 61
endloop
endfacet
facet normal -0.52 0.74 -0.42
outer loop
vertex -63 37 64
vertex -15 74 70
vertex -13 72 64
endloop
endfacet
facet normal -0.55 0.76 -0.35
outer loop
vertex -64 39 70
vertex -15 74 70
vertex -63 37 64
endloop
endfacet
facet normal -0.53 0.74 0.42
outer loop
vertex -64 39 70
vertex -13 72 76
vertex -15 74 70
endloop
endfacet
facet normal -0.54 0.77 0.35
outer loop
vertex -63 37 76
vertex -13 72 76
vertex -64 39 70
endloop
endfacet
facet normal -0.24 0.34 0.91
outer loop
vertex -63 37 76
vertex -10 66 79
vertex -13 72 76
endloop
endfacet
facet normal -0.24 0.35 0.91
outer loop
vertex -59 32 79
vertex -10 66 79
vertex -63 37 76
endloop
endfacet
facet normal 0.24 -0.35 0.91
outer loop
vertex -59 32 79
vertex -6 61 76
vertex -10 66 79
endloop
endfacet
facet normal 0.24 -0.35 0.91
outer loop
vertex -55 27 76
vertex -6 61 76
vertex -59 32 79
endloop
endfacet
facet normal 0.53 -0.77 -0.35
outer loop
vertex -54 25 70
vertex -6 61 64
vertex -5 59 70
endloop
endfacet
facet normal 0.53 -0.77 -0.35
outer loop
vertex -55 27 64
vertex -6 61 64
vertex -54 25 70
endloop
endfacet
facet normal 0.53 -0.77 0.35
outer loop
vertex -55 27 76
vertex -5 59 70
vertex -6 61 76
endloop
endfacet
facet normal 0.53 -0.77 0.35
outer loop
vertex -54 25 70
vertex -5 59 70
vertex -55 27 76
endloop
endfacet
facet normal -0.8 -0.59 0.08
outer loop
vertex -62 49 110
vertex -63 49 100
vertex -44 23 100
endloop
endfacet
facet normal -0.82 -0.57 0.016
outer loop
vertex -62 49 110
vertex -44 23 100
vertex -45 25 121
endloop
endfacet
facet normal -0.82 -0.58 -0.0028
outer loop
vertex -62 49 110
vertex -45 25 121
vertex -50 32 130
endloop
endfacet
facet normal -0.81 -0.59 -0.016
outer loop
vertex -62 49 110
vertex -50 32 130
vertex -54 37 148
endloop
endfacet
facet normal 0.83 0.55 0
outer loop
vertex -62 49 110
vertex -54 37 148
vertex -40 16 212
endloop
endfacet
facet normal -0.88 -0.47 0.037
outer loop
vertex -62 49 110
vertex -40 16 212
vertex -39 15 223
endloop
endfacet
facet normal -0.85 -0.52 0.016
outer loop
vertex -62 49 110
vertex -39 15 223
vertex -43 22 238
endloop
endfacet
facet normal -0.8 -0.6 -0.0069
outer loop
vertex -62 49 110
vertex -43 22 238
vertex -52 34 246
endloop
endfacet
facet normal -0.82 -0.57 -0.003
outer loop
vertex -62 49 110
vertex -52 34 246
vertex -73 64 245
endloop
endfacet
facet normal -0.85 -0.52 -0.012
outer loop
vertex -62 49 110
vertex -73 64 245
vertex -76 69 242
endloop
endfacet
facet normal -0.74 -0.67 0.023
outer loop
vertex -62 49 110
vertex -76 69 242
vertex -78 71 236
endloop
endfacet
facet normal -0.74 -0.67 0.024
outer loop
vertex -62 49 110
vertex -78 71 236
vertex -70 59 145
endloop
endfacet
facet normal 0.82 0.57 0.057
outer loop
vertex -6 49 100
vertex -25 76 100
vertex -25 75 110
endloop
endfacet
facet normal 0.81 0.58 0.022
outer loop
vertex -8 51 121
vertex -6 49 100
vertex -25 75 110
endloop
endfacet
facet normal 0.83 0.56 -0.065
outer loop
vertex -12 58 130
vertex -8 51 121
vertex -25 75 110
endloop
endfacet
facet normal 0.79 0.61 0.0058
outer loop
vertex -16 63 148
vertex -12 58 130
vertex -25 75 110
endloop
endfacet
facet normal 0.17 0.95 0.26
outer loop
vertex -2 43 212
vertex -16 63 148
vertex -25 75 110
endloop
endfacet
facet normal 0.86 0.52 -0.031
outer loop
vertex -1 42 223
vertex -2 43 212
vertex -25 75 110
endloop
endfacet
facet normal 0.79 0.62 0.014
outer loop
vertex -6 48 238
vertex -1 42 223
vertex -25 75 110
endloop
endfacet
facet normal 0.83 0.56 -0.0057
outer loop
vertex -14 60 246
vertex -6 48 238
vertex -25 75 110
endloop
endfacet
facet normal 0.83 0.56 -0.0051
outer loop
vertex -35 91 245
vertex -14 60 246
vertex -25 75 110
endloop
endfacet
facet normal 0.72 0.7 -0.029
outer loop
vertex -39 95 242
vertex -35 91 245
vertex -25 75 110
endloop
endfacet
facet normal 0.92 0.39 0.039
outer loop
vertex -40 98 236
vertex -39 95 242
vertex -25 75 110
endloop
endfacet
facet normal 0.85 0.52 0.0059
outer loop
vertex -32 86 145
vertex -40 98 236
vertex -25 75 110
endloop
endfacet
facet normal -0.57 0.81 -0.16
outer loop
vertex -70 59 145
vertex -40 98 236
vertex -32 86 145
endloop
endfacet
facet normal -0.57 0.81 -0.16
outer loop
vertex -78 71 236
vertex -40 98 236
vertex -70 59 145
endloop
endfacet
facet normal -0.52 0.73 0.45
outer loop
vertex -78 71 236
vertex -39 95 242
vertex -40 98 236
endloop
endfacet
facet normal -0.52 0.74 0.42
outer loop
vertex -76 69 242
vertex -39 95 242
vertex -78 71 236
endloop
endfacet
facet normal -0.27 0.39 0.88
outer loop
vertex -76 69 242
vertex -35 91 245
vertex -39 95 242
endloop
endfacet
facet normal -0.27 0.37 0.89
outer loop
vertex -73 64 245
vertex -35 91 245
vertex -76 69 242
endloop
endfacet
facet normal -0.015 0.022 1
outer loop
vertex -73 64 245
vertex -14 60 246
vertex -35 91 245
endloop
endfacet
facet normal -0.015 0.023 1
outer loop
vertex -52 34 246
vertex -14 60 246
vertex -73 64 245
endloop
endfacet
facet normal 0.27 -0.4 0.87
outer loop
vertex -52 34 246
vertex -6 48 238
vertex -14 60 246
endloop
endfacet
facet normal 0.27 -0.39 0.88
outer loop
vertex -43 22 238
vertex -6 48 238
vertex -52 34 246
endloop
endfacet
facet normal 0.51 -0.73 0.46
outer loop
vertex -43 22 238
vertex -1 42 223
vertex -6 48 238
endloop
endfacet
facet normal 0.51 -0.72 0.47
outer loop
vertex -39 15 223
vertex -1 42 223
vertex -43 22 238
endloop
endfacet
facet normal 0.57 -0.81 -0.13
outer loop
vertex -39 15 223
vertex -2 43 212
vertex -1 42 223
endloop
endfacet
facet normal 0.57 -0.81 -0.13
outer loop
vertex -40 16 212
vertex -2 43 212
vertex -39 15 223
endloop
endfacet
facet normal 0.54 -0.76 -0.36
outer loop
vertex -40 16 212
vertex -16 63 148
vertex -2 43 212
endloop
endfacet
facet normal 0.53 -0.77 -0.37
outer loop
vertex -54 37 148
vertex -16 63 148
vertex -40 16 212
endloop
endfacet
facet normal 0.53 -0.78 0.33
outer loop
vertex -54 37 148
vertex -12 58 130
vertex -16 63 148
endloop
endfacet
facet normal 0.53 -0.78 0.33
outer loop
vertex -50 32 130
vertex -12 58 130
vertex -54 37 148
endloop
endfacet
facet normal 0.42 -0.62 0.67
outer loop
vertex -50 32 130
vertex -8 51 121
vertex -12 58 130
endloop
endfacet
facet normal 0.42 -0.59 0.69
outer loop
vertex -45 25 121
vertex -8 51 121
vertex -50 32 130
endloop
endfacet
facet normal 0.57 -0.81 0.13
outer loop
vertex -45 25 121
vertex -6 49 100
vertex -8 51 121
endloop
endfacet
facet normal 0.56 -0.82 0.1
outer loop
vertex -44 23 100
vertex -6 49 100
vertex -45 25 121
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -44 23 100
vertex -25 76 100
vertex -6 49 100
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -63 49 100
vertex -25 76 100
vertex -44 23 100
endloop
endfacet
facet normal -0.54 0.77 -0.35
outer loop
vertex -62 49 110
vertex -32 86 145
vertex -25 75 110
endloop
endfacet
facet normal -0.54 0.77 -0.34
outer loop
vertex -70 59 145
vertex -32 86 145
vertex -62 49 110
endloop
endfacet
facet normal -0.58 0.81 0.081
outer loop
vertex -63 49 100
vertex -25 75 110
vertex -25 76 100
endloop
endfacet
facet normal -0.57 0.82 0.057
outer loop
vertex -62 49 110
vertex -25 75 110
vertex -63 49 100
endloop
endfacet
facet normal -0.83 -0.55 0
outer loop
vertex -7 51 59
vertex -5 48 70
vertex -7 51 121
endloop
endfacet
facet normal -0.81 -0.58 0
outer loop
vertex -7 51 59
vertex -7 51 121
vertex -12 58 130
endloop
endfacet
facet normal -0.83 -0.55 -0.0039
outer loop
vertex -7 51 59
vertex -12 58 130
vertex -18 67 130
endloop
endfacet
facet normal -0.79 -0.61 0.016
outer loop
vertex -7 51 59
vertex -18 67 130
vertex -22 72 125
endloop
endfacet
facet normal -0.82 -0.57 -0.0072
outer loop
vertex -7 51 59
vertex -22 72 125
vertex -24 75 118
endloop
endfacet
facet normal -0.81 -0.58 0.0042
outer loop
vertex -7 51 59
vertex -24 75 118
vertex -25 76 64
endloop
endfacet
facet normal -0.82 -0.57 -0.063
outer loop
vertex -7 51 59
vertex -25 76 64
vertex -20 70 54
endloop
endfacet
facet normal -0.82 -0.57 -0.028
outer loop
vertex -7 51 59
vertex -20 70 54
vertex -13 60 52
endloop
endfacet
facet normal 0.83 0.55 0
outer loop
vertex -3 54 121
vertex -1 51 70
vertex -3 54 59
endloop
endfacet
facet normal 0.81 0.58 0
outer loop
vertex -8 61 130
vertex -3 54 121
vertex -3 54 59
endloop
endfacet
facet normal 0.83 0.55 0.0039
outer loop
vertex -14 70 130
vertex -8 61 130
vertex -3 54 59
endloop
endfacet
facet normal 0.79 0.61 -0.016
outer loop
vertex -18 75 125
vertex -14 70 130
vertex -3 54 59
endloop
endfacet
facet normal 0.82 0.57 0.0072
outer loop
vertex -20 78 118
vertex -18 75 125
vertex -3 54 59
endloop
endfacet
facet normal 0.81 0.58 -0.0042
outer loop
vertex -21 79 64
vertex -20 78 118
vertex -3 54 59
endloop
endfacet
facet normal 0.82 0.57 0.063
outer loop
vertex -16 73 54
vertex -21 79 64
vertex -3 54 59
endloop
endfacet
facet normal 0.82 0.57 0.028
outer loop
vertex -9 63 52
vertex -16 73 54
vertex -3 54 59
endloop
endfacet
facet normal 0.33 -0.44 -0.84
outer loop
vertex -7 51 59
vertex -9 63 52
vertex -3 54 59
endloop
endfacet
facet normal 0.33 -0.44 -0.84
outer loop
vertex -13 60 52
vertex -9 63 52
vertex -7 51 59
endloop
endfacet
facet normal -0.097 0.13 -0.99
outer loop
vertex -13 60 52
vertex -16 73 54
vertex -9 63 52
endloop
endfacet
facet normal -0.097 0.13 -0.99
outer loop
vertex -20 70 54
vertex -16 73 54
vertex -13 60 52
endloop
endfacet
facet normal -0.47 0.63 -0.62
outer loop
vertex -20 70 54
vertex -21 79 64
vertex -16 73 54
endloop
endfacet
facet normal -0.47 0.63 -0.62
outer loop
vertex -25 76 64
vertex -21 79 64
vertex -20 70 54
endloop
endfacet
facet normal -0.6 0.8 0.026
outer loop
vertex -25 76 64
vertex -20 78 118
vertex -21 79 64
endloop
endfacet
facet normal -0.6 0.8 0.026
outer loop
vertex -24 75 118
vertex -20 78 118
vertex -25 76 64
endloop
endfacet
facet normal -0.53 0.71 0.46
outer loop
vertex -24 75 118
vertex -18 75 125
vertex -20 78 118
endloop
endfacet
facet normal -0.53 0.71 0.46
outer loop
vertex -22 72 125
vertex -18 75 125
vertex -24 75 118
endloop
endfacet
facet normal -0.37 0.49 0.79
outer loop
vertex -22 72 125
vertex -14 70 130
vertex -18 75 125
endloop
endfacet
facet normal -0.37 0.49 0.79
outer loop
vertex -18 67 130
vertex -14 70 130
vertex -22 72 125
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -18 67 130
vertex -8 61 130
vertex -14 70 130
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -12 58 130
vertex -8 61 130
vertex -18 67 130
endloop
endfacet
facet normal 0.43 -0.58 0.69
outer loop
vertex -12 58 130
vertex -3 54 121
vertex -8 61 130
endloop
endfacet
facet normal 0.43 -0.58 0.69
outer loop
vertex -7 51 121
vertex -3 54 121
vertex -12 58 130
endloop
endfacet
facet normal 0.57 -0.76 -0.31
outer loop
vertex -5 48 70
vertex -3 54 59
vertex -1 51 70
endloop
endfacet
facet normal 0.57 -0.76 -0.31
outer loop
vertex -7 51 59
vertex -3 54 59
vertex -5 48 70
endloop
endfacet
facet normal 0.6 -0.8 0.07
outer loop
vertex -7 51 121
vertex -1 51 70
vertex -3 54 121
endloop
endfacet
facet normal 0.6 -0.8 0.07
outer loop
vertex -5 48 70
vertex -1 51 70
vertex -7 51 121
endloop
endfacet
facet normal -0.73 -0.69 0.011
outer loop
vertex -50 21 59
vertex -47 18 70
vertex -50 22 121
endloop
endfacet
facet normal -0.83 -0.56 0.0091
outer loop
vertex -50 21 59
vertex -50 22 121
vertex -54 28 130
endloop
endfacet
facet normal -0.79 -0.61 0.016
outer loop
vertex -50 21 59
vertex -54 28 130
vertex -61 37 130
endloop
endfacet
facet normal -0.83 -0.56 -0.0033
outer loop
vertex -50 21 59
vertex -61 37 130
vertex -65 43 125
endloop
endfacet
facet normal -0.86 -0.51 -0.024
outer loop
vertex -50 21 59
vertex -65 43 125
vertex -66 45 118
endloop
endfacet
facet normal -0.84 -0.55 -0.0047
outer loop
vertex -50 21 59
vertex -66 45 118
vertex -67 47 64
endloop
endfacet
facet normal -0.83 -0.55 0.055
outer loop
vertex -50 21 59
vertex -67 47 64
vertex -63 40 54
endloop
endfacet
facet normal -0.82 -0.57 -0.028
outer loop
vertex -50 21 59
vertex -63 40 54
vertex -56 30 52
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex -46 24 121
vertex -43 21 70
vertex -46 24 59
endloop
endfacet
facet normal 0.87 0.5 0
outer loop
vertex -50 31 130
vertex -46 24 121
vertex -46 24 59
endloop
endfacet
facet normal 0.79 0.61 -0.016
outer loop
vertex -57 40 130
vertex -50 31 130
vertex -46 24 59
endloop
endfacet
facet normal 0.85 0.52 0.014
outer loop
vertex -60 45 125
vertex -57 40 130
vertex -46 24 59
endloop
endfacet
facet normal 0.83 0.55 0
outer loop
vertex -62 48 118
vertex -60 45 125
vertex -46 24 59
endloop
endfacet
facet normal 0.83 0.56 -0.0049
outer loop
vertex -63 49 64
vertex -62 48 118
vertex -46 24 59
endloop
endfacet
facet normal 0.83 0.56 -0.0075
outer loop
vertex -59 43 54
vertex -63 49 64
vertex -46 24 59
endloop
endfacet
facet normal 0.82 0.57 0.028
outer loop
vertex -52 33 52
vertex -59 43 54
vertex -46 24 59
endloop
endfacet
facet normal 0.33 -0.44 -0.84
outer loop
vertex -50 21 59
vertex -52 33 52
vertex -46 24 59
endloop
endfacet
facet normal 0.33 -0.44 -0.84
outer loop
vertex -56 30 52
vertex -52 33 52
vertex -50 21 59
endloop
endfacet
facet normal -0.097 0.13 -0.99
outer loop
vertex -56 30 52
vertex -59 43 54
vertex -52 33 52
endloop
endfacet
facet normal -0.097 0.13 -0.99
outer loop
vertex -63 40 54
vertex -59 43 54
vertex -56 30 52
endloop
endfacet
facet normal -0.49 0.65 -0.58
outer loop
vertex -63 40 54
vertex -63 49 64
vertex -59 43 54
endloop
endfacet
facet normal -0.35 0.7 -0.63
outer loop
vertex -67 47 64
vertex -63 49 64
vertex -63 40 54
endloop
endfacet
facet normal -0.45 0.89 0.025
outer loop
vertex -67 47 64
vertex -62 48 118
vertex -63 49 64
endloop
endfacet
facet normal -0.6 0.8 0.041
outer loop
vertex -66 45 118
vertex -62 48 118
vertex -67 47 64
endloop
endfacet
facet normal -0.53 0.71 0.46
outer loop
vertex -66 45 118
vertex -60 45 125
vertex -62 48 118
endloop
endfacet
facet normal -0.35 0.88 0.3
outer loop
vertex -65 43 125
vertex -60 45 125
vertex -66 45 118
endloop
endfacet
facet normal -0.24 0.61 0.75
outer loop
vertex -65 43 125
vertex -57 40 130
vertex -60 45 125
endloop
endfacet
facet normal -0.34 0.46 0.82
outer loop
vertex -61 37 130
vertex -57 40 130
vertex -65 43 125
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -61 37 130
vertex -50 31 130
vertex -57 40 130
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -54 28 130
vertex -50 31 130
vertex -61 37 130
endloop
endfacet
facet normal 0.45 -0.6 0.66
outer loop
vertex -54 28 130
vertex -46 24 121
vertex -50 31 130
endloop
endfacet
facet normal 0.35 -0.7 0.62
outer loop
vertex -50 22 121
vertex -46 24 121
vertex -54 28 130
endloop
endfacet
facet normal 0.56 -0.75 -0.36
outer loop
vertex -47 18 70
vertex -46 24 59
vertex -43 21 70
endloop
endfacet
facet normal 0.56 -0.75 -0.36
outer loop
vertex -50 21 59
vertex -46 24 59
vertex -47 18 70
endloop
endfacet
facet normal 0.45 -0.89 0.079
outer loop
vertex -50 22 121
vertex -43 21 70
vertex -46 24 121
endloop
endfacet
facet normal 0.6 -0.8 0.098
outer loop
vertex -47 18 70
vertex -43 21 70
vertex -50 22 121
endloop
endfacet
facet normal -0.82 -0.57 -0.0026
outer loop
vertex -65 43 124
vertex -67 46 100
vertex -49 20 100
endloop
endfacet
facet normal -0.83 -0.56 -0.013
outer loop
vertex -65 43 124
vertex -49 20 100
vertex -50 21 120
endloop
endfacet
facet normal -0.83 -0.56 0.0095
outer loop
vertex -65 43 124
vertex -50 21 120
vertex -54 27 129
endloop
endfacet
facet normal -0.83 -0.56 0.027
outer loop
vertex -65 43 124
vertex -54 27 129
vertex -58 33 131
endloop
endfacet
facet normal -0.84 -0.54 0.076
outer loop
vertex -65 43 124
vertex -58 33 131
vertex -62 39 129
endloop
endfacet
facet normal 0.83 0.55 0.035
outer loop
vertex -2 52 100
vertex -20 79 100
vertex -19 76 124
endloop
endfacet
facet normal 0.81 0.59 -0.019
outer loop
vertex -3 54 120
vertex -2 52 100
vertex -19 76 124
endloop
endfacet
facet normal 0.8 0.59 -0.037
outer loop
vertex -7 60 129
vertex -3 54 120
vertex -19 76 124
endloop
endfacet
facet normal 0.78 0.62 0.1
outer loop
vertex -12 66 131
vertex -7 60 129
vertex -19 76 124
endloop
endfacet
facet normal 0.84 0.54 -0.076
outer loop
vertex -16 72 129
vertex -12 66 131
vertex -19 76 124
endloop
endfacet
facet normal -0.41 0.57 0.71
outer loop
vertex -65 43 124
vertex -16 72 129
vertex -19 76 124
endloop
endfacet
facet normal -0.41 0.57 0.71
outer loop
vertex -62 39 129
vertex -16 72 129
vertex -65 43 124
endloop
endfacet
facet normal -0.16 0.22 0.96
outer loop
vertex -62 39 129
vertex -12 66 131
vertex -16 72 129
endloop
endfacet
facet normal -0.16 0.22 0.96
outer loop
vertex -58 33 131
vertex -12 66 131
vertex -62 39 129
endloop
endfacet
facet normal 0.14 -0.2 0.97
outer loop
vertex -58 33 131
vertex -7 60 129
vertex -12 66 131
endloop
endfacet
facet normal 0.15 -0.22 0.96
outer loop
vertex -54 27 129
vertex -7 60 129
vertex -58 33 131
endloop
endfacet
facet normal 0.45 -0.64 0.63
outer loop
vertex -54 27 129
vertex -3 54 120
vertex -7 60 129
endloop
endfacet
facet normal 0.45 -0.64 0.63
outer loop
vertex -50 21 120
vertex -3 54 120
vertex -54 27 129
endloop
endfacet
facet normal 0.57 -0.81 0.11
outer loop
vertex -50 21 120
vertex -2 52 100
vertex -3 54 120
endloop
endfacet
facet normal 0.56 -0.82 0.069
outer loop
vertex -49 20 100
vertex -2 52 100
vertex -50 21 120
endloop
endfacet
facet normal -0.57 0.81 0.13
outer loop
vertex -67 46 100
vertex -19 76 124
vertex -20 79 100
endloop
endfacet
facet normal -0.58 0.8 0.15
outer loop
vertex -65 43 124
vertex -19 76 124
vertex -67 46 100
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -49 20 100
vertex -20 79 100
vertex -2 52 100
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -67 46 100
vertex -20 79 100
vertex -49 20 100
endloop
endfacet
facet normal -0.82 -0.52 0.22
outer loop
vertex -56 27 226
vertex -59 33 229
vertex -63 38 226
endloop
endfacet
facet normal -0.84 -0.53 0.1
outer loop
vertex -56 27 226
vertex -63 38 226
vertex -65 40 220
endloop
endfacet
facet normal -0.8 -0.59 -0.071
outer loop
vertex -56 27 226
vertex -65 40 220
vertex -63 38 214
endloop
endfacet
facet normal -0.8 -0.59 -0.077
outer loop
vertex -56 27 226
vertex -63 38 214
vertex -59 33 211
endloop
endfacet
facet normal -0.89 -0.45 0
outer loop
vertex -56 27 226
vertex -59 33 211
vertex -56 27 214
endloop
endfacet
facet normal -0.71 -0.71 0
outer loop
vertex -56 27 226
vertex -56 27 214
vertex -54 25 220
endloop
endfacet
facet normal 0.81 0.57 -0.14
outer loop
vertex -14 72 226
vertex -10 67 229
vertex -7 62 226
endloop
endfacet
facet normal 0.82 0.57 0.055
outer loop
vertex -15 74 220
vertex -14 72 226
vertex -7 62 226
endloop
endfacet
facet normal 0.84 0.54 -0.04
outer loop
vertex -14 72 214
vertex -15 74 220
vertex -7 62 226
endloop
endfacet
facet normal 0.79 0.61 0.044
outer loop
vertex -10 67 211
vertex -14 72 214
vertex -7 62 226
endloop
endfacet
facet normal 0.86 0.51 0
outer loop
vertex -7 62 214
vertex -10 67 211
vertex -7 62 226
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex -5 60 220
vertex -7 62 214
vertex -7 62 226
endloop
endfacet
facet normal 0.53 -0.74 0.42
outer loop
vertex -56 27 226
vertex -5 60 220
vertex -7 62 226
endloop
endfacet
facet normal 0.53 -0.74 0.42
outer loop
vertex -54 25 220
vertex -5 60 220
vertex -56 27 226
endloop
endfacet
facet normal 0.53 -0.74 -0.42
outer loop
vertex -54 25 220
vertex -7 62 214
vertex -5 60 220
endloop
endfacet
facet normal 0.53 -0.74 -0.42
outer loop
vertex -56 27 214
vertex -7 62 214
vertex -54 25 220
endloop
endfacet
facet normal 0.27 -0.37 -0.89
outer loop
vertex -56 27 214
vertex -10 67 211
vertex -7 62 214
endloop
endfacet
facet normal 0.23 -0.34 -0.91
outer loop
vertex -59 33 211
vertex -10 67 211
vertex -56 27 214
endloop
endfacet
facet normal -0.24 0.35 -0.91
outer loop
vertex -59 33 211
vertex -14 72 214
vertex -10 67 211
endloop
endfacet
facet normal -0.24 0.35 -0.91
outer loop
vertex -63 38 214
vertex -14 72 214
vertex -59 33 211
endloop
endfacet
facet normal -0.53 0.77 -0.35
outer loop
vertex -63 38 214
vertex -15 74 220
vertex -14 72 214
endloop
endfacet
facet normal -0.51 0.75 -0.42
outer loop
vertex -65 40 220
vertex -15 74 220
vertex -63 38 214
endloop
endfacet
facet normal -0.53 0.78 0.35
outer loop
vertex -65 40 220
vertex -14 72 226
vertex -15 74 220
endloop
endfacet
facet normal -0.52 0.75 0.42
outer loop
vertex -63 38 226
vertex -14 72 226
vertex -65 40 220
endloop
endfacet
facet normal 0.26 -0.38 0.89
outer loop
vertex -59 33 229
vertex -7 62 226
vertex -10 67 229
endloop
endfacet
facet normal 0.24 -0.34 0.91
outer loop
vertex -56 27 226
vertex -7 62 226
vertex -59 33 229
endloop
endfacet
facet normal -0.24 0.35 0.91
outer loop
vertex -63 38 226
vertex -10 67 229
vertex -14 72 226
endloop
endfacet
facet normal -0.24 0.35 0.91
outer loop
vertex -59 33 229
vertex -10 67 229
vertex -63 38 226
endloop
endfacet
facet normal -0.81 -0.58 0.02
outer loop
vertex -33 7 170
vertex 6 -49 113
vertex 11 -56 111
endloop
endfacet
facet normal -0.83 -0.56 -0.014
outer loop
vertex -33 7 170
vertex 11 -56 111
vertex 15 -62 117
endloop
endfacet
facet normal -0.82 -0.58 0.015
outer loop
vertex -33 7 170
vertex 15 -62 117
vertex 22 -71 149
endloop
endfacet
facet normal -0.82 -0.58 0.0066
outer loop
vertex -33 7 170
vertex 22 -71 149
vertex 20 -68 164
endloop
endfacet
facet normal -0.82 -0.57 -0.039
outer loop
vertex -33 7 170
vertex 20 -68 164
vertex 14 -60 172
endloop
endfacet
facet normal -0.82 -0.57 0.0071
outer loop
vertex -33 7 170
vertex 14 -60 172
vertex -23 -7 191
endloop
endfacet
facet normal -0.83 -0.56 0.021
outer loop
vertex -33 7 170
vertex -23 -7 191
vertex -24 -5 205
endloop
endfacet
facet normal -0.81 -0.59 0.0075
outer loop
vertex -33 7 170
vertex -24 -5 205
vertex -34 9 218
endloop
endfacet
facet normal -0.81 -0.58 0
outer loop
vertex -34 9 218
vertex -44 23 191
vertex -39 16 187
endloop
endfacet
facet normal -0.83 -0.56 0.0062
outer loop
vertex -34 9 218
vertex -39 16 187
vertex -33 7 170
endloop
endfacet
facet normal 0.85 0.51 0.099
outer loop
vertex 49 -30 111
vertex 44 -22 113
vertex 4 34 170
endloop
endfacet
facet normal 0.82 0.57 0.016
outer loop
vertex 53 -36 117
vertex 49 -30 111
vertex 4 34 170
endloop
endfacet
facet normal 0.82 0.57 0.0063
outer loop
vertex 59 -45 149
vertex 53 -36 117
vertex 4 34 170
endloop
endfacet
facet normal 0.82 0.57 -0.0051
outer loop
vertex 57 -42 164
vertex 59 -45 149
vertex 4 34 170
endloop
endfacet
facet normal 0.82 0.57 -0.064
outer loop
vertex 52 -34 172
vertex 57 -42 164
vertex 4 34 170
endloop
endfacet
facet normal 0.82 0.58 -0.016
outer loop
vertex 15 19 191
vertex 52 -34 172
vertex 4 34 170
endloop
endfacet
facet normal 0.79 0.61 0.025
outer loop
vertex 13 21 205
vertex 15 19 191
vertex 4 34 170
endloop
endfacet
facet normal 0.82 0.58 0.005
outer loop
vertex 3 35 218
vertex 13 21 205
vertex 4 34 170
endloop
endfacet
facet normal 0.83 0.55 0.0077
outer loop
vertex -2 43 187
vertex -6 49 191
vertex 3 35 218
endloop
endfacet
facet normal 0.84 0.55 0.0061
outer loop
vertex 4 34 170
vertex -2 43 187
vertex 3 35 218
endloop
endfacet
facet normal -0.5 0.68 -0.54
outer loop
vertex -33 7 170
vertex -2 43 187
vertex 4 34 170
endloop
endfacet
facet normal -0.5 0.68 -0.54
outer loop
vertex -39 16 187
vertex -2 43 187
vertex -33 7 170
endloop
endfacet
facet normal -0.29 0.39 -0.87
outer loop
vertex -39 16 187
vertex -6 49 191
vertex -2 43 187
endloop
endfacet
facet normal -0.24 0.35 -0.91
outer loop
vertex -44 23 191
vertex -6 49 191
vertex -39 16 187
endloop
endfacet
facet normal -0.48 0.7 0.52
outer loop
vertex -44 23 191
vertex 3 35 218
vertex -6 49 191
endloop
endfacet
facet normal -0.48 0.69 0.54
outer loop
vertex -34 9 218
vertex 3 35 218
vertex -44 23 191
endloop
endfacet
facet normal 0.35 -0.49 0.8
outer loop
vertex -34 9 218
vertex 13 21 205
vertex 3 35 218
endloop
endfacet
facet normal 0.35 -0.49 0.8
outer loop
vertex -24 -5 205
vertex 13 21 205
vertex -34 9 218
endloop
endfacet
facet normal 0.56 -0.8 0.2
outer loop
vertex -24 -5 205
vertex 15 19 191
vertex 13 21 205
endloop
endfacet
facet normal 0.56 -0.82 0.16
outer loop
vertex -23 -7 191
vertex 15 19 191
vertex -24 -5 205
endloop
endfacet
facet normal 0.16 -0.23 0.96
outer loop
vertex -23 -7 191
vertex 52 -34 172
vertex 15 19 191
endloop
endfacet
facet normal 0.16 -0.23 0.96
outer loop
vertex 14 -60 172
vertex 52 -34 172
vertex -23 -7 191
endloop
endfacet
facet normal 0.37 -0.53 0.76
outer loop
vertex 14 -60 172
vertex 57 -42 164
vertex 52 -34 172
endloop
endfacet
facet normal 0.36 -0.51 0.78
outer loop
vertex 20 -68 164
vertex 57 -42 164
vertex 14 -60 172
endloop
endfacet
facet normal 0.56 -0.8 0.23
outer loop
vertex 20 -68 164
vertex 59 -45 149
vertex 57 -42 164
endloop
endfacet
facet normal 0.56 -0.8 0.23
outer loop
vertex 22 -71 149
vertex 59 -45 149
vertex 20 -68 164
endloop
endfacet
facet normal 0.54 -0.78 -0.32
outer loop
vertex 22 -71 149
vertex 53 -36 117
vertex 59 -45 149
endloop
endfacet
facet normal 0.53 -0.78 -0.34
outer loop
vertex 15 -62 117
vertex 53 -36 117
vertex 22 -71 149
endloop
endfacet
facet normal 0.36 -0.53 -0.77
outer loop
vertex 15 -62 117
vertex 49 -30 111
vertex 53 -36 117
endloop
endfacet
facet normal 0.36 -0.53 -0.77
outer loop
vertex 11 -56 111
vertex 49 -30 111
vertex 15 -62 117
endloop
endfacet
facet normal -0.37 0.52 -0.77
outer loop
vertex 6 -49 113
vertex 4 34 170
vertex 44 -22 113
endloop
endfacet
facet normal -0.38 0.52 -0.77
outer loop
vertex -33 7 170
vertex 4 34 170
vertex 6 -49 113
endloop
endfacet
facet normal -0.12 0.17 -0.98
outer loop
vertex 11 -56 111
vertex 44 -22 113
vertex 49 -30 111
endloop
endfacet
facet normal -0.13 0.18 -0.97
outer loop
vertex 6 -49 113
vertex 44 -22 113
vertex 11 -56 111
endloop
endfacet
facet normal -0.82 -0.57 0.017
outer loop
vertex -25 77 214
vertex -21 71 205
vertex 5 33 181
endloop
endfacet
facet normal -0.8 -0.6 0.071
outer loop
vertex -25 77 214
vertex 5 33 181
vertex 12 24 184
endloop
endfacet
facet normal -0.83 -0.56 -0.034
outer loop
vertex -25 77 214
vertex 12 24 184
vertex 15 19 193
endloop
endfacet
facet normal -0.81 -0.58 0.073
outer loop
vertex -25 77 214
vertex 15 19 193
vertex 15 20 201
endloop
endfacet
facet normal -0.83 -0.55 -0.14
outer loop
vertex -25 77 214
vertex 15 20 201
vertex 12 23 207
endloop
endfacet
facet normal -0.83 -0.56 -0.02
outer loop
vertex -25 77 214
vertex 12 23 207
vertex -14 60 238
endloop
endfacet
facet normal -0.82 -0.58 -0.036
outer loop
vertex -25 77 214
vertex -14 60 238
vertex -21 70 236
endloop
endfacet
facet normal -0.87 -0.5 0
outer loop
vertex -25 77 214
vertex -21 70 236
vertex -25 77 226
endloop
endfacet
facet normal 0.82 0.57 -0.017
outer loop
vertex 9 36 181
vertex -17 74 205
vertex -21 80 214
endloop
endfacet
facet normal 0.8 0.6 -0.071
outer loop
vertex 16 27 184
vertex 9 36 181
vertex -21 80 214
endloop
endfacet
facet normal 0.83 0.56 0.034
outer loop
vertex 19 22 193
vertex 16 27 184
vertex -21 80 214
endloop
endfacet
facet normal 0.82 0.57 0
outer loop
vertex 19 22 201
vertex 19 22 193
vertex -21 80 214
endloop
endfacet
facet normal 0.8 0.58 -0.12
outer loop
vertex 17 26 207
vertex 19 22 201
vertex -21 80 214
endloop
endfacet
facet normal 0.82 0.57 0.03
outer loop
vertex -10 63 238
vertex 17 26 207
vertex -21 80 214
endloop
endfacet
facet normal 0.86 0.51 -0.033
outer loop
vertex -16 73 236
vertex -10 63 238
vertex -21 80 214
endloop
endfacet
facet normal 0.81 0.58 0
outer loop
vertex -21 80 226
vertex -16 73 236
vertex -21 80 214
endloop
endfacet
facet normal -0.6 0.8 0
outer loop
vertex -25 77 214
vertex -21 80 226
vertex -21 80 214
endloop
endfacet
facet normal -0.6 0.8 0
outer loop
vertex -25 77 226
vertex -21 80 226
vertex -25 77 214
endloop
endfacet
facet normal -0.45 0.61 0.65
outer loop
vertex -25 77 226
vertex -16 73 236
vertex -21 80 226
endloop
endfacet
facet normal -0.4 0.67 0.63
outer loop
vertex -21 70 236
vertex -16 73 236
vertex -25 77 226
endloop
endfacet
facet normal -0.087 0.14 0.99
outer loop
vertex -21 70 236
vertex -10 63 238
vertex -16 73 236
endloop
endfacet
facet normal -0.097 0.13 0.99
outer loop
vertex -14 60 238
vertex -10 63 238
vertex -21 70 236
endloop
endfacet
facet normal 0.34 -0.45 0.83
outer loop
vertex -14 60 238
vertex 17 26 207
vertex -10 63 238
endloop
endfacet
facet normal 0.29 -0.49 0.82
outer loop
vertex 12 23 207
vertex 17 26 207
vertex -14 60 238
endloop
endfacet
facet normal 0.41 -0.69 0.6
outer loop
vertex 12 23 207
vertex 19 22 201
vertex 17 26 207
endloop
endfacet
facet normal 0.37 -0.74 0.56
outer loop
vertex 15 20 201
vertex 19 22 201
vertex 12 23 207
endloop
endfacet
facet normal 0.45 -0.89 0
outer loop
vertex 15 20 201
vertex 19 22 193
vertex 19 22 201
endloop
endfacet
facet normal 0.6 -0.8 0.1
outer loop
vertex 15 19 193
vertex 19 22 193
vertex 15 20 201
endloop
endfacet
facet normal 0.5 -0.67 -0.54
outer loop
vertex 15 19 193
vertex 16 27 184
vertex 19 22 193
endloop
endfacet
facet normal 0.5 -0.67 -0.54
outer loop
vertex 12 24 184
vertex 16 27 184
vertex 15 19 193
endloop
endfacet
facet normal 0.15 -0.2 -0.97
outer loop
vertex 12 24 184
vertex 9 36 181
vertex 16 27 184
endloop
endfacet
facet normal 0.15 -0.2 -0.97
outer loop
vertex 5 33 181
vertex 9 36 181
vertex 12 24 184
endloop
endfacet
facet normal -0.47 0.62 -0.62
outer loop
vertex -21 71 205
vertex -21 80 214
vertex -17 74 205
endloop
endfacet
facet normal -0.47 0.62 -0.62
outer loop
vertex -25 77 214
vertex -21 80 214
vertex -21 71 205
endloop
endfacet
facet normal -0.28 0.37 -0.89
outer loop
vertex 5 33 181
vertex -17 74 205
vertex 9 36 181
endloop
endfacet
facet normal -0.28 0.37 -0.89
outer loop
vertex -21 71 205
vertex -17 74 205
vertex 5 33 181
endloop
endfacet
facet normal -0.79 -0.61 0.058
outer loop
vertex -68 47 214
vertex -64 41 205
vertex -37 4 181
endloop
endfacet
facet normal -0.84 -0.53 -0.095
outer loop
vertex -68 47 214
vertex -37 4 181
vertex -31 -6 184
endloop
endfacet
facet normal -0.81 -0.59 0.035
outer loop
vertex -68 47 214
vertex -31 -6 184
vertex -27 -11 193
endloop
endfacet
facet normal -0.82 -0.57 -0.032
outer loop
vertex -68 47 214
vertex -27 -11 193
vertex -28 -10 201
endloop
endfacet
facet normal -0.82 -0.58 0.016
outer loop
vertex -68 47 214
vertex -28 -10 201
vertex -30 -7 207
endloop
endfacet
facet normal -0.82 -0.58 0.023
outer loop
vertex -68 47 214
vertex -30 -7 207
vertex -56 31 238
endloop
endfacet
facet normal -0.79 -0.62 -0.017
outer loop
vertex -68 47 214
vertex -56 31 238
vertex -63 40 236
endloop
endfacet
facet normal -0.81 -0.58 0
outer loop
vertex -68 47 214
vertex -63 40 236
vertex -68 47 226
endloop
endfacet
facet normal 0.79 0.61 -0.058
outer loop
vertex -33 7 181
vertex -60 44 205
vertex -64 50 214
endloop
endfacet
facet normal 0.84 0.53 0.095
outer loop
vertex -27 -3 184
vertex -33 7 181
vertex -64 50 214
endloop
endfacet
facet normal 0.81 0.59 -0.035
outer loop
vertex -23 -8 193
vertex -27 -3 184
vertex -64 50 214
endloop
endfacet
facet normal 0.82 0.57 0.032
outer loop
vertex -24 -7 201
vertex -23 -8 193
vertex -64 50 214
endloop
endfacet
facet normal 0.82 0.58 -0.016
outer loop
vertex -26 -4 207
vertex -24 -7 201
vertex -64 50 214
endloop
endfacet
facet normal 0.82 0.58 -0.023
outer loop
vertex -52 34 238
vertex -26 -4 207
vertex -64 50 214
endloop
endfacet
facet normal 0.79 0.62 0.017
outer loop
vertex -59 43 236
vertex -52 34 238
vertex -64 50 214
endloop
endfacet
facet normal 0.81 0.58 0
outer loop
vertex -64 50 226
vertex -59 43 236
vertex -64 50 214
endloop
endfacet
facet normal -0.6 0.8 0
outer loop
vertex -68 47 214
vertex -64 50 226
vertex -64 50 214
endloop
endfacet
facet normal -0.6 0.8 0
outer loop
vertex -68 47 226
vertex -64 50 226
vertex -68 47 214
endloop
endfacet
facet normal -0.45 0.61 0.65
outer loop
vertex -68 47 226
vertex -59 43 236
vertex -64 50 226
endloop
endfacet
facet normal -0.45 0.61 0.65
outer loop
vertex -63 40 236
vertex -59 43 236
vertex -68 47 226
endloop
endfacet
facet normal -0.1 0.14 0.98
outer loop
vertex -63 40 236
vertex -52 34 238
vertex -59 43 236
endloop
endfacet
facet normal -0.1 0.14 0.98
outer loop
vertex -56 31 238
vertex -52 34 238
vertex -63 40 236
endloop
endfacet
facet normal 0.34 -0.45 0.83
outer loop
vertex -56 31 238
vertex -26 -4 207
vertex -52 34 238
endloop
endfacet
facet normal 0.34 -0.45 0.83
outer loop
vertex -30 -7 207
vertex -26 -4 207
vertex -56 31 238
endloop
endfacet
facet normal 0.51 -0.69 0.51
outer loop
vertex -30 -7 207
vertex -24 -7 201
vertex -26 -4 207
endloop
endfacet
facet normal 0.51 -0.69 0.51
outer loop
vertex -28 -10 201
vertex -24 -7 201
vertex -30 -7 207
endloop
endfacet
facet normal 0.59 -0.79 0.17
outer loop
vertex -28 -10 201
vertex -23 -8 193
vertex -24 -7 201
endloop
endfacet
facet normal 0.59 -0.79 0.17
outer loop
vertex -27 -11 193
vertex -23 -8 193
vertex -28 -10 201
endloop
endfacet
facet normal 0.49 -0.65 -0.58
outer loop
vertex -27 -11 193
vertex -27 -3 184
vertex -23 -8 193
endloop
endfacet
facet normal 0.49 -0.65 -0.58
outer loop
vertex -31 -6 184
vertex -27 -3 184
vertex -27 -11 193
endloop
endfacet
facet normal 0.15 -0.2 -0.97
outer loop
vertex -31 -6 184
vertex -33 7 181
vertex -27 -3 184
endloop
endfacet
facet normal 0.15 -0.2 -0.97
outer loop
vertex -37 4 181
vertex -33 7 181
vertex -31 -6 184
endloop
endfacet
facet normal -0.47 0.62 -0.62
outer loop
vertex -64 41 205
vertex -64 50 214
vertex -60 44 205
endloop
endfacet
facet normal -0.47 0.62 -0.62
outer loop
vertex -68 47 214
vertex -64 50 214
vertex -64 41 205
endloop
endfacet
facet normal -0.28 0.37 -0.89
outer loop
vertex -37 4 181
vertex -60 44 205
vertex -33 7 181
endloop
endfacet
facet normal -0.28 0.37 -0.89
outer loop
vertex -64 41 205
vertex -60 44 205
vertex -37 4 181
endloop
endfacet
facet normal -0.82 -0.57 0.0013
outer loop
vertex -28 -10 203
vertex -39 6 218
vertex -48 19 191
endloop
endfacet
facet normal -0.83 -0.56 0.018
outer loop
vertex -28 -10 203
vertex -48 19 191
vertex -38 4 181
endloop
endfacet
facet normal -0.78 -0.62 -0.037
outer loop
vertex -28 -10 203
vertex -38 4 181
vertex -31 -5 183
endloop
endfacet
facet normal -0.76 -0.64 -0.046
outer loop
vertex -28 -10 203
vertex -31 -5 183
vertex -28 -9 189
endloop
endfacet
facet normal -0.83 -0.55 -0.04
outer loop
vertex -28 -10 203
vertex -28 -9 189
vertex -27 -11 196
endloop
endfacet
facet normal 0.81 0.59 0.0053
outer loop
vertex -2 52 191
vertex 8 38 218
vertex 19 23 203
endloop
endfacet
facet normal 0.81 0.59 0.0069
outer loop
vertex 9 37 181
vertex -2 52 191
vertex 19 23 203
endloop
endfacet
facet normal 0.83 0.55 -0.029
outer loop
vertex 15 28 183
vertex 9 37 181
vertex 19 23 203
endloop
endfacet
facet normal 0.89 0.46 -0.063
outer loop
vertex 18 23 189
vertex 15 28 183
vertex 19 23 203
endloop
endfacet
facet normal 0.55 0.83 -0.04
outer loop
vertex 20 22 196
vertex 18 23 189
vertex 19 23 203
endloop
endfacet
facet normal 0.56 -0.8 0.2
outer loop
vertex -28 -10 203
vertex 20 22 196
vertex 19 23 203
endloop
endfacet
facet normal 0.56 -0.8 0.2
outer loop
vertex -27 -11 196
vertex 20 22 196
vertex -28 -10 203
endloop
endfacet
facet normal 0.55 -0.79 -0.27
outer loop
vertex -27 -11 196
vertex 18 23 189
vertex 20 22 196
endloop
endfacet
facet normal 0.54 -0.78 -0.3
outer loop
vertex -28 -9 189
vertex 18 23 189
vertex -27 -11 196
endloop
endfacet
facet normal 0.41 -0.59 -0.7
outer loop
vertex -28 -9 189
vertex 15 28 183
vertex 18 23 189
endloop
endfacet
facet normal 0.45 -0.62 -0.64
outer loop
vertex -31 -5 183
vertex 15 28 183
vertex -28 -9 189
endloop
endfacet
facet normal 0.11 -0.15 -0.98
outer loop
vertex -31 -5 183
vertex 9 37 181
vertex 15 28 183
endloop
endfacet
facet normal 0.099 -0.14 -0.98
outer loop
vertex -38 4 181
vertex 9 37 181
vertex -31 -5 183
endloop
endfacet
facet normal -0.27 0.39 -0.88
outer loop
vertex -38 4 181
vertex -2 52 191
vertex 9 37 181
endloop
endfacet
facet normal -0.28 0.39 -0.87
outer loop
vertex -48 19 191
vertex -2 52 191
vertex -38 4 181
endloop
endfacet
facet normal 0.35 -0.52 0.78
outer loop
vertex -39 6 218
vertex 19 23 203
vertex 8 38 218
endloop
endfacet
facet normal 0.35 -0.5 0.79
outer loop
vertex -28 -10 203
vertex 19 23 203
vertex -39 6 218
endloop
endfacet
facet normal -0.49 0.69 0.54
outer loop
vertex -48 19 191
vertex 8 38 218
vertex -2 52 191
endloop
endfacet
facet normal -0.49 0.71 0.51
outer loop
vertex -39 6 218
vertex 8 38 218
vertex -48 19 191
endloop
endfacet
facet normal -0.65 -0.75 -0.11
outer loop
vertex 5 -60 143
vertex 9 -64 147
vertex 9 -65 154
endloop
endfacet
facet normal -0.81 -0.59 0.026
outer loop
vertex 5 -60 143
vertex 9 -65 154
vertex 7 -62 160
endloop
endfacet
facet normal -0.83 -0.56 0.032
outer loop
vertex 5 -60 143
vertex 7 -62 160
vertex 3 -56 161
endloop
endfacet
facet normal -0.82 -0.58 0.037
outer loop
vertex 5 -60 143
vertex 3 -56 161
vertex 0 -52 157
endloop
endfacet
facet normal -0.82 -0.57 0.035
outer loop
vertex 5 -60 143
vertex 0 -52 157
vertex -1 -51 150
endloop
endfacet
facet normal -0.83 -0.55 0
outer loop
vertex 5 -60 143
vertex -1 -51 150
vertex 1 -54 144
endloop
endfacet
facet normal 0.74 0.67 0.095
outer loop
vertex 58 -31 154
vertex 58 -30 147
vertex 54 -25 143
endloop
endfacet
facet normal 0.83 0.55 0
outer loop
vertex 56 -28 160
vertex 58 -31 154
vertex 54 -25 143
endloop
endfacet
facet normal 0.83 0.55 0
outer loop
vertex 52 -22 161
vertex 56 -28 160
vertex 54 -25 143
endloop
endfacet
facet normal 0.85 0.52 0.0084
outer loop
vertex 49 -17 157
vertex 52 -22 161
vertex 54 -25 143
endloop
endfacet
facet normal 0.75 0.65 -0.11
outer loop
vertex 48 -17 150
vertex 49 -17 157
vertex 54 -25 143
endloop
endfacet
facet normal 0.86 0.48 0.19
outer loop
vertex 51 -20 144
vertex 48 -17 150
vertex 54 -25 143
endloop
endfacet
facet normal -0.099 0.14 -0.99
outer loop
vertex 5 -60 143
vertex 51 -20 144
vertex 54 -25 143
endloop
endfacet
facet normal -0.077 0.11 -0.99
outer loop
vertex 1 -54 144
vertex 51 -20 144
vertex 5 -60 143
endloop
endfacet
facet normal -0.46 0.68 -0.57
outer loop
vertex 1 -54 144
vertex 48 -17 150
vertex 51 -20 144
endloop
endfacet
facet normal -0.49 0.7 -0.52
outer loop
vertex -1 -51 150
vertex 48 -17 150
vertex 1 -54 144
endloop
endfacet
facet normal -0.57 0.82 0.081
outer loop
vertex -1 -51 150
vertex 49 -17 157
vertex 48 -17 150
endloop
endfacet
facet normal -0.57 0.8 0.2
outer loop
vertex 0 -52 157
vertex 49 -17 157
vertex -1 -51 150
endloop
endfacet
facet normal -0.33 0.46 0.82
outer loop
vertex 0 -52 157
vertex 52 -22 161
vertex 49 -17 157
endloop
endfacet
facet normal -0.36 0.51 0.78
outer loop
vertex 3 -56 161
vertex 52 -22 161
vertex 0 -52 157
endloop
endfacet
facet normal 0.078 -0.11 0.99
outer loop
vertex 3 -56 161
vertex 56 -28 160
vertex 52 -22 161
endloop
endfacet
facet normal 0.078 -0.11 0.99
outer loop
vertex 7 -62 160
vertex 56 -28 160
vertex 3 -56 161
endloop
endfacet
facet normal 0.49 -0.7 0.52
outer loop
vertex 7 -62 160
vertex 58 -31 154
vertex 56 -28 160
endloop
endfacet
facet normal 0.49 -0.7 0.52
outer loop
vertex 9 -65 154
vertex 58 -31 154
vertex 7 -62 160
endloop
endfacet
facet normal 0.3 -0.44 -0.85
outer loop
vertex 9 -64 147
vertex 54 -25 143
vertex 58 -30 147
endloop
endfacet
facet normal 0.34 -0.47 -0.81
outer loop
vertex 5 -60 143
vertex 54 -25 143
vertex 9 -64 147
endloop
endfacet
facet normal 0.57 -0.82 -0.12
outer loop
vertex 9 -65 154
vertex 58 -30 147
vertex 58 -31 154
endloop
endfacet
facet normal 0.57 -0.82 -0.12
outer loop
vertex 9 -64 147
vertex 58 -30 147
vertex 9 -65 154
endloop
endfacet
facet normal -0.78 -0.62 0
outer loop
vertex 39 -15 156
vertex 39 -15 147
vertex 43 -20 139
endloop
endfacet
facet normal -0.86 -0.52 -0.049
outer loop
vertex 39 -15 156
vertex 43 -20 139
vertex 48 -28 136
endloop
endfacet
facet normal -0.82 -0.58 0.0066
outer loop
vertex 39 -15 156
vertex 48 -28 136
vertex 65 -52 147
endloop
endfacet
facet normal -0.82 -0.58 0.01
outer loop
vertex 39 -15 156
vertex 65 -52 147
vertex 59 -43 175
endloop
endfacet
facet normal -0.82 -0.57 0.022
outer loop
vertex 39 -15 156
vertex 59 -43 175
vertex 42 -19 164
endloop
endfacet
facet normal 0.78 0.62 0
outer loop
vertex 47 -17 139
vertex 43 -12 147
vertex 43 -12 156
endloop
endfacet
facet normal 0.86 0.52 0.049
outer loop
vertex 52 -25 136
vertex 47 -17 139
vertex 43 -12 156
endloop
endfacet
facet normal 0.82 0.58 -0.0066
outer loop
vertex 69 -49 147
vertex 52 -25 136
vertex 43 -12 156
endloop
endfacet
facet normal 0.82 0.58 -0.01
outer loop
vertex 63 -40 175
vertex 69 -49 147
vertex 43 -12 156
endloop
endfacet
facet normal 0.82 0.57 -0.022
outer loop
vertex 46 -16 164
vertex 63 -40 175
vertex 43 -12 156
endloop
endfacet
facet normal -0.47 0.62 -0.62
outer loop
vertex 43 -20 139
vertex 43 -12 147
vertex 47 -17 139
endloop
endfacet
facet normal -0.47 0.62 -0.62
outer loop
vertex 39 -15 147
vertex 43 -12 147
vertex 43 -20 139
endloop
endfacet
facet normal -0.18 0.24 -0.95
outer loop
vertex 48 -28 136
vertex 47 -17 139
vertex 52 -25 136
endloop
endfacet
facet normal -0.18 0.24 -0.95
outer loop
vertex 43 -20 139
vertex 47 -17 139
vertex 48 -28 136
endloop
endfacet
facet normal 0.21 -0.28 -0.94
outer loop
vertex 65 -52 147
vertex 52 -25 136
vertex 69 -49 147
endloop
endfacet
facet normal 0.21 -0.28 -0.94
outer loop
vertex 48 -28 136
vertex 52 -25 136
vertex 65 -52 147
endloop
endfacet
facet normal 0.56 -0.75 0.36
outer loop
vertex 59 -43 175
vertex 69 -49 147
vertex 63 -40 175
endloop
endfacet
facet normal 0.56 -0.75 0.36
outer loop
vertex 65 -52 147
vertex 69 -49 147
vertex 59 -43 175
endloop
endfacet
facet normal -0.21 0.28 0.94
outer loop
vertex 42 -19 164
vertex 63 -40 175
vertex 46 -16 164
endloop
endfacet
facet normal -0.21 0.28 0.94
outer loop
vertex 59 -43 175
vertex 63 -40 175
vertex 42 -19 164
endloop
endfacet
facet normal -0.6 0.8 0
outer loop
vertex 39 -15 147
vertex 43 -12 156
vertex 43 -12 147
endloop
endfacet
facet normal -0.6 0.8 0
outer loop
vertex 39 -15 156
vertex 43 -12 156
vertex 39 -15 147
endloop
endfacet
facet normal -0.51 0.68 0.53
outer loop
vertex 39 -15 156
vertex 46 -16 164
vertex 43 -12 156
endloop
endfacet
facet normal -0.51 0.68 0.53
outer loop
vertex 42 -19 164
vertex 46 -16 164
vertex 39 -15 156
endloop
endfacet
facet normal -0.92 -0.39 -0.1
outer loop
vertex -4 -45 156
vertex -3 -45 147
vertex 0 -50 139
endloop
endfacet
facet normal -0.8 -0.6 -0.013
outer loop
vertex -4 -45 156
vertex 0 -50 139
vertex 6 -58 136
endloop
endfacet
facet normal -0.82 -0.57 -0.042
outer loop
vertex -4 -45 156
vertex 6 -58 136
vertex 22 -82 147
endloop
endfacet
facet normal -0.82 -0.58 0.01
outer loop
vertex -4 -45 156
vertex 22 -82 147
vertex 16 -73 175
endloop
endfacet
facet normal -0.85 -0.49 0.18
outer loop
vertex -4 -45 156
vertex 16 -73 175
vertex 0 -49 164
endloop
endfacet
facet normal 0.86 0.51 0
outer loop
vertex 4 -47 139
vertex 1 -42 147
vertex 1 -42 156
endloop
endfacet
facet normal 0.79 0.61 -0.039
outer loop
vertex 10 -55 136
vertex 4 -47 139
vertex 1 -42 156
endloop
endfacet
facet normal 0.83 0.56 0.011
outer loop
vertex 26 -79 147
vertex 10 -55 136
vertex 1 -42 156
endloop
endfacet
facet normal 0.83 0.56 -0.0026
outer loop
vertex 20 -70 175
vertex 26 -79 147
vertex 1 -42 156
endloop
endfacet
facet normal 0.84 0.54 -0.045
outer loop
vertex 4 -46 164
vertex 20 -70 175
vertex 1 -42 156
endloop
endfacet
facet normal -0.49 0.65 -0.59
outer loop
vertex 0 -50 139
vertex 1 -42 147
vertex 4 -47 139
endloop
endfacet
facet normal -0.49 0.65 -0.59
outer loop
vertex -3 -45 147
vertex 1 -42 147
vertex 0 -50 139
endloop
endfacet
facet normal -0.17 0.23 -0.96
outer loop
vertex 6 -58 136
vertex 4 -47 139
vertex 10 -55 136
endloop
endfacet
facet normal -0.17 0.23 -0.96
outer loop
vertex 0 -50 139
vertex 4 -47 139
vertex 6 -58 136
endloop
endfacet
facet normal 0.21 -0.29 -0.93
outer loop
vertex 22 -82 147
vertex 10 -55 136
vertex 26 -79 147
endloop
endfacet
facet normal 0.21 -0.29 -0.93
outer loop
vertex 6 -58 136
vertex 10 -55 136
vertex 22 -82 147
endloop
endfacet
facet normal 0.56 -0.75 0.36
outer loop
vertex 16 -73 175
vertex 26 -79 147
vertex 20 -70 175
endloop
endfacet
facet normal 0.56 -0.75 0.36
outer loop
vertex 22 -82 147
vertex 26 -79 147
vertex 16 -73 175
endloop
endfacet
facet normal -0.21 0.29 0.93
outer loop
vertex 0 -49 164
vertex 20 -70 175
vertex 4 -46 164
endloop
endfacet
facet normal -0.21 0.29 0.93
outer loop
vertex 16 -73 175
vertex 20 -70 175
vertex 0 -49 164
endloop
endfacet
facet normal -0.6 0.8 0
outer loop
vertex -3 -45 147
vertex 1 -42 156
vertex 1 -42 147
endloop
endfacet
facet normal -0.51 0.86 -0.057
outer loop
vertex -4 -45 156
vertex 1 -42 156
vertex -3 -45 147
endloop
endfacet
facet normal -0.44 0.73 0.53
outer loop
vertex -4 -45 156
vertex 4 -46 164
vertex 1 -42 156
endloop
endfacet
facet normal -0.49 0.66 0.57
outer loop
vertex 0 -49 164
vertex 4 -46 164
vertex -4 -45 156
endloop
endfacet
facet normal 0.55 -0.8 0.23
outer loop
vertex 15 -126 74
vertex 21 -123 70
vertex 109 -62 70
endloop
endfacet
facet normal 0.54 -0.77 0.34
outer loop
vertex 10 -117 102
vertex 15 -126 74
vertex 109 -62 70
endloop
endfacet
facet normal 0.54 -0.77 0.35
outer loop
vertex 13 -114 104
vertex 10 -117 102
vertex 109 -62 70
endloop
endfacet
facet normal 0.54 -0.72 0.43
outer loop
vertex 33 -99 104
vertex 13 -114 104
vertex 109 -62 70
endloop
endfacet
facet normal 0.53 -0.78 0.33
outer loop
vertex 18 -78 177
vertex 33 -99 104
vertex 109 -62 70
endloop
endfacet
facet normal 0.51 -0.74 0.44
outer loop
vertex -4 -90 182
vertex -2 -91 178
vertex 18 -78 177
endloop
endfacet
facet normal 0.51 -0.81 0.3
outer loop
vertex -6 -85 199
vertex -4 -90 182
vertex 18 -78 177
endloop
endfacet
facet normal 0.54 -0.77 0.34
outer loop
vertex -3 -82 201
vertex -6 -85 199
vertex 18 -78 177
endloop
endfacet
facet normal 0.53 -0.78 0.34
outer loop
vertex 13 -71 201
vertex -3 -82 201
vertex 18 -78 177
endloop
endfacet
facet normal 0.67 -0.67 0.33
outer loop
vertex 15 -67 205
vertex 13 -71 201
vertex 18 -78 177
endloop
endfacet
facet normal 0.53 -0.77 0.36
outer loop
vertex 58 -37 205
vertex 15 -67 205
vertex 18 -78 177
endloop
endfacet
facet normal 0.54 -0.77 0.35
outer loop
vertex 62 -36 201
vertex 58 -37 205
vertex 18 -78 177
endloop
endfacet
facet normal 0.54 -0.77 0.35
outer loop
vertex 81 -23 200
vertex 62 -36 201
vertex 18 -78 177
endloop
endfacet
facet normal 0.52 -0.76 0.39
outer loop
vertex 84 -23 196
vertex 81 -23 200
vertex 18 -78 177
endloop
endfacet
facet normal 0.54 -0.77 0.34
outer loop
vertex 86 -29 179
vertex 84 -23 196
vertex 18 -78 177
endloop
endfacet
facet normal 0.57 -0.8 0.17
outer loop
vertex 67 -43 177
vertex 86 -29 179
vertex 18 -78 177
endloop
endfacet
facet normal 0.55 -0.76 0.34
outer loop
vertex 82 -65 104
vertex 67 -43 177
vertex 18 -78 177
endloop
endfacet
facet normal 0.54 -0.78 0.31
outer loop
vertex 106 -49 102
vertex 102 -51 104
vertex 82 -65 104
endloop
endfacet
facet normal 0.54 -0.77 0.34
outer loop
vertex 112 -58 72
vertex 106 -49 102
vertex 82 -65 104
endloop
endfacet
facet normal 0.61 -0.67 0.42
outer loop
vertex 109 -62 70
vertex 112 -58 72
vertex 82 -65 104
endloop
endfacet
facet normal 0.65 -0.6 0.46
outer loop
vertex 18 -78 177
vertex 109 -62 70
vertex 82 -65 104
endloop
endfacet
facet normal -0.54 0.77 -0.34
outer loop
vertex 106 -58 68
vertex 18 -120 68
vertex 12 -122 73
endloop
endfacet
facet normal -0.54 0.76 -0.35
outer loop
vertex 106 -58 68
vertex 12 -122 73
vertex 7 -113 100
endloop
endfacet
facet normal -0.53 0.8 -0.27
outer loop
vertex 106 -58 68
vertex 7 -113 100
vertex 10 -110 103
endloop
endfacet
facet normal -0.54 0.77 -0.34
outer loop
vertex 106 -58 68
vertex 10 -110 103
vertex 30 -96 103
endloop
endfacet
facet normal -0.54 0.77 -0.35
outer loop
vertex 106 -58 68
vertex 30 -96 103
vertex 15 -74 175
endloop
endfacet
facet normal -0.56 0.78 -0.28
outer loop
vertex 15 -74 175
vertex -4 -87 177
vertex -6 -87 181
endloop
endfacet
facet normal -0.56 0.73 -0.38
outer loop
vertex 15 -74 175
vertex -6 -87 181
vertex -9 -81 197
endloop
endfacet
facet normal -0.54 0.77 -0.34
outer loop
vertex 15 -74 175
vertex -9 -81 197
vertex -6 -78 199
endloop
endfacet
facet normal -0.53 0.78 -0.34
outer loop
vertex 15 -74 175
vertex -6 -78 199
vertex 10 -67 199
endloop
endfacet
facet normal -0.56 0.76 -0.34
outer loop
vertex 15 -74 175
vertex 10 -67 199
vertex 13 -63 203
endloop
endfacet
facet normal -0.55 0.77 -0.34
outer loop
vertex 15 -74 175
vertex 13 -63 203
vertex 55 -33 203
endloop
endfacet
facet normal -0.54 0.77 -0.35
outer loop
vertex 15 -74 175
vertex 55 -33 203
vertex 59 -32 199
endloop
endfacet
facet normal -0.5 0.76 -0.41
outer loop
vertex 15 -74 175
vertex 59 -32 199
vertex 78 -20 198
endloop
endfacet
facet normal -0.51 0.77 -0.39
outer loop
vertex 15 -74 175
vertex 78 -20 198
vertex 81 -20 194
endloop
endfacet
facet normal -0.54 0.77 -0.34
outer loop
vertex 15 -74 175
vertex 81 -20 194
vertex 83 -26 177
endloop
endfacet
facet normal -0.54 0.78 -0.32
outer loop
vertex 15 -74 175
vertex 83 -26 177
vertex 64 -40 175
endloop
endfacet
facet normal -0.54 0.77 -0.34
outer loop
vertex 15 -74 175
vertex 64 -40 175
vertex 79 -61 103
endloop
endfacet
facet normal -0.55 0.83 0
outer loop
vertex 79 -61 103
vertex 100 -47 103
vertex 103 -45 101
endloop
endfacet
facet normal -0.54 0.77 -0.34
outer loop
vertex 79 -61 103
vertex 103 -45 101
vertex 110 -54 70
endloop
endfacet
facet normal -0.56 0.74 -0.37
outer loop
vertex 79 -61 103
vertex 110 -54 70
vertex 106 -58 68
endloop
endfacet
facet normal -0.58 0.72 -0.39
outer loop
vertex 79 -61 103
vertex 106 -58 68
vertex 15 -74 175
endloop
endfacet
facet normal -0.44 -0.51 -0.74
outer loop
vertex 12 -122 73
vertex 18 -120 68
vertex 15 -126 74
endloop
endfacet
facet normal -0.16 -0.66 -0.74
outer loop
vertex 15 -126 74
vertex 18 -120 68
vertex 21 -123 70
endloop
endfacet
facet normal -0.81 -0.58 0.045
outer loop
vertex 7 -113 100
vertex 12 -122 73
vertex 10 -117 102
endloop
endfacet
facet normal -0.8 -0.59 0.047
outer loop
vertex 10 -117 102
vertex 12 -122 73
vertex 15 -126 74
endloop
endfacet
facet normal -0.57 -0.23 0.79
outer loop
vertex 10 -110 103
vertex 7 -113 100
vertex 13 -114 104
endloop
endfacet
facet normal -0.55 0 0.83
outer loop
vertex 13 -114 104
vertex 7 -113 100
vertex 10 -117 102
endloop
endfacet
facet normal -0.13 0.19 0.97
outer loop
vertex 30 -96 103
vertex 10 -110 103
vertex 33 -99 104
endloop
endfacet
facet normal -0.12 0.16 0.98
outer loop
vertex 33 -99 104
vertex 10 -110 103
vertex 13 -114 104
endloop
endfacet
facet normal -0.8 -0.6 0.015
outer loop
vertex 15 -74 175
vertex 30 -96 103
vertex 18 -78 177
endloop
endfacet
facet normal -0.71 -0.7 0.054
outer loop
vertex 18 -78 177
vertex 30 -96 103
vertex 33 -99 104
endloop
endfacet
facet normal 0.048 -0.22 -0.97
outer loop
vertex -4 -87 177
vertex 15 -74 175
vertex -2 -91 178
endloop
endfacet
facet normal 0.17 -0.33 -0.93
outer loop
vertex -2 -91 178
vertex 15 -74 175
vertex 18 -78 177
endloop
endfacet
facet normal -0.72 -0.6 -0.36
outer loop
vertex -6 -87 181
vertex -4 -87 177
vertex -4 -90 182
endloop
endfacet
facet normal -0.82 -0.49 -0.29
outer loop
vertex -4 -90 182
vertex -4 -87 177
vertex -2 -91 178
endloop
endfacet
facet normal -0.81 -0.58 0.064
outer loop
vertex -9 -81 197
vertex -6 -87 181
vertex -6 -85 199
endloop
endfacet
facet normal -0.84 -0.54 0.06
outer loop
vertex -6 -85 199
vertex -6 -87 181
vertex -4 -90 182
endloop
endfacet
facet normal -0.55 0 0.83
outer loop
vertex -6 -78 199
vertex -9 -81 197
vertex -3 -82 201
endloop
endfacet
facet normal -0.55 0 0.83
outer loop
vertex -3 -82 201
vertex -9 -81 197
vertex -6 -85 199
endloop
endfacet
facet normal -0.21 0.31 0.93
outer loop
vertex 10 -67 199
vertex -6 -78 199
vertex 13 -71 201
endloop
endfacet
facet normal -0.21 0.31 0.93
outer loop
vertex 13 -71 201
vertex -6 -78 199
vertex -3 -82 201
endloop
endfacet
facet normal -0.77 -0.064 0.64
outer loop
vertex 13 -63 203
vertex 10 -67 199
vertex 15 -67 205
endloop
endfacet
facet normal -0.74 -0.25 0.62
outer loop
vertex 15 -67 205
vertex 10 -67 199
vertex 13 -71 201
endloop
endfacet
facet normal -0.22 0.3 0.93
outer loop
vertex 55 -33 203
vertex 13 -63 203
vertex 58 -37 205
endloop
endfacet
facet normal -0.24 0.34 0.91
outer loop
vertex 58 -37 205
vertex 13 -63 203
vertex 15 -67 205
endloop
endfacet
facet normal 0.45 0.65 0.61
outer loop
vertex 59 -32 199
vertex 55 -33 203
vertex 62 -36 201
endloop
endfacet
facet normal 0.45 0.65 0.61
outer loop
vertex 62 -36 201
vertex 55 -33 203
vertex 58 -37 205
endloop
endfacet
facet normal -0.2 0.4 0.9
outer loop
vertex 78 -20 198
vertex 59 -32 199
vertex 81 -23 200
endloop
endfacet
facet normal -0.18 0.33 0.93
outer loop
vertex 81 -23 200
vertex 59 -32 199
vertex 62 -36 201
endloop
endfacet
facet normal 0.51 0.77 0.38
outer loop
vertex 81 -20 194
vertex 78 -20 198
vertex 84 -23 196
endloop
endfacet
facet normal 0.51 0.77 0.38
outer loop
vertex 84 -23 196
vertex 78 -20 198
vertex 81 -23 200
endloop
endfacet
facet normal 0.75 0.65 -0.14
outer loop
vertex 83 -26 177
vertex 81 -20 194
vertex 86 -29 179
endloop
endfacet
facet normal 0.75 0.65 -0.14
outer loop
vertex 86 -29 179
vertex 81 -20 194
vertex 84 -23 196
endloop
endfacet
facet normal 0.31 -0.29 -0.9
outer loop
vertex 64 -40 175
vertex 83 -26 177
vertex 67 -43 177
endloop
endfacet
facet normal 0.31 -0.29 -0.9
outer loop
vertex 67 -43 177
vertex 83 -26 177
vertex 86 -29 179
endloop
endfacet
facet normal 0.8 0.6 -0.0078
outer loop
vertex 79 -61 103
vertex 64 -40 175
vertex 82 -65 104
endloop
endfacet
facet normal 0.72 0.69 -0.058
outer loop
vertex 82 -65 104
vertex 64 -40 175
vertex 67 -43 177
endloop
endfacet
facet normal -0.12 0.18 0.98
outer loop
vertex 100 -47 103
vertex 79 -61 103
vertex 102 -51 104
endloop
endfacet
facet normal -0.11 0.16 0.98
outer loop
vertex 102 -51 104
vertex 79 -61 103
vertex 82 -65 104
endloop
endfacet
facet normal 0.29 0.43 0.86
outer loop
vertex 103 -45 101
vertex 100 -47 103
vertex 106 -49 102
endloop
endfacet
facet normal 0.27 0.36 0.89
outer loop
vertex 106 -49 102
vertex 100 -47 103
vertex 102 -51 104
endloop
endfacet
facet normal 0.88 0.47 0.062
outer loop
vertex 110 -54 70
vertex 103 -45 101
vertex 112 -58 72
endloop
endfacet
facet normal 0.8 0.6 -0.019
outer loop
vertex 112 -58 72
vertex 103 -45 101
vertex 106 -49 102
endloop
endfacet
facet normal 0.25 -0.35 -0.9
outer loop
vertex 18 -120 68
vertex 106 -58 68
vertex 21 -123 70
endloop
endfacet
facet normal 0.21 -0.31 -0.93
outer loop
vertex 21 -123 70
vertex 106 -58 68
vertex 109 -62 70
endloop
endfacet
facet normal 0.5 -0.062 -0.87
outer loop
vertex 106 -58 68
vertex 110 -54 70
vertex 109 -62 70
endloop
endfacet
facet normal 0.62 -0.078 -0.78
outer loop
vertex 109 -62 70
vertex 110 -54 70
vertex 112 -58 72
endloop
endfacet
facet normal -0.84 -0.54 -0.018
outer loop
vertex 23 -78 97
vertex 28 -85 73
vertex 32 -91 66
endloop
endfacet
facet normal -0.82 -0.57 0
outer loop
vertex 23 -78 97
vertex 32 -91 66
vertex 41 -104 69
endloop
endfacet
facet normal -0.82 -0.57 0.0018
outer loop
vertex 23 -78 97
vertex 41 -104 69
vertex 30 -88 122
endloop
endfacet
facet normal -0.91 -0.41 0.091
outer loop
vertex 23 -78 97
vertex 30 -88 122
vertex 29 -86 121
endloop
endfacet
facet normal 0.74 0.67 -0.044
outer loop
vertex 75 -61 66
vertex 70 -55 73
vertex 66 -49 97
endloop
endfacet
facet normal 0.82 0.57 0.017
outer loop
vertex 84 -74 69
vertex 75 -61 66
vertex 66 -49 97
endloop
endfacet
facet normal 0.81 0.58 0.0045
outer loop
vertex 73 -59 122
vertex 84 -74 69
vertex 66 -49 97
endloop
endfacet
facet normal 0.83 0.55 -0.013
outer loop
vertex 71 -56 121
vertex 73 -59 122
vertex 66 -49 97
endloop
endfacet
facet normal -0.38 0.55 -0.74
outer loop
vertex 32 -91 66
vertex 70 -55 73
vertex 75 -61 66
endloop
endfacet
facet normal -0.4 0.57 -0.72
outer loop
vertex 28 -85 73
vertex 70 -55 73
vertex 32 -91 66
endloop
endfacet
facet normal 0.11 -0.15 -0.98
outer loop
vertex 41 -104 69
vertex 75 -61 66
vertex 84 -74 69
endloop
endfacet
facet normal 0.11 -0.15 -0.98
outer loop
vertex 32 -91 66
vertex 75 -61 66
vertex 41 -104 69
endloop
endfacet
facet normal 0.53 -0.78 0.33
outer loop
vertex 30 -88 122
vertex 84 -74 69
vertex 73 -59 122
endloop
endfacet
facet normal 0.54 -0.77 0.34
outer loop
vertex 41 -104 69
vertex 84 -74 69
vertex 30 -88 122
endloop
endfacet
facet normal -0.16 0.22 0.96
outer loop
vertex 29 -86 121
vertex 73 -59 122
vertex 71 -56 121
endloop
endfacet
facet normal -0.23 0.34 0.91
outer loop
vertex 30 -88 122
vertex 73 -59 122
vertex 29 -86 121
endloop
endfacet
facet normal -0.56 0.78 -0.29
outer loop
vertex 28 -85 73
vertex 66 -49 97
vertex 70 -55 73
endloop
endfacet
facet normal -0.53 0.78 -0.34
outer loop
vertex 23 -78 97
vertex 66 -49 97
vertex 28 -85 73
endloop
endfacet
facet normal -0.53 0.78 0.34
outer loop
vertex 23 -78 97
vertex 71 -56 121
vertex 66 -49 97
endloop
endfacet
facet normal -0.54 0.75 0.38
outer loop
vertex 29 -86 121
vertex 71 -56 121
vertex 23 -78 97
endloop
endfacet
facet normal -0.79 -0.61 -0.047
outer loop
vertex 26 -141 80
vertex 12 -122 72
vertex 13 -123 68
endloop
endfacet
facet normal -0.8 -0.59 -0.019
outer loop
vertex 26 -141 80
vertex 13 -123 68
vertex 29 -145 78
endloop
endfacet
facet normal -0.81 -0.58 -0.058
outer loop
vertex 26 -141 80
vertex 29 -145 78
vertex 27 -143 86
endloop
endfacet
facet normal -0.82 -0.57 -0.051
outer loop
vertex 26 -141 80
vertex 27 -143 86
vertex 25 -140 85
endloop
endfacet
facet normal 0.81 0.58 0.058
outer loop
vertex 46 -100 68
vertex 45 -99 72
vertex 58 -118 80
endloop
endfacet
facet normal 0.85 0.53 -0.053
outer loop
vertex 61 -123 78
vertex 46 -100 68
vertex 58 -118 80
endloop
endfacet
facet normal 0.84 0.54 -0.098
outer loop
vertex 60 -120 86
vertex 61 -123 78
vertex 58 -118 80
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex 57 -117 85
vertex 60 -120 86
vertex 58 -118 80
endloop
endfacet
facet normal -0.54 0.77 -0.33
outer loop
vertex 13 -123 68
vertex 45 -99 72
vertex 46 -100 68
endloop
endfacet
facet normal -0.54 0.77 -0.33
outer loop
vertex 12 -122 72
vertex 45 -99 72
vertex 13 -123 68
endloop
endfacet
facet normal 0.19 -0.28 -0.94
outer loop
vertex 29 -145 78
vertex 46 -100 68
vertex 61 -123 78
endloop
endfacet
facet normal 0.2 -0.28 -0.94
outer loop
vertex 13 -123 68
vertex 46 -100 68
vertex 29 -145 78
endloop
endfacet
facet normal 0.53 -0.77 0.35
outer loop
vertex 27 -143 86
vertex 61 -123 78
vertex 60 -120 86
endloop
endfacet
facet normal 0.54 -0.78 0.33
outer loop
vertex 29 -145 78
vertex 61 -123 78
vertex 27 -143 86
endloop
endfacet
facet normal -0.14 0.19 0.97
outer loop
vertex 25 -140 85
vertex 60 -120 86
vertex 57 -117 85
endloop
endfacet
facet normal -0.15 0.22 0.96
outer loop
vertex 27 -143 86
vertex 60 -120 86
vertex 25 -140 85
endloop
endfacet
facet normal -0.19 0.27 0.94
outer loop
vertex 12 -122 72
vertex 58 -118 80
vertex 45 -99 72
endloop
endfacet
facet normal -0.19 0.26 0.95
outer loop
vertex 26 -141 80
vertex 58 -118 80
vertex 12 -122 72
endloop
endfacet
facet normal -0.56 0.78 -0.27
outer loop
vertex 26 -141 80
vertex 57 -117 85
vertex 58 -118 80
endloop
endfacet
facet normal -0.56 0.78 -0.27
outer loop
vertex 25 -140 85
vertex 57 -117 85
vertex 26 -141 80
endloop
endfacet
facet normal -0.82 -0.57 0.045
outer loop
vertex -18 -23 346
vertex -17 -25 339
vertex -12 -32 342
endloop
endfacet
facet normal -0.82 -0.57 0.066
outer loop
vertex -18 -23 346
vertex -12 -32 342
vertex -1 -48 339
endloop
endfacet
facet normal -0.81 -0.58 0.079
outer loop
vertex -18 -23 346
vertex -1 -48 339
vertex 1 -50 345
endloop
endfacet
facet normal -0.82 -0.58 -0.013
outer loop
vertex -18 -23 346
vertex 1 -50 345
vertex -2 -46 357
endloop
endfacet
facet normal 0.8 0.6 0.058
outer loop
vertex 0 -24 342
vertex -5 -17 339
vertex -7 -15 346
endloop
endfacet
facet normal 0.81 0.51 0.29
outer loop
vertex 11 -40 339
vertex 0 -24 342
vertex -7 -15 346
endloop
endfacet
facet normal 0.82 0.57 0.055
outer loop
vertex 12 -42 345
vertex 11 -40 339
vertex -7 -15 346
endloop
endfacet
facet normal 0.82 0.58 -0.056
outer loop
vertex 10 -38 357
vertex 12 -42 345
vertex -7 -15 346
endloop
endfacet
facet normal 0.18 -0.27 -0.94
outer loop
vertex -12 -32 342
vertex -5 -17 339
vertex 0 -24 342
endloop
endfacet
facet normal 0.18 -0.27 -0.94
outer loop
vertex -17 -25 339
vertex -5 -17 339
vertex -12 -32 342
endloop
endfacet
facet normal -0.085 0.13 -0.99
outer loop
vertex -1 -48 339
vertex 0 -24 342
vertex 11 -40 339
endloop
endfacet
facet normal -0.085 0.13 -0.99
outer loop
vertex -12 -32 342
vertex 0 -24 342
vertex -1 -48 339
endloop
endfacet
facet normal 0.55 -0.76 -0.35
outer loop
vertex 1 -50 345
vertex 11 -40 339
vertex 12 -42 345
endloop
endfacet
facet normal 0.5 -0.76 -0.42
outer loop
vertex -1 -48 339
vertex 11 -40 339
vertex 1 -50 345
endloop
endfacet
facet normal 0.52 -0.78 0.35
outer loop
vertex -2 -46 357
vertex 12 -42 345
vertex 10 -38 357
endloop
endfacet
facet normal 0.54 -0.75 0.38
outer loop
vertex 1 -50 345
vertex 12 -42 345
vertex -2 -46 357
endloop
endfacet
facet normal -0.52 0.77 -0.37
outer loop
vertex -17 -25 339
vertex -7 -15 346
vertex -5 -17 339
endloop
endfacet
facet normal -0.56 0.77 -0.3
outer loop
vertex -18 -23 346
vertex -7 -15 346
vertex -17 -25 339
endloop
endfacet
facet normal -0.21 0.29 0.93
outer loop
vertex -18 -23 346
vertex 10 -38 357
vertex -7 -15 346
endloop
endfacet
facet normal -0.2 0.3 0.93
outer loop
vertex -2 -46 357
vertex 10 -38 357
vertex -18 -23 346
endloop
endfacet
facet normal -0.84 -0.52 0.13
outer loop
vertex 91 -95 80
vertex 78 -76 72
vertex 78 -77 68
endloop
endfacet
facet normal -0.84 -0.54 0.096
outer loop
vertex 91 -95 80
vertex 78 -77 68
vertex 94 -100 78
endloop
endfacet
facet normal -0.86 -0.51 -0.025
outer loop
vertex 91 -95 80
vertex 94 -100 78
vertex 92 -97 86
endloop
endfacet
facet normal -0.82 -0.57 -0.051
outer loop
vertex 91 -95 80
vertex 92 -97 86
vertex 90 -94 85
endloop
endfacet
facet normal 0.79 0.61 0.047
outer loop
vertex 111 -54 68
vertex 110 -53 72
vertex 124 -72 80
endloop
endfacet
facet normal 0.84 0.54 -0.096
outer loop
vertex 127 -77 78
vertex 111 -54 68
vertex 124 -72 80
endloop
endfacet
facet normal 0.86 0.51 0.025
outer loop
vertex 125 -74 86
vertex 127 -77 78
vertex 124 -72 80
endloop
endfacet
facet normal 0.82 0.57 0.051
outer loop
vertex 123 -71 85
vertex 125 -74 86
vertex 124 -72 80
endloop
endfacet
facet normal -0.54 0.77 -0.33
outer loop
vertex 78 -77 68
vertex 110 -53 72
vertex 111 -54 68
endloop
endfacet
facet normal -0.57 0.8 -0.2
outer loop
vertex 78 -76 72
vertex 110 -53 72
vertex 78 -77 68
endloop
endfacet
facet normal 0.19 -0.28 -0.94
outer loop
vertex 94 -100 78
vertex 111 -54 68
vertex 127 -77 78
endloop
endfacet
facet normal 0.19 -0.28 -0.94
outer loop
vertex 78 -77 68
vertex 111 -54 68
vertex 94 -100 78
endloop
endfacet
facet normal 0.52 -0.75 0.41
outer loop
vertex 92 -97 86
vertex 127 -77 78
vertex 125 -74 86
endloop
endfacet
facet normal 0.52 -0.75 0.41
outer loop
vertex 94 -100 78
vertex 127 -77 78
vertex 92 -97 86
endloop
endfacet
facet normal -0.15 0.22 0.96
outer loop
vertex 90 -94 85
vertex 125 -74 86
vertex 123 -71 85
endloop
endfacet
facet normal -0.15 0.22 0.96
outer loop
vertex 92 -97 86
vertex 125 -74 86
vertex 90 -94 85
endloop
endfacet
facet normal -0.19 0.26 0.95
outer loop
vertex 78 -76 72
vertex 124 -72 80
vertex 110 -53 72
endloop
endfacet
facet normal -0.19 0.27 0.94
outer loop
vertex 91 -95 80
vertex 124 -72 80
vertex 78 -76 72
endloop
endfacet
facet normal -0.55 0.79 -0.27
outer loop
vertex 91 -95 80
vertex 123 -71 85
vertex 124 -72 80
endloop
endfacet
facet normal -0.55 0.79 -0.27
outer loop
vertex 90 -94 85
vertex 123 -71 85
vertex 91 -95 80
endloop
endfacet
facet normal -0.86 -0.51 -0.03
outer loop
vertex 16 2 346
vertex 18 -1 339
vertex 22 -8 342
endloop
endfacet
facet normal -0.58 -0.58 0.58
outer loop
vertex 16 2 346
vertex 22 -8 342
vertex 34 -23 339
endloop
endfacet
facet normal -0.82 -0.55 -0.14
outer loop
vertex 16 2 346
vertex 34 -23 339
vertex 35 -26 345
endloop
endfacet
facet normal -0.83 -0.56 0.05
outer loop
vertex 16 2 346
vertex 35 -26 345
vertex 33 -22 357
endloop
endfacet
facet normal 0.82 0.58 -0.014
outer loop
vertex 34 0 342
vertex 29 7 339
vertex 27 10 346
endloop
endfacet
facet normal 0.79 0.6 -0.13
outer loop
vertex 45 -15 339
vertex 34 0 342
vertex 27 10 346
endloop
endfacet
facet normal 0.81 0.58 0.019
outer loop
vertex 47 -18 345
vertex 45 -15 339
vertex 27 10 346
endloop
endfacet
facet normal 0.81 0.58 0.0098
outer loop
vertex 44 -14 357
vertex 47 -18 345
vertex 27 10 346
endloop
endfacet
facet normal 0.18 -0.27 -0.94
outer loop
vertex 22 -8 342
vertex 29 7 339
vertex 34 0 342
endloop
endfacet
facet normal 0.21 -0.28 -0.94
outer loop
vertex 18 -1 339
vertex 29 7 339
vertex 22 -8 342
endloop
endfacet
facet normal -0.094 0.13 -0.99
outer loop
vertex 34 -23 339
vertex 34 0 342
vertex 45 -15 339
endloop
endfacet
facet normal -0.086 0.13 -0.99
outer loop
vertex 22 -8 342
vertex 34 0 342
vertex 34 -23 339
endloop
endfacet
facet normal 0.48 -0.71 -0.52
outer loop
vertex 35 -26 345
vertex 45 -15 339
vertex 47 -18 345
endloop
endfacet
facet normal 0.53 -0.72 -0.45
outer loop
vertex 34 -23 339
vertex 45 -15 339
vertex 35 -26 345
endloop
endfacet
facet normal 0.54 -0.75 0.38
outer loop
vertex 33 -22 357
vertex 47 -18 345
vertex 44 -14 357
endloop
endfacet
facet normal 0.52 -0.78 0.35
outer loop
vertex 35 -26 345
vertex 47 -18 345
vertex 33 -22 357
endloop
endfacet
facet normal -0.52 0.72 -0.46
outer loop
vertex 18 -1 339
vertex 27 10 346
vertex 29 7 339
endloop
endfacet
facet normal -0.52 0.72 -0.46
outer loop
vertex 16 2 346
vertex 27 10 346
vertex 18 -1 339
endloop
endfacet
facet normal -0.21 0.28 0.94
outer loop
vertex 16 2 346
vertex 44 -14 357
vertex 27 10 346
endloop
endfacet
facet normal -0.21 0.28 0.94
outer loop
vertex 33 -22 357
vertex 44 -14 357
vertex 16 2 346
endloop
endfacet
facet normal -0.81 -0.58 -0.045
outer loop
vertex -2 -46 357
vertex -18 -23 346
vertex -17 -24 341
endloop
endfacet
facet normal -0.8 -0.6 -0.068
outer loop
vertex -2 -46 357
vertex -17 -24 341
vertex 0 -48 351
endloop
endfacet
facet normal 0.8 0.6 0.078
outer loop
vertex 29 8 341
vertex 27 10 346
vertex 44 -14 357
endloop
endfacet
facet normal 0.84 0.54 -0.041
outer loop
vertex 45 -16 351
vertex 29 8 341
vertex 44 -14 357
endloop
endfacet
facet normal 0.54 -0.77 0.35
outer loop
vertex -2 -46 357
vertex 45 -16 351
vertex 44 -14 357
endloop
endfacet
facet normal 0.53 -0.74 0.42
outer loop
vertex 0 -48 351
vertex 45 -16 351
vertex -2 -46 357
endloop
endfacet
facet normal 0.19 -0.27 -0.94
outer loop
vertex 0 -48 351
vertex 29 8 341
vertex 45 -16 351
endloop
endfacet
facet normal 0.18 -0.26 -0.95
outer loop
vertex -17 -24 341
vertex 29 8 341
vertex 0 -48 351
endloop
endfacet
facet normal -0.21 0.28 0.94
outer loop
vertex -18 -23 346
vertex 44 -14 357
vertex 27 10 346
endloop
endfacet
facet normal -0.21 0.3 0.93
outer loop
vertex -2 -46 357
vertex 44 -14 357
vertex -18 -23 346
endloop
endfacet
facet normal -0.5 0.72 -0.49
outer loop
vertex -17 -24 341
vertex 27 10 346
vertex 29 8 341
endloop
endfacet
facet normal -0.57 0.78 -0.27
outer loop
vertex -18 -23 346
vertex 27 10 346
vertex -17 -24 341
endloop
endfacet
facet normal -0.83 -0.56 -0.0088
outer loop
vertex 6 -27 309
vertex 4 -24 307
vertex 26 -55 202
endloop
endfacet
facet normal -0.83 -0.56 -0.0088
outer loop
vertex 6 -27 309
vertex 26 -55 202
vertex 28 -58 204
endloop
endfacet
facet normal 0.83 0.56 0.0088
outer loop
vertex 43 -43 202
vertex 21 -12 307
vertex 23 -15 309
endloop
endfacet
facet normal 0.83 0.56 0.0088
outer loop
vertex 45 -46 204
vertex 43 -43 202
vertex 23 -15 309
endloop
endfacet
facet normal 0.54 -0.77 0.34
outer loop
vertex 6 -27 309
vertex 45 -46 204
vertex 23 -15 309
endloop
endfacet
facet normal 0.54 -0.77 0.34
outer loop
vertex 28 -58 204
vertex 45 -46 204
vertex 6 -27 309
endloop
endfacet
facet normal 0.28 -0.4 -0.87
outer loop
vertex 28 -58 204
vertex 43 -43 202
vertex 45 -46 204
endloop
endfacet
facet normal 0.28 -0.4 -0.87
outer loop
vertex 26 -55 202
vertex 43 -43 202
vertex 28 -58 204
endloop
endfacet
facet normal -0.28 0.4 0.87
outer loop
vertex 4 -24 307
vertex 23 -15 309
vertex 21 -12 307
endloop
endfacet
facet normal -0.28 0.4 0.87
outer loop
vertex 6 -27 309
vertex 23 -15 309
vertex 4 -24 307
endloop
endfacet
facet normal -0.54 0.77 -0.34
outer loop
vertex 26 -55 202
vertex 21 -12 307
vertex 43 -43 202
endloop
endfacet
facet normal -0.54 0.77 -0.34
outer loop
vertex 4 -24 307
vertex 21 -12 307
vertex 26 -55 202
endloop
endfacet
facet normal -0.89 -0.45 -0.045
outer loop
vertex 0 -13 347
vertex -1 -11 347
vertex 7 -23 307
endloop
endfacet
facet normal -0.71 -0.71 0.053
outer loop
vertex 0 -13 347
vertex 7 -23 307
vertex 9 -25 307
endloop
endfacet
facet normal 0.71 0.71 -0.053
outer loop
vertex 19 -15 307
vertex 10 -3 347
vertex 12 -5 347
endloop
endfacet
facet normal 0.71 0.71 -0.053
outer loop
vertex 20 -16 307
vertex 19 -15 307
vertex 12 -5 347
endloop
endfacet
facet normal 0.53 -0.79 0.32
outer loop
vertex 0 -13 347
vertex 20 -16 307
vertex 12 -5 347
endloop
endfacet
facet normal 0.59 -0.72 0.35
outer loop
vertex 9 -25 307
vertex 20 -16 307
vertex 0 -13 347
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 9 -25 307
vertex 19 -15 307
vertex 20 -16 307
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 7 -23 307
vertex 19 -15 307
vertex 9 -25 307
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -1 -11 347
vertex 12 -5 347
vertex 10 -3 347
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 0 -13 347
vertex 12 -5 347
vertex -1 -11 347
endloop
endfacet
facet normal -0.52 0.78 -0.35
outer loop
vertex 7 -23 307
vertex 10 -3 347
vertex 19 -15 307
endloop
endfacet
facet normal -0.55 0.76 -0.34
outer loop
vertex -1 -11 347
vertex 10 -3 347
vertex 7 -23 307
endloop
endfacet
facet normal 0.51 -0.73 0.44
outer loop
vertex -5 -152 77
vertex 144 -48 77
vertex 152 -40 81
endloop
endfacet
facet normal 0.58 -0.81 0.11
outer loop
vertex -11 -156 79
vertex -5 -152 77
vertex 152 -40 81
endloop
endfacet
facet normal 0.54 -0.77 0.34
outer loop
vertex -17 -158 84
vertex -11 -156 79
vertex 152 -40 81
endloop
endfacet
facet normal 0.54 -0.77 0.33
outer loop
vertex -21 -157 93
vertex -17 -158 84
vertex 152 -40 81
endloop
endfacet
facet normal 0.54 -0.77 0.34
outer loop
vertex -70 -88 325
vertex -21 -157 93
vertex 152 -40 81
endloop
endfacet
facet normal 0.57 -0.74 0.37
outer loop
vertex -70 -84 333
vertex -70 -88 325
vertex 152 -40 81
endloop
endfacet
facet normal 0.54 -0.77 0.34
outer loop
vertex -66 -79 338
vertex -70 -84 333
vertex 152 -40 81
endloop
endfacet
facet normal 0.53 -0.78 0.33
outer loop
vertex -59 -73 341
vertex -66 -79 338
vertex 152 -40 81
endloop
endfacet
facet normal 0.54 -0.77 0.34
outer loop
vertex 89 31 341
vertex -59 -73 341
vertex 152 -40 81
endloop
endfacet
facet normal 0.45 -0.83 0.34
outer loop
vertex 96 34 339
vertex 89 31 341
vertex 152 -40 81
endloop
endfacet
facet normal 0.63 -0.7 0.34
outer loop
vertex 102 37 334
vertex 96 34 339
vertex 152 -40 81
endloop
endfacet
facet normal 0.58 -0.74 0.34
outer loop
vertex 106 36 325
vertex 102 37 334
vertex 152 -40 81
endloop
endfacet
facet normal 0.43 -0.84 0.34
outer loop
vertex 155 -34 92
vertex 106 36 325
vertex 152 -40 81
endloop
endfacet
facet normal -0.55 0.79 -0.27
outer loop
vertex 149 -36 79
vertex 141 -43 75
vertex -8 -148 75
endloop
endfacet
facet normal -0.45 0.66 -0.6
outer loop
vertex 149 -36 79
vertex -8 -148 75
vertex -15 -151 77
endloop
endfacet
facet normal -0.56 0.8 -0.24
outer loop
vertex 149 -36 79
vertex -15 -151 77
vertex -20 -153 82
endloop
endfacet
facet normal -0.53 0.76 -0.38
outer loop
vertex 149 -36 79
vertex -20 -153 82
vertex -25 -152 91
endloop
endfacet
facet normal -0.54 0.77 -0.34
outer loop
vertex 149 -36 79
vertex -25 -152 91
vertex -73 -83 323
endloop
endfacet
facet normal -0.56 0.74 -0.37
outer loop
vertex 149 -36 79
vertex -73 -83 323
vertex -73 -79 331
endloop
endfacet
facet normal -0.52 0.79 -0.32
outer loop
vertex 149 -36 79
vertex -73 -79 331
vertex -70 -75 336
endloop
endfacet
facet normal -0.5 0.81 -0.3
outer loop
vertex 149 -36 79
vertex -70 -75 336
vertex -62 -69 339
endloop
endfacet
facet normal -0.54 0.77 -0.34
outer loop
vertex 149 -36 79
vertex -62 -69 339
vertex 86 35 339
endloop
endfacet
facet normal -0.6 0.72 -0.34
outer loop
vertex 149 -36 79
vertex 86 35 339
vertex 92 39 337
endloop
endfacet
facet normal -0.48 0.81 -0.34
outer loop
vertex 149 -36 79
vertex 92 39 337
vertex 99 41 332
endloop
endfacet
facet normal -0.58 0.74 -0.34
outer loop
vertex 149 -36 79
vertex 99 41 332
vertex 103 40 323
endloop
endfacet
facet normal -0.54 0.77 -0.34
outer loop
vertex 149 -36 79
vertex 103 40 323
vertex 152 -29 90
endloop
endfacet
facet normal 0.21 -0.3 -0.93
outer loop
vertex -8 -148 75
vertex 141 -43 75
vertex -5 -152 77
endloop
endfacet
facet normal 0.19 -0.27 -0.95
outer loop
vertex -5 -152 77
vertex 141 -43 75
vertex 144 -48 77
endloop
endfacet
facet normal -0.077 -0.42 -0.9
outer loop
vertex -15 -151 77
vertex -8 -148 75
vertex -11 -156 79
endloop
endfacet
facet normal 0 -0.45 -0.89
outer loop
vertex -11 -156 79
vertex -8 -148 75
vertex -5 -152 77
endloop
endfacet
facet normal -0.47 -0.56 -0.69
outer loop
vertex -20 -153 82
vertex -15 -151 77
vertex -17 -158 84
endloop
endfacet
facet normal -0.39 -0.59 -0.7
outer loop
vertex -17 -158 84
vertex -15 -151 77
vertex -11 -156 79
endloop
endfacet
facet normal -0.68 -0.67 -0.3
outer loop
vertex -25 -152 91
vertex -20 -153 82
vertex -21 -157 93
endloop
endfacet
facet normal -0.77 -0.57 -0.28
outer loop
vertex -21 -157 93
vertex -20 -153 82
vertex -17 -158 84
endloop
endfacet
facet normal -0.85 -0.52 -0.022
outer loop
vertex -73 -83 323
vertex -25 -152 91
vertex -70 -88 325
endloop
endfacet
facet normal -0.78 -0.62 0.019
outer loop
vertex -70 -88 325
vertex -25 -152 91
vertex -21 -157 93
endloop
endfacet
facet normal -0.87 -0.44 0.22
outer loop
vertex -73 -79 331
vertex -73 -83 323
vertex -70 -84 333
endloop
endfacet
facet normal -0.87 -0.44 0.22
outer loop
vertex -70 -84 333
vertex -73 -83 323
vertex -70 -88 325
endloop
endfacet
facet normal -0.67 -0.33 0.67
outer loop
vertex -70 -75 336
vertex -73 -79 331
vertex -66 -79 338
endloop
endfacet
facet normal -0.7 -0.14 0.7
outer loop
vertex -66 -79 338
vertex -73 -79 331
vertex -70 -84 333
endloop
endfacet
facet normal -0.43 0.13 0.89
outer loop
vertex -62 -69 339
vertex -70 -75 336
vertex -59 -73 341
endloop
endfacet
facet normal -0.42 0.035 0.91
outer loop
vertex -59 -73 341
vertex -70 -75 336
vertex -66 -79 338
endloop
endfacet
facet normal -0.21 0.3 0.93
outer loop
vertex 86 35 339
vertex -62 -69 339
vertex 89 31 341
endloop
endfacet
facet normal -0.21 0.3 0.93
outer loop
vertex 89 31 341
vertex -62 -69 339
vertex -59 -73 341
endloop
endfacet
facet normal 0.04 0.4 0.92
outer loop
vertex 92 39 337
vertex 86 35 339
vertex 96 34 339
endloop
endfacet
facet normal 0.047 0.47 0.88
outer loop
vertex 96 34 339
vertex 86 35 339
vertex 89 31 341
endloop
endfacet
facet normal 0.34 0.61 0.72
outer loop
vertex 99 41 332
vertex 92 39 337
vertex 102 37 334
endloop
endfacet
facet normal 0.34 0.57 0.75
outer loop
vertex 102 37 334
vertex 92 39 337
vertex 96 34 339
endloop
endfacet
facet normal 0.71 0.66 0.24
outer loop
vertex 103 40 323
vertex 99 41 332
vertex 106 36 325
endloop
endfacet
facet normal 0.71 0.66 0.24
outer loop
vertex 106 36 325
vertex 99 41 332
vertex 102 37 334
endloop
endfacet
facet normal 0.85 0.52 0.025
outer loop
vertex 152 -29 90
vertex 103 40 323
vertex 155 -34 92
endloop
endfacet
facet normal 0.8 0.6 -0.01
outer loop
vertex 155 -34 92
vertex 103 40 323
vertex 106 36 325
endloop
endfacet
facet normal 0.49 -0.057 -0.87
outer loop
vertex 141 -43 75
vertex 149 -36 79
vertex 144 -48 77
endloop
endfacet
facet normal 0.5 -0.062 -0.87
outer loop
vertex 144 -48 77
vertex 149 -36 79
vertex 152 -40 81
endloop
endfacet
facet normal 0.81 0.38 -0.46
outer loop
vertex 149 -36 79
vertex 152 -29 90
vertex 152 -40 81
endloop
endfacet
facet normal 0.84 0.34 -0.42
outer loop
vertex 152 -40 81
vertex 152 -29 90
vertex 155 -34 92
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
