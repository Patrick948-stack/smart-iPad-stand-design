<p>
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="Docs/Art/hero-still.webp">
  <img src="Docs/Art/hero.webp" alt="Smart iPad stand. Set the angle and it finds its own balance. A 3D block model of the stand moves its three joints as the screen angle changes" width="100%">
</picture>
</p>

Folding stands can tip when you change the angle, because the weight moves and the base does not. This one weighs the device, works out where its balance point is, and moves three motorised joints to keep it steady.

**It is designed and tested in simulation. It has not been built yet.** The motion above is the real control program running in the physics simulation, at twice real speed.

<img src="Docs/Art/figures.svg" alt="64 to 288 mm device height. 20 to 100 degree screen angle. No falls in 246 simulated runs. 3.3 kg, calculated" width="100%">

**[The idea](#where-the-idea-came-from)** · **[Turn it around](#turn-it-around)** · **[Steps](#step-by-step)** · **[Try to upset it](#try-to-upset-it)** · **[The grip](#one-grip-any-size)** · **[Inside](#whats-inside)** · **[Materials](#materials)** · **[How it decides](#how-it-decides)** · **[Drawings](#engineering-drawings)**

## Where the idea came from

I use an ordinary folding stand for my iPad, and setting it up is always a pain. I have to hunt for the right combination of angles, because if the centre of mass of the stand and iPad together ends up in the wrong place, the whole thing tilts and falls. So I asked myself what it would take to design a stand that does this on its own. It would sense the weight of the device and the slope of the table, then move to a position where it won't fall.

The other push came from videos of robots trained with reinforcement learning to stay on their feet after a jump, and of student-built rockets correcting themselves as they land. I'm interested in robotics, and that is a skill I want to build with this project. It is also a chance to practise 3D design and to think through manufacturing trade-offs, especially how to keep the price down.

One thing I like about ordinary stands is how light they are. My first design comes out at about 3.3 kg, which is heavy, so choosing materials and cutting weight is now a step of its own.

## Turn it around

Drag to rotate, scroll to zoom.

```stl
solid stand
facet normal 0 0 -1
outer loop
vertex -101 -31 0
vertex -101 -37 0
vertex -105 -41 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -105 -27 0
vertex -101 -31 0
vertex -105 -41 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -111 -26 0
vertex -105 -27 0
vertex -105 -41 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -115 -31 0
vertex -111 -26 0
vertex -105 -41 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -116 -37 0
vertex -115 -31 0
vertex -105 -41 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -111 -41 0
vertex -116 -37 0
vertex -105 -41 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -105 -41 6
vertex -101 -37 6
vertex -101 -31 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -105 -41 6
vertex -101 -31 6
vertex -105 -27 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -105 -41 6
vertex -105 -27 6
vertex -111 -26 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -105 -41 6
vertex -111 -26 6
vertex -115 -31 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -105 -41 6
vertex -115 -31 6
vertex -116 -37 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -105 -41 6
vertex -116 -37 6
vertex -111 -41 6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -105 -41 6
vertex -111 -41 6
vertex -105 -41 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -105 -41 0
vertex -111 -41 6
vertex -111 -41 0
endloop
endfacet
facet normal -0.62 -0.78 0
outer loop
vertex -111 -41 6
vertex -116 -37 6
vertex -111 -41 0
endloop
endfacet
facet normal -0.62 -0.78 0
outer loop
vertex -111 -41 0
vertex -116 -37 6
vertex -116 -37 0
endloop
endfacet
facet normal -0.99 0.16 0
outer loop
vertex -116 -37 6
vertex -115 -31 6
vertex -116 -37 0
endloop
endfacet
facet normal -0.99 0.16 0
outer loop
vertex -116 -37 0
vertex -115 -31 6
vertex -115 -31 0
endloop
endfacet
facet normal -0.78 0.62 0
outer loop
vertex -115 -31 6
vertex -111 -26 6
vertex -115 -31 0
endloop
endfacet
facet normal -0.78 0.62 0
outer loop
vertex -115 -31 0
vertex -111 -26 6
vertex -111 -26 0
endloop
endfacet
facet normal 0.16 0.99 0
outer loop
vertex -111 -26 6
vertex -105 -27 6
vertex -111 -26 0
endloop
endfacet
facet normal 0.16 0.99 0
outer loop
vertex -111 -26 0
vertex -105 -27 6
vertex -105 -27 0
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex -105 -27 6
vertex -101 -31 6
vertex -105 -27 0
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex -105 -27 0
vertex -101 -31 6
vertex -101 -31 0
endloop
endfacet
facet normal 0.71 -0.71 0
outer loop
vertex -101 -37 6
vertex -105 -41 6
vertex -101 -37 0
endloop
endfacet
facet normal 0.71 -0.71 0
outer loop
vertex -101 -37 0
vertex -105 -41 6
vertex -105 -41 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -101 -31 6
vertex -101 -37 6
vertex -101 -31 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -101 -31 0
vertex -101 -37 6
vertex -101 -37 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -40 106 0
vertex -40 100 0
vertex -44 96 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -44 110 0
vertex -40 106 0
vertex -44 96 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -50 111 0
vertex -44 110 0
vertex -44 96 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -54 106 0
vertex -50 111 0
vertex -44 96 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -55 100 0
vertex -54 106 0
vertex -44 96 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -50 96 0
vertex -55 100 0
vertex -44 96 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -44 96 6
vertex -40 100 6
vertex -40 106 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -44 96 6
vertex -40 106 6
vertex -44 110 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -44 96 6
vertex -44 110 6
vertex -50 111 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -44 96 6
vertex -50 111 6
vertex -54 106 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -44 96 6
vertex -54 106 6
vertex -55 100 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -44 96 6
vertex -55 100 6
vertex -50 96 6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -44 96 6
vertex -50 96 6
vertex -44 96 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -44 96 0
vertex -50 96 6
vertex -50 96 0
endloop
endfacet
facet normal -0.62 -0.78 0
outer loop
vertex -50 96 6
vertex -55 100 6
vertex -50 96 0
endloop
endfacet
facet normal -0.62 -0.78 0
outer loop
vertex -50 96 0
vertex -55 100 6
vertex -55 100 0
endloop
endfacet
facet normal -0.99 0.16 0
outer loop
vertex -55 100 6
vertex -54 106 6
vertex -55 100 0
endloop
endfacet
facet normal -0.99 0.16 0
outer loop
vertex -55 100 0
vertex -54 106 6
vertex -54 106 0
endloop
endfacet
facet normal -0.78 0.62 0
outer loop
vertex -54 106 6
vertex -50 111 6
vertex -54 106 0
endloop
endfacet
facet normal -0.78 0.62 0
outer loop
vertex -54 106 0
vertex -50 111 6
vertex -50 111 0
endloop
endfacet
facet normal 0.16 0.99 0
outer loop
vertex -50 111 6
vertex -44 110 6
vertex -50 111 0
endloop
endfacet
facet normal 0.16 0.99 0
outer loop
vertex -50 111 0
vertex -44 110 6
vertex -44 110 0
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex -44 110 6
vertex -40 106 6
vertex -44 110 0
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex -44 110 0
vertex -40 106 6
vertex -40 106 0
endloop
endfacet
facet normal 0.71 -0.71 0
outer loop
vertex -40 100 6
vertex -44 96 6
vertex -40 100 0
endloop
endfacet
facet normal 0.71 -0.71 0
outer loop
vertex -40 100 0
vertex -44 96 6
vertex -44 96 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -40 106 6
vertex -40 100 6
vertex -40 106 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -40 106 0
vertex -40 100 6
vertex -40 100 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 55 -100 0
vertex 54 -106 0
vertex 50 -111 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 50 -96 0
vertex 55 -100 0
vertex 50 -111 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 44 -96 0
vertex 50 -96 0
vertex 50 -111 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 40 -100 0
vertex 44 -96 0
vertex 50 -111 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 40 -106 0
vertex 40 -100 0
vertex 50 -111 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 44 -110 0
vertex 40 -106 0
vertex 50 -111 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 50 -111 6
vertex 54 -106 6
vertex 55 -100 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 50 -111 6
vertex 55 -100 6
vertex 50 -96 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 50 -111 6
vertex 50 -96 6
vertex 44 -96 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 50 -111 6
vertex 44 -96 6
vertex 40 -100 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 50 -111 6
vertex 40 -100 6
vertex 40 -106 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 50 -111 6
vertex 40 -106 6
vertex 44 -110 6
endloop
endfacet
facet normal -0.16 -0.99 0
outer loop
vertex 50 -111 6
vertex 44 -110 6
vertex 50 -111 0
endloop
endfacet
facet normal -0.16 -0.99 0
outer loop
vertex 50 -111 0
vertex 44 -110 6
vertex 44 -110 0
endloop
endfacet
facet normal -0.71 -0.71 0
outer loop
vertex 44 -110 6
vertex 40 -106 6
vertex 44 -110 0
endloop
endfacet
facet normal -0.71 -0.71 0
outer loop
vertex 44 -110 0
vertex 40 -106 6
vertex 40 -106 0
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 40 -106 6
vertex 40 -100 6
vertex 40 -106 0
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 40 -106 0
vertex 40 -100 6
vertex 40 -100 0
endloop
endfacet
facet normal -0.71 0.71 0
outer loop
vertex 40 -100 6
vertex 44 -96 6
vertex 40 -100 0
endloop
endfacet
facet normal -0.71 0.71 0
outer loop
vertex 40 -100 0
vertex 44 -96 6
vertex 44 -96 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 44 -96 6
vertex 50 -96 6
vertex 44 -96 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 44 -96 0
vertex 50 -96 6
vertex 50 -96 0
endloop
endfacet
facet normal 0.62 0.78 0
outer loop
vertex 50 -96 6
vertex 55 -100 6
vertex 50 -96 0
endloop
endfacet
facet normal 0.62 0.78 0
outer loop
vertex 50 -96 0
vertex 55 -100 6
vertex 55 -100 0
endloop
endfacet
facet normal 0.78 -0.62 0
outer loop
vertex 54 -106 6
vertex 50 -111 6
vertex 54 -106 0
endloop
endfacet
facet normal 0.78 -0.62 0
outer loop
vertex 54 -106 0
vertex 50 -111 6
vertex 50 -111 0
endloop
endfacet
facet normal 0.99 -0.16 0
outer loop
vertex 55 -100 6
vertex 54 -106 6
vertex 55 -100 0
endloop
endfacet
facet normal 0.99 -0.16 0
outer loop
vertex 55 -100 0
vertex 54 -106 6
vertex 54 -106 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 116 37 0
vertex 115 31 0
vertex 111 26 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 111 41 0
vertex 116 37 0
vertex 111 26 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 105 41 0
vertex 111 41 0
vertex 111 26 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 101 37 0
vertex 105 41 0
vertex 111 26 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 101 31 0
vertex 101 37 0
vertex 111 26 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 105 27 0
vertex 101 31 0
vertex 111 26 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 111 26 6
vertex 115 31 6
vertex 116 37 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 111 26 6
vertex 116 37 6
vertex 111 41 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 111 26 6
vertex 111 41 6
vertex 105 41 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 111 26 6
vertex 105 41 6
vertex 101 37 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 111 26 6
vertex 101 37 6
vertex 101 31 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 111 26 6
vertex 101 31 6
vertex 105 27 6
endloop
endfacet
facet normal -0.16 -0.99 0
outer loop
vertex 111 26 6
vertex 105 27 6
vertex 111 26 0
endloop
endfacet
facet normal -0.16 -0.99 0
outer loop
vertex 111 26 0
vertex 105 27 6
vertex 105 27 0
endloop
endfacet
facet normal -0.71 -0.71 0
outer loop
vertex 105 27 6
vertex 101 31 6
vertex 105 27 0
endloop
endfacet
facet normal -0.71 -0.71 0
outer loop
vertex 105 27 0
vertex 101 31 6
vertex 101 31 0
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 101 31 6
vertex 101 37 6
vertex 101 31 0
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 101 31 0
vertex 101 37 6
vertex 101 37 0
endloop
endfacet
facet normal -0.71 0.71 0
outer loop
vertex 101 37 6
vertex 105 41 6
vertex 101 37 0
endloop
endfacet
facet normal -0.71 0.71 0
outer loop
vertex 101 37 0
vertex 105 41 6
vertex 105 41 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 105 41 6
vertex 111 41 6
vertex 105 41 0
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 105 41 0
vertex 111 41 6
vertex 111 41 0
endloop
endfacet
facet normal 0.62 0.78 0
outer loop
vertex 111 41 6
vertex 116 37 6
vertex 111 41 0
endloop
endfacet
facet normal 0.62 0.78 0
outer loop
vertex 111 41 0
vertex 116 37 6
vertex 116 37 0
endloop
endfacet
facet normal 0.78 -0.62 0
outer loop
vertex 115 31 6
vertex 111 26 6
vertex 115 31 0
endloop
endfacet
facet normal 0.78 -0.62 0
outer loop
vertex 115 31 0
vertex 111 26 6
vertex 111 26 0
endloop
endfacet
facet normal 0.99 -0.16 0
outer loop
vertex 116 37 6
vertex 115 31 6
vertex 116 37 0
endloop
endfacet
facet normal 0.99 -0.16 0
outer loop
vertex 116 37 0
vertex 115 31 6
vertex 115 31 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 50 -115 6
vertex 35 -114 6
vertex -109 -50 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 58 -111 6
vertex 50 -115 6
vertex -109 -50 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 63 -104 6
vertex 58 -111 6
vertex -109 -50 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 120 23 6
vertex 63 -104 6
vertex -109 -50 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 119 38 6
vertex 120 23 6
vertex -109 -50 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 109 50 6
vertex 119 38 6
vertex -109 -50 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -35 114 6
vertex 109 50 6
vertex -109 -50 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -43 116 6
vertex -35 114 6
vertex -109 -50 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -51 114 6
vertex -43 116 6
vertex -109 -50 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -63 104 6
vertex -51 114 6
vertex -109 -50 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -119 -21 6
vertex -63 104 6
vertex -109 -50 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -121 -30 6
vertex -119 -21 6
vertex -109 -50 6
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -119 -38 6
vertex -121 -30 6
vertex -109 -50 6
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -109 -50 34
vertex 35 -114 34
vertex 50 -115 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -109 -50 34
vertex 50 -115 34
vertex 58 -111 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -109 -50 34
vertex 58 -111 34
vertex 63 -104 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -109 -50 34
vertex 63 -104 34
vertex 120 23 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -109 -50 34
vertex 120 23 34
vertex 119 38 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -109 -50 34
vertex 119 38 34
vertex 109 50 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -109 -50 34
vertex 109 50 34
vertex -35 114 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -109 -50 34
vertex -35 114 34
vertex -43 116 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -109 -50 34
vertex -43 116 34
vertex -51 114 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -109 -50 34
vertex -51 114 34
vertex -63 104 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -109 -50 34
vertex -63 104 34
vertex -119 -21 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -109 -50 34
vertex -119 -21 34
vertex -121 -30 34
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -109 -50 34
vertex -121 -30 34
vertex -119 -38 34
endloop
endfacet
facet normal -0.77 -0.64 0
outer loop
vertex -109 -50 34
vertex -119 -38 34
vertex -109 -50 6
endloop
endfacet
facet normal -0.77 -0.64 0
outer loop
vertex -109 -50 6
vertex -119 -38 34
vertex -119 -38 6
endloop
endfacet
facet normal -0.97 -0.24 0
outer loop
vertex -119 -38 34
vertex -121 -30 34
vertex -119 -38 6
endloop
endfacet
facet normal -0.97 -0.24 0
outer loop
vertex -119 -38 6
vertex -121 -30 34
vertex -121 -30 6
endloop
endfacet
facet normal -0.98 0.22 0
outer loop
vertex -121 -30 34
vertex -119 -21 34
vertex -121 -30 6
endloop
endfacet
facet normal -0.98 0.22 0
outer loop
vertex -121 -30 6
vertex -119 -21 34
vertex -119 -21 6
endloop
endfacet
facet normal -0.91 0.41 0
outer loop
vertex -119 -21 34
vertex -63 104 34
vertex -119 -21 6
endloop
endfacet
facet normal -0.91 0.41 0
outer loop
vertex -119 -21 6
vertex -63 104 34
vertex -63 104 6
endloop
endfacet
facet normal -0.64 0.77 0
outer loop
vertex -63 104 34
vertex -51 114 34
vertex -63 104 6
endloop
endfacet
facet normal -0.64 0.77 0
outer loop
vertex -63 104 6
vertex -51 114 34
vertex -51 114 6
endloop
endfacet
facet normal -0.24 0.97 0
outer loop
vertex -51 114 34
vertex -43 116 34
vertex -51 114 6
endloop
endfacet
facet normal -0.24 0.97 0
outer loop
vertex -51 114 6
vertex -43 116 34
vertex -43 116 6
endloop
endfacet
facet normal 0.24 0.97 0
outer loop
vertex -43 116 34
vertex -35 114 34
vertex -43 116 6
endloop
endfacet
facet normal 0.24 0.97 0
outer loop
vertex -43 116 6
vertex -35 114 34
vertex -35 114 6
endloop
endfacet
facet normal 0.41 0.91 0
outer loop
vertex -35 114 34
vertex 109 50 34
vertex -35 114 6
endloop
endfacet
facet normal 0.41 0.91 0
outer loop
vertex -35 114 6
vertex 109 50 34
vertex 109 50 6
endloop
endfacet
facet normal 0.77 0.64 0
outer loop
vertex 109 50 34
vertex 119 38 34
vertex 109 50 6
endloop
endfacet
facet normal 0.77 0.64 0
outer loop
vertex 109 50 6
vertex 119 38 34
vertex 119 38 6
endloop
endfacet
facet normal 1 0.067 0
outer loop
vertex 119 38 34
vertex 120 23 34
vertex 119 38 6
endloop
endfacet
facet normal 1 0.067 0
outer loop
vertex 119 38 6
vertex 120 23 34
vertex 120 23 6
endloop
endfacet
facet normal 0.91 -0.41 0
outer loop
vertex 120 23 34
vertex 63 -104 34
vertex 120 23 6
endloop
endfacet
facet normal 0.91 -0.41 0
outer loop
vertex 120 23 6
vertex 63 -104 34
vertex 63 -104 6
endloop
endfacet
facet normal 0.81 -0.58 0
outer loop
vertex 63 -104 34
vertex 58 -111 34
vertex 63 -104 6
endloop
endfacet
facet normal 0.81 -0.58 0
outer loop
vertex 63 -104 6
vertex 58 -111 34
vertex 58 -111 6
endloop
endfacet
facet normal 0.45 -0.89 0
outer loop
vertex 58 -111 34
vertex 50 -115 34
vertex 58 -111 6
endloop
endfacet
facet normal 0.45 -0.89 0
outer loop
vertex 58 -111 6
vertex 50 -115 34
vertex 50 -115 6
endloop
endfacet
facet normal -0.41 -0.91 0
outer loop
vertex 35 -114 34
vertex -109 -50 34
vertex 35 -114 6
endloop
endfacet
facet normal -0.41 -0.91 0
outer loop
vertex 35 -114 6
vertex -109 -50 34
vertex -109 -50 6
endloop
endfacet
facet normal -0.067 -1 0
outer loop
vertex 50 -115 34
vertex 35 -114 34
vertex 50 -115 6
endloop
endfacet
facet normal -0.067 -1 0
outer loop
vertex 50 -115 6
vertex 35 -114 34
vertex 35 -114 6
endloop
endfacet
facet normal -0.39 -0.91 0.12
outer loop
vertex 2 -26 53
vertex -2 -24 55
vertex -39 -8 55
endloop
endfacet
facet normal -0.35 -0.94 0.011
outer loop
vertex -39 -8 55
vertex -41 -7 76
vertex -46 -5 86
endloop
endfacet
facet normal -0.42 -0.91 -0.0065
outer loop
vertex -39 -8 55
vertex -46 -5 86
vertex -57 0 95
endloop
endfacet
facet normal -0.38 -0.92 0.012
outer loop
vertex -39 -8 55
vertex -57 0 95
vertex -69 5 96
endloop
endfacet
facet normal -0.43 -0.9 -0.031
outer loop
vertex -39 -8 55
vertex -69 5 96
vertex -79 10 90
endloop
endfacet
facet normal -0.4 -0.91 0.0085
outer loop
vertex -39 -8 55
vertex -79 10 90
vertex -86 13 80
endloop
endfacet
facet normal -0.41 -0.91 -0.0059
outer loop
vertex -39 -8 55
vertex -86 13 80
vertex -92 16 34
endloop
endfacet
facet normal -0.41 -0.91 -0.022
outer loop
vertex -39 -8 55
vertex -92 16 34
vertex 14 -31 34
endloop
endfacet
facet normal -0.4 -0.92 -0.013
outer loop
vertex -39 -8 55
vertex 14 -31 34
vertex 2 -26 53
endloop
endfacet
facet normal 0.39 0.91 -0.12
outer loop
vertex -20 34 55
vertex 17 18 55
vertex 21 16 53
endloop
endfacet
facet normal 0.35 0.94 -0.011
outer loop
vertex -27 37 86
vertex -22 35 76
vertex -20 34 55
endloop
endfacet
facet normal 0.42 0.91 0.0065
outer loop
vertex -38 42 95
vertex -27 37 86
vertex -20 34 55
endloop
endfacet
facet normal 0.38 0.92 -0.012
outer loop
vertex -50 47 96
vertex -38 42 95
vertex -20 34 55
endloop
endfacet
facet normal 0.41 0.91 0.01
outer loop
vertex -61 52 90
vertex -50 47 96
vertex -20 34 55
endloop
endfacet
facet normal 0.42 0.91 0.022
outer loop
vertex -67 55 80
vertex -61 52 90
vertex -20 34 55
endloop
endfacet
facet normal 0.41 0.91 0.0059
outer loop
vertex -73 58 34
vertex -67 55 80
vertex -20 34 55
endloop
endfacet
facet normal 0.41 0.91 0.012
outer loop
vertex 32 11 34
vertex -73 58 34
vertex -20 34 55
endloop
endfacet
facet normal 0.4 0.92 -0.0085
outer loop
vertex 21 16 53
vertex 32 11 34
vertex -20 34 55
endloop
endfacet
facet normal 0.77 -0.35 0.54
outer loop
vertex 2 -26 53
vertex 32 11 34
vertex 21 16 53
endloop
endfacet
facet normal 0.76 -0.33 0.56
outer loop
vertex 14 -31 34
vertex 32 11 34
vertex 2 -26 53
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 14 -31 34
vertex -73 58 34
vertex 32 11 34
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -92 16 34
vertex -73 58 34
vertex 14 -31 34
endloop
endfacet
facet normal -0.9 0.41 0.14
outer loop
vertex -92 16 34
vertex -67 55 80
vertex -73 58 34
endloop
endfacet
facet normal -0.9 0.41 0.14
outer loop
vertex -86 13 80
vertex -67 55 80
vertex -92 16 34
endloop
endfacet
facet normal -0.76 0.34 0.56
outer loop
vertex -86 13 80
vertex -61 52 90
vertex -67 55 80
endloop
endfacet
facet normal -0.73 0.31 0.61
outer loop
vertex -79 10 90
vertex -61 52 90
vertex -86 13 80
endloop
endfacet
facet normal -0.41 0.18 0.9
outer loop
vertex -79 10 90
vertex -50 47 96
vertex -61 52 90
endloop
endfacet
facet normal -0.43 0.2 0.88
outer loop
vertex -69 5 96
vertex -50 47 96
vertex -79 10 90
endloop
endfacet
facet normal 0.07 -0.032 1
outer loop
vertex -69 5 96
vertex -38 42 95
vertex -50 47 96
endloop
endfacet
facet normal 0.07 -0.032 1
outer loop
vertex -57 0 95
vertex -38 42 95
vertex -69 5 96
endloop
endfacet
facet normal 0.54 -0.25 0.8
outer loop
vertex -57 0 95
vertex -27 37 86
vertex -38 42 95
endloop
endfacet
facet normal 0.54 -0.25 0.8
outer loop
vertex -46 -5 86
vertex -27 37 86
vertex -57 0 95
endloop
endfacet
facet normal 0.8 -0.36 0.47
outer loop
vertex -46 -5 86
vertex -22 35 76
vertex -27 37 86
endloop
endfacet
facet normal 0.8 -0.36 0.47
outer loop
vertex -41 -7 76
vertex -22 35 76
vertex -46 -5 86
endloop
endfacet
facet normal 0.91 -0.41 0.11
outer loop
vertex -41 -7 76
vertex -20 34 55
vertex -22 35 76
endloop
endfacet
facet normal 0.91 -0.41 0.11
outer loop
vertex -39 -8 55
vertex -20 34 55
vertex -41 -7 76
endloop
endfacet
facet normal 0.37 -0.17 0.91
outer loop
vertex -2 -24 55
vertex 21 16 53
vertex 17 18 55
endloop
endfacet
facet normal 0.37 -0.17 0.91
outer loop
vertex 2 -26 53
vertex 21 16 53
vertex -2 -24 55
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -39 -8 55
vertex 17 18 55
vertex -20 34 55
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -2 -24 55
vertex 17 18 55
vertex -39 -8 55
endloop
endfacet
facet normal -0.24 -0.97 0
outer loop
vertex 54 74 9
vertex 58 73 18
vertex 54 74 27
endloop
endfacet
facet normal -0.45 -0.89 0
outer loop
vertex 54 74 9
vertex 54 74 27
vertex 46 78 31
endloop
endfacet
facet normal -0.41 -0.91 0.016
outer loop
vertex 54 74 9
vertex 46 78 31
vertex 37 82 27
endloop
endfacet
facet normal -0.4 -0.92 0.031
outer loop
vertex 54 74 9
vertex 37 82 27
vertex 34 83 18
endloop
endfacet
facet normal -0.43 -0.9 -0.041
outer loop
vertex 54 74 9
vertex 34 83 18
vertex 37 82 9
endloop
endfacet
facet normal -0.43 -0.9 -0.053
outer loop
vertex 54 74 9
vertex 37 82 9
vertex 46 78 5
endloop
endfacet
facet normal 0.45 0.89 0
outer loop
vertex 58 84 27
vertex 62 82 18
vertex 58 84 9
endloop
endfacet
facet normal 0.35 0.94 0
outer loop
vertex 50 87 31
vertex 58 84 27
vertex 58 84 9
endloop
endfacet
facet normal 0.4 0.92 0.02
outer loop
vertex 41 91 27
vertex 50 87 31
vertex 58 84 9
endloop
endfacet
facet normal 0.43 0.9 0.057
outer loop
vertex 38 93 18
vertex 41 91 27
vertex 58 84 9
endloop
endfacet
facet normal 0.38 0.92 -0.078
outer loop
vertex 41 91 9
vertex 38 93 18
vertex 58 84 9
endloop
endfacet
facet normal 0.38 0.92 -0.068
outer loop
vertex 50 87 5
vertex 41 91 9
vertex 58 84 9
endloop
endfacet
facet normal 0.39 -0.16 -0.91
outer loop
vertex 54 74 9
vertex 50 87 5
vertex 58 84 9
endloop
endfacet
facet normal 0.37 -0.17 -0.91
outer loop
vertex 46 78 5
vertex 50 87 5
vertex 54 74 9
endloop
endfacet
facet normal -0.34 0.15 -0.93
outer loop
vertex 46 78 5
vertex 41 91 9
vertex 50 87 5
endloop
endfacet
facet normal -0.34 0.15 -0.93
outer loop
vertex 37 82 9
vertex 41 91 9
vertex 46 78 5
endloop
endfacet
facet normal -0.85 0.38 -0.37
outer loop
vertex 37 82 9
vertex 38 93 18
vertex 41 91 9
endloop
endfacet
facet normal -0.88 0.35 -0.33
outer loop
vertex 34 83 18
vertex 38 93 18
vertex 37 82 9
endloop
endfacet
facet normal -0.86 0.35 0.36
outer loop
vertex 34 83 18
vertex 41 91 27
vertex 38 93 18
endloop
endfacet
facet normal -0.86 0.38 0.33
outer loop
vertex 37 82 27
vertex 41 91 27
vertex 34 83 18
endloop
endfacet
facet normal -0.34 0.15 0.93
outer loop
vertex 37 82 27
vertex 50 87 31
vertex 41 91 27
endloop
endfacet
facet normal -0.34 0.15 0.93
outer loop
vertex 46 78 31
vertex 50 87 31
vertex 37 82 27
endloop
endfacet
facet normal 0.39 -0.17 0.91
outer loop
vertex 46 78 31
vertex 58 84 27
vertex 50 87 31
endloop
endfacet
facet normal 0.38 -0.15 0.91
outer loop
vertex 54 74 27
vertex 58 84 27
vertex 46 78 31
endloop
endfacet
facet normal 0.82 -0.36 -0.44
outer loop
vertex 58 73 18
vertex 58 84 9
vertex 62 82 18
endloop
endfacet
facet normal 0.85 -0.34 -0.41
outer loop
vertex 54 74 9
vertex 58 84 9
vertex 58 73 18
endloop
endfacet
facet normal 0.83 -0.33 0.44
outer loop
vertex 54 74 27
vertex 62 82 18
vertex 58 84 27
endloop
endfacet
facet normal 0.83 -0.37 0.41
outer loop
vertex 58 73 18
vertex 62 82 18
vertex 54 74 27
endloop
endfacet
facet normal -0.45 -0.89 0
outer loop
vertex -61 -6 64
vertex -59 -7 70
vertex -61 -6 76
endloop
endfacet
facet normal -0.45 -0.89 0
outer loop
vertex -61 -6 64
vertex -61 -6 76
vertex -67 -3 79
endloop
endfacet
facet normal -0.45 -0.89 0
outer loop
vertex -61 -6 64
vertex -67 -3 79
vertex -73 0 76
endloop
endfacet
facet normal -0.45 -0.89 0
outer loop
vertex -61 -6 64
vertex -73 0 76
vertex -75 1 70
endloop
endfacet
facet normal -0.45 -0.89 0
outer loop
vertex -61 -6 64
vertex -75 1 70
vertex -73 0 64
endloop
endfacet
facet normal -0.45 -0.89 0
outer loop
vertex -61 -6 64
vertex -73 0 64
vertex -67 -3 61
endloop
endfacet
facet normal 0.32 0.95 0
outer loop
vertex -37 49 76
vertex -34 48 70
vertex -37 49 64
endloop
endfacet
facet normal 0.45 0.89 0
outer loop
vertex -43 52 79
vertex -37 49 76
vertex -37 49 64
endloop
endfacet
facet normal 0.39 0.92 -0.03
outer loop
vertex -48 54 76
vertex -43 52 79
vertex -37 49 64
endloop
endfacet
facet normal 0.38 0.92 -0.036
outer loop
vertex -51 55 70
vertex -48 54 76
vertex -37 49 64
endloop
endfacet
facet normal 0.41 0.91 0.055
outer loop
vertex -48 54 64
vertex -51 55 70
vertex -37 49 64
endloop
endfacet
facet normal 0.41 0.91 0.082
outer loop
vertex -43 52 61
vertex -48 54 64
vertex -37 49 64
endloop
endfacet
facet normal 0.37 -0.16 -0.91
outer loop
vertex -61 -6 64
vertex -43 52 61
vertex -37 49 64
endloop
endfacet
facet normal 0.37 -0.16 -0.91
outer loop
vertex -67 -3 61
vertex -43 52 61
vertex -61 -6 64
endloop
endfacet
facet normal -0.45 0.19 -0.87
outer loop
vertex -67 -3 61
vertex -48 54 64
vertex -43 52 61
endloop
endfacet
facet normal -0.37 0.17 -0.91
outer loop
vertex -73 0 64
vertex -48 54 64
vertex -67 -3 61
endloop
endfacet
facet normal -0.8 0.37 -0.46
outer loop
vertex -73 0 64
vertex -51 55 70
vertex -48 54 64
endloop
endfacet
facet normal -0.86 0.38 -0.35
outer loop
vertex -75 1 70
vertex -51 55 70
vertex -73 0 64
endloop
endfacet
facet normal -0.81 0.36 0.46
outer loop
vertex -75 1 70
vertex -48 54 76
vertex -51 55 70
endloop
endfacet
facet normal -0.85 0.39 0.35
outer loop
vertex -73 0 76
vertex -48 54 76
vertex -75 1 70
endloop
endfacet
facet normal -0.44 0.2 0.87
outer loop
vertex -73 0 76
vertex -43 52 79
vertex -48 54 76
endloop
endfacet
facet normal -0.37 0.16 0.91
outer loop
vertex -67 -3 79
vertex -43 52 79
vertex -73 0 76
endloop
endfacet
facet normal 0.37 -0.16 0.91
outer loop
vertex -67 -3 79
vertex -37 49 76
vertex -43 52 79
endloop
endfacet
facet normal 0.37 -0.16 0.91
outer loop
vertex -61 -6 76
vertex -37 49 76
vertex -67 -3 79
endloop
endfacet
facet normal 0.81 -0.37 -0.46
outer loop
vertex -59 -7 70
vertex -37 49 64
vertex -34 48 70
endloop
endfacet
facet normal 0.86 -0.37 -0.35
outer loop
vertex -61 -6 64
vertex -37 49 64
vertex -59 -7 70
endloop
endfacet
facet normal 0.81 -0.35 0.46
outer loop
vertex -61 -6 76
vertex -34 48 70
vertex -37 49 76
endloop
endfacet
facet normal 0.85 -0.39 0.35
outer loop
vertex -59 -7 70
vertex -34 48 70
vertex -61 -6 76
endloop
endfacet
facet normal -0.41 -0.91 0.041
outer loop
vertex -78 10 110
vertex -79 10 100
vertex -50 -3 100
endloop
endfacet
facet normal -0.41 -0.91 0.024
outer loop
vertex -78 10 110
vertex -50 -3 100
vertex -51 -2 121
endloop
endfacet
facet normal -0.39 -0.92 -0.042
outer loop
vertex -78 10 110
vertex -51 -2 121
vertex -59 1 130
endloop
endfacet
facet normal -0.43 -0.9 0.0059
outer loop
vertex -78 10 110
vertex -59 1 130
vertex -65 4 148
endloop
endfacet
facet normal -0.093 0.98 0.19
outer loop
vertex -78 10 110
vertex -65 4 148
vertex -42 -6 212
endloop
endfacet
facet normal -0.24 -0.97 -0.066
outer loop
vertex -78 10 110
vertex -42 -6 212
vertex -41 -7 223
endloop
endfacet
facet normal -0.4 -0.91 -0.0054
outer loop
vertex -78 10 110
vertex -41 -7 223
vertex -48 -4 238
endloop
endfacet
facet normal -0.4 -0.92 -0.0072
outer loop
vertex -78 10 110
vertex -48 -4 238
vertex -62 2 246
endloop
endfacet
facet normal -0.4 -0.91 -0.0064
outer loop
vertex -78 10 110
vertex -62 2 246
vertex -96 17 245
endloop
endfacet
facet normal -0.5 -0.86 -0.022
outer loop
vertex -78 10 110
vertex -96 17 245
vertex -101 20 242
endloop
endfacet
facet normal -0.43 -0.9 -0.0067
outer loop
vertex -78 10 110
vertex -101 20 242
vertex -103 21 236
endloop
endfacet
facet normal -0.36 -0.93 0.01
outer loop
vertex -78 10 110
vertex -103 21 236
vertex -90 15 145
endloop
endfacet
facet normal 0.41 0.91 0
outer loop
vertex -31 39 100
vertex -60 52 100
vertex -60 52 110
endloop
endfacet
facet normal 0.41 0.91 -0.0047
outer loop
vertex -33 40 121
vertex -31 39 100
vertex -60 52 110
endloop
endfacet
facet normal 0.39 0.92 0.042
outer loop
vertex -41 43 130
vertex -33 40 121
vertex -60 52 110
endloop
endfacet
facet normal 0.45 0.89 -0.024
outer loop
vertex -46 46 148
vertex -41 43 130
vertex -60 52 110
endloop
endfacet
facet normal 0.066 0.99 0.13
outer loop
vertex -24 36 212
vertex -46 46 148
vertex -60 52 110
endloop
endfacet
facet normal 0.24 0.97 0.066
outer loop
vertex -23 35 223
vertex -24 36 212
vertex -60 52 110
endloop
endfacet
facet normal 0.43 0.9 -0.0066
outer loop
vertex -29 38 238
vertex -23 35 223
vertex -60 52 110
endloop
endfacet
facet normal 0.4 0.92 0.0045
outer loop
vertex -43 44 246
vertex -29 38 238
vertex -60 52 110
endloop
endfacet
facet normal 0.43 0.9 0
outer loop
vertex -77 60 245
vertex -43 44 246
vertex -60 52 110
endloop
endfacet
facet normal 0.38 0.93 -0.0077
outer loop
vertex -82 62 242
vertex -77 60 245
vertex -60 52 110
endloop
endfacet
facet normal 0.34 0.94 -0.014
outer loop
vertex -85 63 236
vertex -82 62 242
vertex -60 52 110
endloop
endfacet
facet normal 0.43 0.9 0.0071
outer loop
vertex -71 57 145
vertex -85 63 236
vertex -60 52 110
endloop
endfacet
facet normal -0.9 0.41 -0.17
outer loop
vertex -90 15 145
vertex -85 63 236
vertex -71 57 145
endloop
endfacet
facet normal -0.91 0.39 -0.16
outer loop
vertex -103 21 236
vertex -85 63 236
vertex -90 15 145
endloop
endfacet
facet normal -0.81 0.35 0.46
outer loop
vertex -103 21 236
vertex -82 62 242
vertex -85 63 236
endloop
endfacet
facet normal -0.85 0.39 0.35
outer loop
vertex -101 20 242
vertex -82 62 242
vertex -103 21 236
endloop
endfacet
facet normal -0.44 0.2 0.87
outer loop
vertex -101 20 242
vertex -77 60 245
vertex -82 62 242
endloop
endfacet
facet normal -0.42 0.19 0.89
outer loop
vertex -96 17 245
vertex -77 60 245
vertex -101 20 242
endloop
endfacet
facet normal -0.024 0.011 1
outer loop
vertex -96 17 245
vertex -43 44 246
vertex -77 60 245
endloop
endfacet
facet normal -0.025 0.011 1
outer loop
vertex -62 2 246
vertex -43 44 246
vertex -96 17 245
endloop
endfacet
facet normal 0.42 -0.19 0.89
outer loop
vertex -62 2 246
vertex -29 38 238
vertex -43 44 246
endloop
endfacet
facet normal 0.42 -0.19 0.89
outer loop
vertex -48 -4 238
vertex -29 38 238
vertex -62 2 246
endloop
endfacet
facet normal 0.83 -0.38 0.41
outer loop
vertex -48 -4 238
vertex -23 35 223
vertex -29 38 238
endloop
endfacet
facet normal 0.82 -0.35 0.45
outer loop
vertex -41 -7 223
vertex -23 35 223
vertex -48 -4 238
endloop
endfacet
facet normal 0.91 -0.39 -0.12
outer loop
vertex -41 -7 223
vertex -24 36 212
vertex -23 35 223
endloop
endfacet
facet normal 0.91 -0.39 -0.12
outer loop
vertex -42 -6 212
vertex -24 36 212
vertex -41 -7 223
endloop
endfacet
facet normal 0.86 -0.37 -0.35
outer loop
vertex -42 -6 212
vertex -46 46 148
vertex -24 36 212
endloop
endfacet
facet normal 0.85 -0.38 -0.36
outer loop
vertex -65 4 148
vertex -46 46 148
vertex -42 -6 212
endloop
endfacet
facet normal 0.87 -0.39 0.31
outer loop
vertex -65 4 148
vertex -41 43 130
vertex -46 46 148
endloop
endfacet
facet normal 0.86 -0.37 0.35
outer loop
vertex -59 1 130
vertex -41 43 130
vertex -65 4 148
endloop
endfacet
facet normal 0.67 -0.29 0.69
outer loop
vertex -59 1 130
vertex -33 40 121
vertex -41 43 130
endloop
endfacet
facet normal 0.67 -0.29 0.69
outer loop
vertex -51 -2 121
vertex -33 40 121
vertex -59 1 130
endloop
endfacet
facet normal 0.91 -0.39 0.11
outer loop
vertex -51 -2 121
vertex -31 39 100
vertex -33 40 121
endloop
endfacet
facet normal 0.91 -0.41 0.063
outer loop
vertex -50 -3 100
vertex -31 39 100
vertex -51 -2 121
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -50 -3 100
vertex -60 52 100
vertex -31 39 100
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -79 10 100
vertex -60 52 100
vertex -50 -3 100
endloop
endfacet
facet normal -0.87 0.37 -0.33
outer loop
vertex -78 10 110
vertex -71 57 145
vertex -60 52 110
endloop
endfacet
facet normal -0.85 0.39 -0.35
outer loop
vertex -90 15 145
vertex -71 57 145
vertex -78 10 110
endloop
endfacet
facet normal -0.91 0.41 0
outer loop
vertex -79 10 100
vertex -60 52 110
vertex -60 52 100
endloop
endfacet
facet normal -0.92 0.39 0.092
outer loop
vertex -78 10 110
vertex -60 52 110
vertex -79 10 100
endloop
endfacet
facet normal -0.3 -0.95 -0.0048
outer loop
vertex -32 40 59
vertex -29 39 70
vertex -33 40 121
endloop
endfacet
facet normal -0.4 -0.92 -0.0065
outer loop
vertex -32 40 59
vertex -33 40 121
vertex -40 43 130
endloop
endfacet
facet normal -0.45 -0.89 -0.013
outer loop
vertex -32 40 59
vertex -40 43 130
vertex -50 48 130
endloop
endfacet
facet normal -0.44 -0.9 -0.01
outer loop
vertex -32 40 59
vertex -50 48 130
vertex -56 51 125
endloop
endfacet
facet normal -0.36 -0.93 0.023
outer loop
vertex -32 40 59
vertex -56 51 125
vertex -59 52 118
endloop
endfacet
facet normal -0.41 -0.91 -0.0017
outer loop
vertex -32 40 59
vertex -59 52 118
vertex -61 53 64
endloop
endfacet
facet normal -0.4 -0.91 0.044
outer loop
vertex -32 40 59
vertex -61 53 64
vertex -53 49 54
endloop
endfacet
facet normal -0.4 -0.91 0.056
outer loop
vertex -32 40 59
vertex -53 49 54
vertex -42 44 52
endloop
endfacet
facet normal 0.53 0.85 0.0086
outer loop
vertex -31 45 121
vertex -27 43 70
vertex -30 45 59
endloop
endfacet
facet normal 0.4 0.92 0.0065
outer loop
vertex -38 48 130
vertex -31 45 121
vertex -30 45 59
endloop
endfacet
facet normal 0.45 0.89 0.013
outer loop
vertex -48 53 130
vertex -38 48 130
vertex -30 45 59
endloop
endfacet
facet normal 0.33 0.94 -0.022
outer loop
vertex -54 55 125
vertex -48 53 130
vertex -30 45 59
endloop
endfacet
facet normal 0.48 0.87 0.043
outer loop
vertex -57 57 118
vertex -54 55 125
vertex -30 45 59
endloop
endfacet
facet normal 0.38 0.92 -0.014
outer loop
vertex -59 57 64
vertex -57 57 118
vertex -30 45 59
endloop
endfacet
facet normal 0.39 0.92 0.033
outer loop
vertex -51 54 54
vertex -59 57 64
vertex -30 45 59
endloop
endfacet
facet normal 0.4 0.91 -0.056
outer loop
vertex -40 49 52
vertex -51 54 54
vertex -30 45 59
endloop
endfacet
facet normal 0.51 -0.2 -0.84
outer loop
vertex -32 40 59
vertex -40 49 52
vertex -30 45 59
endloop
endfacet
facet normal 0.51 -0.2 -0.84
outer loop
vertex -42 44 52
vertex -40 49 52
vertex -32 40 59
endloop
endfacet
facet normal -0.15 0.061 -0.99
outer loop
vertex -42 44 52
vertex -51 54 54
vertex -40 49 52
endloop
endfacet
facet normal -0.15 0.061 -0.99
outer loop
vertex -53 49 54
vertex -51 54 54
vertex -42 44 52
endloop
endfacet
facet normal -0.71 0.28 -0.65
outer loop
vertex -53 49 54
vertex -59 57 64
vertex -51 54 54
endloop
endfacet
facet normal -0.67 0.33 -0.67
outer loop
vertex -61 53 64
vertex -59 57 64
vertex -53 49 54
endloop
endfacet
facet normal -0.89 0.45 0.033
outer loop
vertex -61 53 64
vertex -57 57 118
vertex -59 57 64
endloop
endfacet
facet normal -0.93 0.37 0.041
outer loop
vertex -59 52 118
vertex -57 57 118
vertex -61 53 64
endloop
endfacet
facet normal -0.83 0.33 0.45
outer loop
vertex -59 52 118
vertex -54 55 125
vertex -57 57 118
endloop
endfacet
facet normal -0.82 0.41 0.41
outer loop
vertex -56 51 125
vertex -54 55 125
vertex -59 52 118
endloop
endfacet
facet normal -0.56 0.28 0.78
outer loop
vertex -56 51 125
vertex -48 53 130
vertex -54 55 125
endloop
endfacet
facet normal -0.56 0.22 0.8
outer loop
vertex -50 48 130
vertex -48 53 130
vertex -56 51 125
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -50 48 130
vertex -38 48 130
vertex -48 53 130
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -40 43 130
vertex -38 48 130
vertex -50 48 130
endloop
endfacet
facet normal 0.71 -0.28 0.65
outer loop
vertex -40 43 130
vertex -31 45 121
vertex -38 48 130
endloop
endfacet
facet normal 0.71 -0.28 0.65
outer loop
vertex -33 40 121
vertex -31 45 121
vertex -40 43 130
endloop
endfacet
facet normal 0.85 -0.43 -0.31
outer loop
vertex -29 39 70
vertex -30 45 59
vertex -27 43 70
endloop
endfacet
facet normal 0.89 -0.36 -0.28
outer loop
vertex -32 40 59
vertex -30 45 59
vertex -29 39 70
endloop
endfacet
facet normal 0.92 -0.37 0.087
outer loop
vertex -33 40 121
vertex -27 43 70
vertex -31 45 121
endloop
endfacet
facet normal 0.89 -0.45 0.079
outer loop
vertex -29 39 70
vertex -27 43 70
vertex -33 40 121
endloop
endfacet
facet normal -0.45 -0.89 0
outer loop
vertex -54 -7 59
vertex -50 -9 70
vertex -54 -7 121
endloop
endfacet
facet normal -0.39 -0.92 0
outer loop
vertex -54 -7 59
vertex -54 -7 121
vertex -61 -4 130
endloop
endfacet
facet normal -0.41 -0.91 -0.0023
outer loop
vertex -54 -7 59
vertex -61 -4 130
vertex -72 1 130
endloop
endfacet
facet normal -0.38 -0.93 0.0083
outer loop
vertex -54 -7 59
vertex -72 1 130
vertex -77 3 125
endloop
endfacet
facet normal -0.35 -0.93 0.018
outer loop
vertex -54 -7 59
vertex -77 3 125
vertex -80 4 118
endloop
endfacet
facet normal -0.39 -0.92 -0.0024
outer loop
vertex -54 -7 59
vertex -80 4 118
vertex -82 5 64
endloop
endfacet
facet normal -0.39 -0.92 0
outer loop
vertex -54 -7 59
vertex -82 5 64
vertex -75 2 54
endloop
endfacet
facet normal -0.39 -0.92 -0.027
outer loop
vertex -54 -7 59
vertex -75 2 54
vertex -63 -3 52
endloop
endfacet
facet normal 0.24 0.97 0
outer loop
vertex -52 -3 121
vertex -48 -4 70
vertex -52 -3 59
endloop
endfacet
facet normal 0.5 0.87 0
outer loop
vertex -59 1 130
vertex -52 -3 121
vertex -52 -3 59
endloop
endfacet
facet normal 0.37 0.93 -0.016
outer loop
vertex -69 5 130
vertex -59 1 130
vertex -52 -3 59
endloop
endfacet
facet normal 0.44 0.9 0.0053
outer loop
vertex -75 8 125
vertex -69 5 130
vertex -52 -3 59
endloop
endfacet
facet normal 0.37 0.93 -0.026
outer loop
vertex -78 9 118
vertex -75 8 125
vertex -52 -3 59
endloop
endfacet
facet normal 0.42 0.91 0.0012
outer loop
vertex -80 10 64
vertex -78 9 118
vertex -52 -3 59
endloop
endfacet
facet normal 0.42 0.9 0.026
outer loop
vertex -73 7 54
vertex -80 10 64
vertex -52 -3 59
endloop
endfacet
facet normal 0.44 0.9 -0.053
outer loop
vertex -61 1 52
vertex -73 7 54
vertex -52 -3 59
endloop
endfacet
facet normal 0.52 -0.26 -0.81
outer loop
vertex -54 -7 59
vertex -61 1 52
vertex -52 -3 59
endloop
endfacet
facet normal 0.52 -0.26 -0.81
outer loop
vertex -63 -3 52
vertex -61 1 52
vertex -54 -7 59
endloop
endfacet
facet normal -0.13 0.066 -0.99
outer loop
vertex -63 -3 52
vertex -73 7 54
vertex -61 1 52
endloop
endfacet
facet normal -0.14 0.056 -0.99
outer loop
vertex -75 2 54
vertex -73 7 54
vertex -63 -3 52
endloop
endfacet
facet normal -0.74 0.3 -0.61
outer loop
vertex -75 2 54
vertex -80 10 64
vertex -73 7 54
endloop
endfacet
facet normal -0.74 0.3 -0.61
outer loop
vertex -82 5 64
vertex -80 10 64
vertex -75 2 54
endloop
endfacet
facet normal -0.93 0.37 0.041
outer loop
vertex -82 5 64
vertex -78 9 118
vertex -80 10 64
endloop
endfacet
facet normal -0.93 0.37 0.041
outer loop
vertex -80 4 118
vertex -78 9 118
vertex -82 5 64
endloop
endfacet
facet normal -0.85 0.34 0.41
outer loop
vertex -80 4 118
vertex -75 8 125
vertex -78 9 118
endloop
endfacet
facet normal -0.85 0.34 0.41
outer loop
vertex -77 3 125
vertex -75 8 125
vertex -80 4 118
endloop
endfacet
facet normal -0.56 0.22 0.8
outer loop
vertex -77 3 125
vertex -69 5 130
vertex -75 8 125
endloop
endfacet
facet normal -0.55 0.42 0.72
outer loop
vertex -72 1 130
vertex -69 5 130
vertex -77 3 125
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -72 1 130
vertex -59 1 130
vertex -69 5 130
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -61 -4 130
vertex -59 1 130
vertex -72 1 130
endloop
endfacet
facet normal 0.69 -0.28 0.66
outer loop
vertex -61 -4 130
vertex -52 -3 121
vertex -59 1 130
endloop
endfacet
facet normal 0.68 -0.34 0.65
outer loop
vertex -54 -7 121
vertex -52 -3 121
vertex -61 -4 130
endloop
endfacet
facet normal 0.87 -0.35 -0.35
outer loop
vertex -50 -9 70
vertex -52 -3 59
vertex -48 -4 70
endloop
endfacet
facet normal 0.83 -0.41 -0.38
outer loop
vertex -54 -7 59
vertex -52 -3 59
vertex -50 -9 70
endloop
endfacet
facet normal 0.89 -0.45 0.079
outer loop
vertex -54 -7 121
vertex -48 -4 70
vertex -52 -3 121
endloop
endfacet
facet normal 0.92 -0.37 0.087
outer loop
vertex -50 -9 70
vertex -48 -4 70
vertex -54 -7 121
endloop
endfacet
facet normal -0.41 -0.91 0.013
outer loop
vertex -78 4 124
vertex -81 5 100
vertex -52 -8 100
endloop
endfacet
facet normal -0.42 -0.91 0.0039
outer loop
vertex -78 4 124
vertex -52 -8 100
vertex -54 -7 120
endloop
endfacet
facet normal -0.41 -0.91 0.028
outer loop
vertex -78 4 124
vertex -54 -7 120
vertex -60 -4 129
endloop
endfacet
facet normal -0.4 -0.92 -0.026
outer loop
vertex -78 4 124
vertex -60 -4 129
vertex -67 -1 131
endloop
endfacet
facet normal -0.38 -0.92 -0.068
outer loop
vertex -78 4 124
vertex -67 -1 131
vertex -74 2 129
endloop
endfacet
facet normal 0.41 0.91 -0.013
outer loop
vertex -29 44 100
vertex -58 57 100
vertex -55 56 124
endloop
endfacet
facet normal 0.4 0.92 -0.026
outer loop
vertex -30 45 120
vertex -29 44 100
vertex -55 56 124
endloop
endfacet
facet normal 0.4 0.91 0.0093
outer loop
vertex -37 48 129
vertex -30 45 120
vertex -55 56 124
endloop
endfacet
facet normal 0.4 0.92 0.026
outer loop
vertex -44 51 131
vertex -37 48 129
vertex -55 56 124
endloop
endfacet
facet normal 0.48 0.87 -0.13
outer loop
vertex -50 54 129
vertex -44 51 131
vertex -55 56 124
endloop
endfacet
facet normal -0.62 0.28 0.73
outer loop
vertex -78 4 124
vertex -50 54 129
vertex -55 56 124
endloop
endfacet
facet normal -0.68 0.31 0.67
outer loop
vertex -74 2 129
vertex -50 54 129
vertex -78 4 124
endloop
endfacet
facet normal -0.26 0.12 0.96
outer loop
vertex -74 2 129
vertex -44 51 131
vertex -50 54 129
endloop
endfacet
facet normal -0.23 0.1 0.97
outer loop
vertex -67 -1 131
vertex -44 51 131
vertex -74 2 129
endloop
endfacet
facet normal 0.23 -0.1 0.97
outer loop
vertex -67 -1 131
vertex -37 48 129
vertex -44 51 131
endloop
endfacet
facet normal 0.23 -0.1 0.97
outer loop
vertex -60 -4 129
vertex -37 48 129
vertex -67 -1 131
endloop
endfacet
facet normal 0.7 -0.31 0.65
outer loop
vertex -60 -4 129
vertex -30 45 120
vertex -37 48 129
endloop
endfacet
facet normal 0.73 -0.34 0.6
outer loop
vertex -54 -7 120
vertex -30 45 120
vertex -60 -4 129
endloop
endfacet
facet normal 0.91 -0.42 0.066
outer loop
vertex -54 -7 120
vertex -29 44 100
vertex -30 45 120
endloop
endfacet
facet normal 0.91 -0.4 0.11
outer loop
vertex -52 -8 100
vertex -29 44 100
vertex -54 -7 120
endloop
endfacet
facet normal -0.91 0.4 0.13
outer loop
vertex -81 5 100
vertex -55 56 124
vertex -58 57 100
endloop
endfacet
facet normal -0.91 0.4 0.13
outer loop
vertex -78 4 124
vertex -55 56 124
vertex -81 5 100
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -52 -8 100
vertex -58 57 100
vertex -29 44 100
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -81 5 100
vertex -58 57 100
vertex -52 -8 100
endloop
endfacet
facet normal -0.38 -0.91 -0.15
outer loop
vertex -62 -5 226
vertex -68 -3 229
vertex -74 0 226
endloop
endfacet
facet normal -0.38 -0.92 -0.026
outer loop
vertex -62 -5 226
vertex -74 0 226
vertex -76 1 220
endloop
endfacet
facet normal -0.4 -0.92 0.019
outer loop
vertex -62 -5 226
vertex -76 1 220
vertex -74 0 214
endloop
endfacet
facet normal -0.43 -0.9 0.05
outer loop
vertex -62 -5 226
vertex -74 0 214
vertex -68 -3 211
endloop
endfacet
facet normal -0.32 -0.95 0
outer loop
vertex -62 -5 226
vertex -68 -3 211
vertex -62 -5 214
endloop
endfacet
facet normal -0.45 -0.89 0
outer loop
vertex -62 -5 226
vertex -62 -5 214
vertex -60 -6 220
endloop
endfacet
facet normal 0.41 0.91 0.082
outer loop
vertex -49 55 226
vertex -43 52 229
vertex -38 50 226
endloop
endfacet
facet normal 0.41 0.91 -0.055
outer loop
vertex -52 56 220
vertex -49 55 226
vertex -38 50 226
endloop
endfacet
facet normal 0.38 0.92 0.036
outer loop
vertex -49 55 214
vertex -52 56 220
vertex -38 50 226
endloop
endfacet
facet normal 0.44 0.9 -0.026
outer loop
vertex -43 52 211
vertex -49 55 214
vertex -38 50 226
endloop
endfacet
facet normal 0.3 0.95 0.025
outer loop
vertex -37 50 214
vertex -43 52 211
vertex -38 50 226
endloop
endfacet
facet normal 0.62 0.78 0.052
outer loop
vertex -35 48 220
vertex -37 50 214
vertex -38 50 226
endloop
endfacet
facet normal 0.79 -0.34 0.51
outer loop
vertex -62 -5 226
vertex -35 48 220
vertex -38 50 226
endloop
endfacet
facet normal 0.85 -0.39 0.35
outer loop
vertex -60 -6 220
vertex -35 48 220
vertex -62 -5 226
endloop
endfacet
facet normal 0.83 -0.38 -0.4
outer loop
vertex -60 -6 220
vertex -37 50 214
vertex -35 48 220
endloop
endfacet
facet normal 0.85 -0.39 -0.35
outer loop
vertex -62 -5 214
vertex -37 50 214
vertex -60 -6 220
endloop
endfacet
facet normal 0.39 -0.18 -0.9
outer loop
vertex -62 -5 214
vertex -43 52 211
vertex -37 50 214
endloop
endfacet
facet normal 0.39 -0.18 -0.9
outer loop
vertex -68 -3 211
vertex -43 52 211
vertex -62 -5 214
endloop
endfacet
facet normal -0.37 0.17 -0.91
outer loop
vertex -68 -3 211
vertex -49 55 214
vertex -43 52 211
endloop
endfacet
facet normal -0.37 0.17 -0.91
outer loop
vertex -74 0 214
vertex -49 55 214
vertex -68 -3 211
endloop
endfacet
facet normal -0.81 0.37 -0.46
outer loop
vertex -74 0 214
vertex -52 56 220
vertex -49 55 214
endloop
endfacet
facet normal -0.86 0.37 -0.35
outer loop
vertex -76 1 220
vertex -52 56 220
vertex -74 0 214
endloop
endfacet
facet normal -0.81 0.35 0.46
outer loop
vertex -76 1 220
vertex -49 55 226
vertex -52 56 220
endloop
endfacet
facet normal -0.85 0.39 0.35
outer loop
vertex -74 0 226
vertex -49 55 226
vertex -76 1 220
endloop
endfacet
facet normal 0.44 -0.2 0.87
outer loop
vertex -68 -3 229
vertex -38 50 226
vertex -43 52 229
endloop
endfacet
facet normal 0.39 -0.17 0.9
outer loop
vertex -62 -5 226
vertex -38 50 226
vertex -68 -3 229
endloop
endfacet
facet normal -0.37 0.17 0.91
outer loop
vertex -74 0 226
vertex -43 52 229
vertex -49 55 226
endloop
endfacet
facet normal -0.37 0.17 0.91
outer loop
vertex -68 -3 229
vertex -43 52 229
vertex -74 0 226
endloop
endfacet
facet normal -0.28 -0.95 0.16
outer loop
vertex -32 -11 170
vertex 30 -39 113
vertex 39 -42 111
endloop
endfacet
facet normal -0.42 -0.91 -0.031
outer loop
vertex -32 -11 170
vertex 39 -42 111
vertex 45 -45 117
endloop
endfacet
facet normal -0.41 -0.91 -0.014
outer loop
vertex -32 -11 170
vertex 45 -45 117
vertex 55 -50 149
endloop
endfacet
facet normal -0.4 -0.92 0.042
outer loop
vertex -32 -11 170
vertex 55 -50 149
vertex 52 -48 164
endloop
endfacet
facet normal -0.4 -0.92 0.0044
outer loop
vertex -32 -11 170
vertex 52 -48 164
vertex 43 -44 172
endloop
endfacet
facet normal -0.4 -0.92 0.0018
outer loop
vertex -32 -11 170
vertex 43 -44 172
vertex -16 -18 191
endloop
endfacet
facet normal -0.41 -0.91 0.0069
outer loop
vertex -32 -11 170
vertex -16 -18 191
vertex -18 -17 205
endloop
endfacet
facet normal -0.4 -0.92 0.0025
outer loop
vertex -32 -11 170
vertex -18 -17 205
vertex -34 -10 218
endloop
endfacet
facet normal -0.4 -0.92 -0.015
outer loop
vertex -34 -10 218
vertex -49 -3 191
vertex -42 -6 187
endloop
endfacet
facet normal -0.45 -0.89 0
outer loop
vertex -34 -10 218
vertex -42 -6 187
vertex -32 -11 170
endloop
endfacet
facet normal 0.33 0.94 -0.1
outer loop
vertex 57 0 111
vertex 49 3 113
vertex -14 31 170
endloop
endfacet
facet normal 0.4 0.92 -0.0044
outer loop
vertex 64 -3 117
vertex 57 0 111
vertex -14 31 170
endloop
endfacet
facet normal 0.41 0.91 0.015
outer loop
vertex 74 -8 149
vertex 64 -3 117
vertex -14 31 170
endloop
endfacet
facet normal 0.4 0.92 -0.043
outer loop
vertex 71 -6 164
vertex 74 -8 149
vertex -14 31 170
endloop
endfacet
facet normal 0.4 0.92 -0.01
outer loop
vertex 62 -2 172
vertex 71 -6 164
vertex -14 31 170
endloop
endfacet
facet normal 0.4 0.92 -0.017
outer loop
vertex 3 24 191
vertex 62 -2 172
vertex -14 31 170
endloop
endfacet
facet normal 0.39 0.92 -0.0099
outer loop
vertex 1 25 205
vertex 3 24 191
vertex -14 31 170
endloop
endfacet
facet normal 0.39 0.92 -0.011
outer loop
vertex -15 32 218
vertex 1 25 205
vertex -14 31 170
endloop
endfacet
facet normal 0.4 0.92 0.0036
outer loop
vertex -24 36 187
vertex -31 39 191
vertex -15 32 218
endloop
endfacet
facet normal 0.43 0.9 -0.0097
outer loop
vertex -14 31 170
vertex -24 36 187
vertex -15 32 218
endloop
endfacet
facet normal -0.77 0.33 -0.55
outer loop
vertex -32 -11 170
vertex -24 36 187
vertex -14 31 170
endloop
endfacet
facet normal -0.77 0.33 -0.55
outer loop
vertex -42 -6 187
vertex -24 36 187
vertex -32 -11 170
endloop
endfacet
facet normal -0.43 0.18 -0.89
outer loop
vertex -42 -6 187
vertex -31 39 191
vertex -24 36 187
endloop
endfacet
facet normal -0.43 0.18 -0.89
outer loop
vertex -49 -3 191
vertex -31 39 191
vertex -42 -6 187
endloop
endfacet
facet normal -0.77 0.33 0.54
outer loop
vertex -49 -3 191
vertex -15 32 218
vertex -31 39 191
endloop
endfacet
facet normal -0.78 0.35 0.52
outer loop
vertex -34 -10 218
vertex -15 32 218
vertex -49 -3 191
endloop
endfacet
facet normal 0.54 -0.25 0.8
outer loop
vertex -34 -10 218
vertex 1 25 205
vertex -15 32 218
endloop
endfacet
facet normal 0.54 -0.25 0.8
outer loop
vertex -18 -17 205
vertex 1 25 205
vertex -34 -10 218
endloop
endfacet
facet normal 0.9 -0.41 0.16
outer loop
vertex -18 -17 205
vertex 3 24 191
vertex 1 25 205
endloop
endfacet
facet normal 0.9 -0.41 0.16
outer loop
vertex -16 -18 191
vertex 3 24 191
vertex -18 -17 205
endloop
endfacet
facet normal 0.26 -0.12 0.96
outer loop
vertex -16 -18 191
vertex 62 -2 172
vertex 3 24 191
endloop
endfacet
facet normal 0.26 -0.12 0.96
outer loop
vertex 43 -44 172
vertex 62 -2 172
vertex -16 -18 191
endloop
endfacet
facet normal 0.57 -0.26 0.78
outer loop
vertex 43 -44 172
vertex 71 -6 164
vertex 62 -2 172
endloop
endfacet
facet normal 0.57 -0.26 0.78
outer loop
vertex 52 -48 164
vertex 71 -6 164
vertex 43 -44 172
endloop
endfacet
facet normal 0.89 -0.4 0.23
outer loop
vertex 52 -48 164
vertex 74 -8 149
vertex 71 -6 164
endloop
endfacet
facet normal 0.89 -0.4 0.23
outer loop
vertex 55 -50 149
vertex 74 -8 149
vertex 52 -48 164
endloop
endfacet
facet normal 0.86 -0.39 -0.33
outer loop
vertex 55 -50 149
vertex 64 -3 117
vertex 74 -8 149
endloop
endfacet
facet normal 0.86 -0.39 -0.33
outer loop
vertex 45 -45 117
vertex 64 -3 117
vertex 55 -50 149
endloop
endfacet
facet normal 0.56 -0.26 -0.79
outer loop
vertex 45 -45 117
vertex 57 0 111
vertex 64 -3 117
endloop
endfacet
facet normal 0.61 -0.26 -0.74
outer loop
vertex 39 -42 111
vertex 57 0 111
vertex 45 -45 117
endloop
endfacet
facet normal -0.58 0.26 -0.77
outer loop
vertex 30 -39 113
vertex -14 31 170
vertex 49 3 113
endloop
endfacet
facet normal -0.59 0.25 -0.77
outer loop
vertex -32 -11 170
vertex -14 31 170
vertex 30 -39 113
endloop
endfacet
facet normal -0.21 0.09 -0.97
outer loop
vertex 39 -42 111
vertex 49 3 113
vertex 57 0 111
endloop
endfacet
facet normal -0.19 0.085 -0.98
outer loop
vertex 30 -39 113
vertex 49 3 113
vertex 39 -42 111
endloop
endfacet
facet normal -0.43 -0.9 -0.03
outer loop
vertex -62 53 214
vertex -55 50 205
vertex -13 31 181
endloop
endfacet
facet normal -0.36 -0.93 0.084
outer loop
vertex -62 53 214
vertex -13 31 181
vertex -2 27 184
endloop
endfacet
facet normal -0.42 -0.9 -0.065
outer loop
vertex -62 53 214
vertex -2 27 184
vertex 3 24 193
endloop
endfacet
facet normal -0.41 -0.91 0
outer loop
vertex -62 53 214
vertex 3 24 193
vertex 3 24 201
endloop
endfacet
facet normal -0.4 -0.92 0.038
outer loop
vertex -62 53 214
vertex 3 24 201
vertex -1 26 207
endloop
endfacet
facet normal -0.4 -0.91 0.014
outer loop
vertex -62 53 214
vertex -1 26 207
vertex -43 45 238
endloop
endfacet
facet normal -0.42 -0.91 0.028
outer loop
vertex -62 53 214
vertex -43 45 238
vertex -54 50 236
endloop
endfacet
facet normal -0.44 -0.9 0.036
outer loop
vertex -62 53 214
vertex -54 50 236
vertex -61 53 226
endloop
endfacet
facet normal 0.39 0.92 -0.047
outer loop
vertex -11 36 181
vertex -53 55 205
vertex -59 58 214
endloop
endfacet
facet normal 0.41 0.91 -0.0036
outer loop
vertex 0 31 184
vertex -11 36 181
vertex -59 58 214
endloop
endfacet
facet normal 0.41 0.91 -0.023
outer loop
vertex 5 29 193
vertex 0 31 184
vertex -59 58 214
endloop
endfacet
facet normal 0.41 0.91 0
outer loop
vertex 5 29 201
vertex 5 29 193
vertex -59 58 214
endloop
endfacet
facet normal 0.41 0.91 -0.033
outer loop
vertex 1 31 207
vertex 5 29 201
vertex -59 58 214
endloop
endfacet
facet normal 0.41 0.91 0.031
outer loop
vertex -41 49 238
vertex 1 31 207
vertex -59 58 214
endloop
endfacet
facet normal 0.41 0.91 0.036
outer loop
vertex -52 54 236
vertex -41 49 238
vertex -59 58 214
endloop
endfacet
facet normal 0.5 0.87 0
outer loop
vertex -59 58 226
vertex -52 54 236
vertex -59 58 214
endloop
endfacet
facet normal -0.86 0.51 0
outer loop
vertex -62 53 214
vertex -59 58 226
vertex -59 58 214
endloop
endfacet
facet normal -0.93 0.37 0.077
outer loop
vertex -61 53 226
vertex -59 58 226
vertex -62 53 214
endloop
endfacet
facet normal -0.73 0.29 0.62
outer loop
vertex -61 53 226
vertex -52 54 236
vertex -59 58 226
endloop
endfacet
facet normal -0.71 0.36 0.61
outer loop
vertex -54 50 236
vertex -52 54 236
vertex -61 53 226
endloop
endfacet
facet normal -0.15 0.073 0.99
outer loop
vertex -54 50 236
vertex -41 49 238
vertex -52 54 236
endloop
endfacet
facet normal -0.15 0.073 0.99
outer loop
vertex -43 45 238
vertex -41 49 238
vertex -54 50 236
endloop
endfacet
facet normal 0.5 -0.25 0.83
outer loop
vertex -43 45 238
vertex 1 31 207
vertex -41 49 238
endloop
endfacet
facet normal 0.52 -0.21 0.83
outer loop
vertex -1 26 207
vertex 1 31 207
vertex -43 45 238
endloop
endfacet
facet normal 0.75 -0.3 0.6
outer loop
vertex -1 26 207
vertex 5 29 201
vertex 1 31 207
endloop
endfacet
facet normal 0.75 -0.3 0.6
outer loop
vertex 3 24 201
vertex 5 29 201
vertex -1 26 207
endloop
endfacet
facet normal 0.93 -0.37 0
outer loop
vertex 3 24 201
vertex 5 29 193
vertex 5 29 201
endloop
endfacet
facet normal 0.93 -0.37 0
outer loop
vertex 3 24 193
vertex 5 29 193
vertex 3 24 201
endloop
endfacet
facet normal 0.8 -0.32 -0.51
outer loop
vertex 3 24 193
vertex 0 31 184
vertex 5 29 193
endloop
endfacet
facet normal 0.75 -0.38 -0.54
outer loop
vertex -2 27 184
vertex 0 31 184
vertex 3 24 193
endloop
endfacet
facet normal 0.22 -0.11 -0.97
outer loop
vertex -2 27 184
vertex -11 36 181
vertex 0 31 184
endloop
endfacet
facet normal 0.23 -0.092 -0.97
outer loop
vertex -13 31 181
vertex -11 36 181
vertex -2 27 184
endloop
endfacet
facet normal -0.75 0.3 -0.6
outer loop
vertex -55 50 205
vertex -59 58 214
vertex -53 55 205
endloop
endfacet
facet normal -0.66 0.39 -0.64
outer loop
vertex -62 53 214
vertex -59 58 214
vertex -55 50 205
endloop
endfacet
facet normal -0.43 0.17 -0.89
outer loop
vertex -13 31 181
vertex -53 55 205
vertex -11 36 181
endloop
endfacet
facet normal -0.43 0.17 -0.89
outer loop
vertex -55 50 205
vertex -53 55 205
vertex -13 31 181
endloop
endfacet
facet normal -0.43 -0.9 -0.03
outer loop
vertex -83 6 214
vertex -76 3 205
vertex -34 -16 181
endloop
endfacet
facet normal -0.44 -0.9 -0.047
outer loop
vertex -83 6 214
vertex -34 -16 181
vertex -24 -21 184
endloop
endfacet
facet normal -0.39 -0.92 0.057
outer loop
vertex -83 6 214
vertex -24 -21 184
vertex -18 -23 193
endloop
endfacet
facet normal -0.41 -0.91 0
outer loop
vertex -83 6 214
vertex -18 -23 193
vertex -18 -23 201
endloop
endfacet
facet normal -0.4 -0.92 0.038
outer loop
vertex -83 6 214
vertex -18 -23 201
vertex -22 -21 207
endloop
endfacet
facet normal -0.41 -0.91 -0.021
outer loop
vertex -83 6 214
vertex -22 -21 207
vertex -64 -3 238
endloop
endfacet
facet normal -0.41 -0.91 -0.016
outer loop
vertex -83 6 214
vertex -64 -3 238
vertex -75 2 236
endloop
endfacet
facet normal -0.45 -0.89 0
outer loop
vertex -83 6 214
vertex -75 2 236
vertex -83 6 226
endloop
endfacet
facet normal 0.43 0.9 0.03
outer loop
vertex -32 -12 181
vertex -74 7 205
vertex -81 10 214
endloop
endfacet
facet normal 0.38 0.92 -0.046
outer loop
vertex -22 -16 184
vertex -32 -12 181
vertex -81 10 214
endloop
endfacet
facet normal 0.41 0.91 0.027
outer loop
vertex -16 -19 193
vertex -22 -16 184
vertex -81 10 214
endloop
endfacet
facet normal 0.37 0.92 -0.12
outer loop
vertex -16 -18 201
vertex -16 -19 193
vertex -81 10 214
endloop
endfacet
facet normal 0.41 0.9 0.13
outer loop
vertex -20 -17 207
vertex -16 -18 201
vertex -81 10 214
endloop
endfacet
facet normal 0.4 0.91 -0.014
outer loop
vertex -62 2 238
vertex -20 -17 207
vertex -81 10 214
endloop
endfacet
facet normal 0.42 0.91 -0.028
outer loop
vertex -73 7 236
vertex -62 2 238
vertex -81 10 214
endloop
endfacet
facet normal 0.35 0.94 0
outer loop
vertex -81 10 226
vertex -73 7 236
vertex -81 10 214
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex -83 6 214
vertex -81 10 226
vertex -81 10 214
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex -83 6 226
vertex -81 10 226
vertex -83 6 214
endloop
endfacet
facet normal -0.68 0.34 0.65
outer loop
vertex -83 6 226
vertex -73 7 236
vertex -81 10 226
endloop
endfacet
facet normal -0.69 0.28 0.67
outer loop
vertex -75 2 236
vertex -73 7 236
vertex -83 6 226
endloop
endfacet
facet normal -0.15 0.061 0.99
outer loop
vertex -75 2 236
vertex -62 2 238
vertex -73 7 236
endloop
endfacet
facet normal -0.15 0.061 0.99
outer loop
vertex -64 -3 238
vertex -62 2 238
vertex -75 2 236
endloop
endfacet
facet normal 0.52 -0.21 0.83
outer loop
vertex -64 -3 238
vertex -20 -17 207
vertex -62 2 238
endloop
endfacet
facet normal 0.5 -0.25 0.83
outer loop
vertex -22 -21 207
vertex -20 -17 207
vertex -64 -3 238
endloop
endfacet
facet normal 0.74 -0.37 0.56
outer loop
vertex -22 -21 207
vertex -16 -18 201
vertex -20 -17 207
endloop
endfacet
facet normal 0.75 -0.3 0.6
outer loop
vertex -18 -23 201
vertex -16 -18 201
vertex -22 -21 207
endloop
endfacet
facet normal 0.93 -0.37 0.046
outer loop
vertex -18 -23 201
vertex -16 -19 193
vertex -16 -18 201
endloop
endfacet
facet normal 0.89 -0.45 0
outer loop
vertex -18 -23 193
vertex -16 -19 193
vertex -18 -23 201
endloop
endfacet
facet normal 0.72 -0.36 -0.6
outer loop
vertex -18 -23 193
vertex -22 -16 184
vertex -16 -19 193
endloop
endfacet
facet normal 0.76 -0.3 -0.57
outer loop
vertex -24 -21 184
vertex -22 -16 184
vertex -18 -23 193
endloop
endfacet
facet normal 0.25 -0.1 -0.96
outer loop
vertex -24 -21 184
vertex -32 -12 181
vertex -22 -16 184
endloop
endfacet
facet normal 0.23 -0.12 -0.97
outer loop
vertex -34 -16 181
vertex -32 -12 181
vertex -24 -21 184
endloop
endfacet
facet normal -0.68 0.34 -0.65
outer loop
vertex -76 3 205
vertex -81 10 214
vertex -74 7 205
endloop
endfacet
facet normal -0.68 0.34 -0.65
outer loop
vertex -83 6 214
vertex -81 10 214
vertex -76 3 205
endloop
endfacet
facet normal -0.41 0.21 -0.89
outer loop
vertex -34 -16 181
vertex -74 7 205
vertex -32 -12 181
endloop
endfacet
facet normal -0.41 0.21 -0.89
outer loop
vertex -76 3 205
vertex -74 7 205
vertex -34 -16 181
endloop
endfacet
facet normal -0.42 -0.91 0.0013
outer loop
vertex -19 -23 203
vertex -36 -15 218
vertex -51 -8 191
endloop
endfacet
facet normal -0.43 -0.9 0.028
outer loop
vertex -19 -23 203
vertex -51 -8 191
vertex -35 -16 181
endloop
endfacet
facet normal -0.33 -0.94 -0.058
outer loop
vertex -19 -23 203
vertex -35 -16 181
vertex -24 -20 183
endloop
endfacet
facet normal -0.51 -0.86 0
outer loop
vertex -19 -23 203
vertex -24 -20 183
vertex -19 -23 189
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -19 -23 203
vertex -19 -23 189
vertex -18 -23 196
endloop
endfacet
facet normal 0.42 0.91 -0.0013
outer loop
vertex -28 44 191
vertex -13 37 218
vertex 4 29 203
endloop
endfacet
facet normal 0.43 0.9 -0.028
outer loop
vertex -12 36 181
vertex -28 44 191
vertex 4 29 203
endloop
endfacet
facet normal 0.33 0.94 0.058
outer loop
vertex -1 32 183
vertex -12 36 181
vertex 4 29 203
endloop
endfacet
facet normal 0.3 0.95 0.068
outer loop
vertex 4 30 189
vertex -1 32 183
vertex 4 29 203
endloop
endfacet
facet normal 0.24 0.97 0.069
outer loop
vertex 6 29 196
vertex 4 30 189
vertex 4 29 203
endloop
endfacet
facet normal 0.88 -0.39 0.25
outer loop
vertex -19 -23 203
vertex 6 29 196
vertex 4 29 203
endloop
endfacet
facet normal 0.9 -0.42 0.13
outer loop
vertex -18 -23 196
vertex 6 29 196
vertex -19 -23 203
endloop
endfacet
facet normal 0.86 -0.4 -0.3
outer loop
vertex -18 -23 196
vertex 4 30 189
vertex 6 29 196
endloop
endfacet
facet normal 0.91 -0.39 -0.13
outer loop
vertex -19 -23 189
vertex 4 30 189
vertex -18 -23 196
endloop
endfacet
facet normal 0.68 -0.3 -0.67
outer loop
vertex -19 -23 189
vertex -1 32 183
vertex 4 30 189
endloop
endfacet
facet normal 0.66 -0.29 -0.69
outer loop
vertex -24 -20 183
vertex -1 32 183
vertex -19 -23 189
endloop
endfacet
facet normal 0.15 -0.068 -0.99
outer loop
vertex -24 -20 183
vertex -12 36 181
vertex -1 32 183
endloop
endfacet
facet normal 0.15 -0.068 -0.99
outer loop
vertex -35 -16 181
vertex -12 36 181
vertex -24 -20 183
endloop
endfacet
facet normal -0.45 0.2 -0.87
outer loop
vertex -35 -16 181
vertex -28 44 191
vertex -12 36 181
endloop
endfacet
facet normal -0.45 0.2 -0.87
outer loop
vertex -51 -8 191
vertex -28 44 191
vertex -35 -16 181
endloop
endfacet
facet normal 0.57 -0.25 0.78
outer loop
vertex -36 -15 218
vertex 4 29 203
vertex -13 37 218
endloop
endfacet
facet normal 0.57 -0.25 0.78
outer loop
vertex -19 -23 203
vertex 4 29 203
vertex -36 -15 218
endloop
endfacet
facet normal -0.78 0.34 0.52
outer loop
vertex -51 -8 191
vertex -13 37 218
vertex -28 44 191
endloop
endfacet
facet normal -0.78 0.34 0.52
outer loop
vertex -36 -15 218
vertex -13 37 218
vertex -51 -8 191
endloop
endfacet
facet normal -0.41 -0.91 0.059
outer loop
vertex 35 -49 143
vertex 40 -51 147
vertex 41 -51 154
endloop
endfacet
facet normal -0.32 -0.95 0
outer loop
vertex 35 -49 143
vertex 41 -51 154
vertex 38 -50 160
endloop
endfacet
facet normal -0.44 -0.9 0.026
outer loop
vertex 35 -49 143
vertex 38 -50 160
vertex 32 -47 161
endloop
endfacet
facet normal -0.34 -0.94 0.047
outer loop
vertex 35 -49 143
vertex 32 -47 161
vertex 26 -45 157
endloop
endfacet
facet normal -0.48 -0.88 -0.057
outer loop
vertex 35 -49 143
vertex 26 -45 157
vertex 25 -44 150
endloop
endfacet
facet normal -0.45 -0.89 0
outer loop
vertex 35 -49 143
vertex 25 -44 150
vertex 29 -46 144
endloop
endfacet
facet normal 0.41 0.91 -0.059
outer loop
vertex 66 4 154
vertex 65 4 147
vertex 60 6 143
endloop
endfacet
facet normal 0.28 0.96 0.024
outer loop
vertex 62 5 160
vertex 66 4 154
vertex 60 6 143
endloop
endfacet
facet normal 0.45 0.89 0
outer loop
vertex 56 8 161
vertex 62 5 160
vertex 60 6 143
endloop
endfacet
facet normal 0.38 0.92 -0.017
outer loop
vertex 51 10 157
vertex 56 8 161
vertex 60 6 143
endloop
endfacet
facet normal 0.48 0.88 0.057
outer loop
vertex 50 11 150
vertex 51 10 157
vertex 60 6 143
endloop
endfacet
facet normal 0.45 0.89 0
outer loop
vertex 54 9 144
vertex 50 11 150
vertex 60 6 143
endloop
endfacet
facet normal -0.13 0.061 -0.99
outer loop
vertex 35 -49 143
vertex 54 9 144
vertex 60 6 143
endloop
endfacet
facet normal -0.13 0.061 -0.99
outer loop
vertex 29 -46 144
vertex 54 9 144
vertex 35 -49 143
endloop
endfacet
facet normal -0.73 0.33 -0.6
outer loop
vertex 29 -46 144
vertex 50 11 150
vertex 54 9 144
endloop
endfacet
facet normal -0.73 0.33 -0.6
outer loop
vertex 25 -44 150
vertex 50 11 150
vertex 29 -46 144
endloop
endfacet
facet normal -0.89 0.41 0.19
outer loop
vertex 25 -44 150
vertex 51 10 157
vertex 50 11 150
endloop
endfacet
facet normal -0.89 0.41 0.19
outer loop
vertex 26 -45 157
vertex 51 10 157
vertex 25 -44 150
endloop
endfacet
facet normal -0.54 0.25 0.8
outer loop
vertex 26 -45 157
vertex 56 8 161
vertex 51 10 157
endloop
endfacet
facet normal -0.49 0.21 0.84
outer loop
vertex 32 -47 161
vertex 56 8 161
vertex 26 -45 157
endloop
endfacet
facet normal 0.14 -0.059 0.99
outer loop
vertex 32 -47 161
vertex 62 5 160
vertex 56 8 161
endloop
endfacet
facet normal 0.14 -0.059 0.99
outer loop
vertex 38 -50 160
vertex 62 5 160
vertex 32 -47 161
endloop
endfacet
facet normal 0.76 -0.33 0.56
outer loop
vertex 38 -50 160
vertex 66 4 154
vertex 62 5 160
endloop
endfacet
facet normal 0.81 -0.37 0.46
outer loop
vertex 41 -51 154
vertex 66 4 154
vertex 38 -50 160
endloop
endfacet
facet normal 0.54 -0.25 -0.8
outer loop
vertex 40 -51 147
vertex 60 6 143
vertex 65 4 147
endloop
endfacet
facet normal 0.54 -0.25 -0.8
outer loop
vertex 35 -49 143
vertex 60 6 143
vertex 40 -51 147
endloop
endfacet
facet normal 0.9 -0.41 -0.13
outer loop
vertex 41 -51 154
vertex 65 4 147
vertex 66 4 154
endloop
endfacet
facet normal 0.9 -0.41 -0.13
outer loop
vertex 40 -51 147
vertex 65 4 147
vertex 41 -51 154
endloop
endfacet
facet normal -0.44 -0.9 -0.049
outer loop
vertex 41 7 156
vertex 42 7 147
vertex 47 5 139
endloop
endfacet
facet normal -0.42 -0.91 -0.04
outer loop
vertex 41 7 156
vertex 47 5 139
vertex 56 1 136
endloop
endfacet
facet normal -0.41 -0.91 -0.032
outer loop
vertex 41 7 156
vertex 56 1 136
vertex 82 -11 147
endloop
endfacet
facet normal -0.4 -0.92 0.0017
outer loop
vertex 41 7 156
vertex 82 -11 147
vertex 73 -7 175
endloop
endfacet
facet normal -0.42 -0.91 0.034
outer loop
vertex 41 7 156
vertex 73 -7 175
vertex 46 5 164
endloop
endfacet
facet normal 0.59 0.81 0.065
outer loop
vertex 49 9 139
vertex 44 12 147
vertex 43 12 156
endloop
endfacet
facet normal 0.3 0.95 -0.064
outer loop
vertex 58 6 136
vertex 49 9 139
vertex 43 12 156
endloop
endfacet
facet normal 0.41 0.91 0.032
outer loop
vertex 84 -6 147
vertex 58 6 136
vertex 43 12 156
endloop
endfacet
facet normal 0.4 0.92 -0.0017
outer loop
vertex 75 -2 175
vertex 84 -6 147
vertex 43 12 156
endloop
endfacet
facet normal 0.42 0.91 -0.034
outer loop
vertex 48 10 164
vertex 75 -2 175
vertex 43 12 156
endloop
endfacet
facet normal -0.72 0.36 -0.59
outer loop
vertex 47 5 139
vertex 44 12 147
vertex 49 9 139
endloop
endfacet
facet normal -0.77 0.31 -0.56
outer loop
vertex 42 7 147
vertex 44 12 147
vertex 47 5 139
endloop
endfacet
facet normal -0.28 0.11 -0.95
outer loop
vertex 56 1 136
vertex 49 9 139
vertex 58 6 136
endloop
endfacet
facet normal -0.26 0.13 -0.96
outer loop
vertex 47 5 139
vertex 49 9 139
vertex 56 1 136
endloop
endfacet
facet normal 0.33 -0.13 -0.93
outer loop
vertex 82 -11 147
vertex 58 6 136
vertex 84 -6 147
endloop
endfacet
facet normal 0.33 -0.13 -0.93
outer loop
vertex 56 1 136
vertex 58 6 136
vertex 82 -11 147
endloop
endfacet
facet normal 0.88 -0.35 0.33
outer loop
vertex 73 -7 175
vertex 84 -6 147
vertex 75 -2 175
endloop
endfacet
facet normal 0.88 -0.35 0.33
outer loop
vertex 82 -11 147
vertex 84 -6 147
vertex 73 -7 175
endloop
endfacet
facet normal -0.32 0.13 0.94
outer loop
vertex 46 5 164
vertex 75 -2 175
vertex 48 10 164
endloop
endfacet
facet normal -0.32 0.13 0.94
outer loop
vertex 73 -7 175
vertex 75 -2 175
vertex 46 5 164
endloop
endfacet
facet normal -0.92 0.37 -0.1
outer loop
vertex 42 7 147
vertex 43 12 156
vertex 44 12 147
endloop
endfacet
facet normal -0.92 0.37 -0.1
outer loop
vertex 41 7 156
vertex 43 12 156
vertex 42 7 147
endloop
endfacet
facet normal -0.77 0.31 0.56
outer loop
vertex 41 7 156
vertex 48 10 164
vertex 43 12 156
endloop
endfacet
facet normal -0.77 0.31 0.56
outer loop
vertex 46 5 164
vertex 48 10 164
vertex 41 7 156
endloop
endfacet
facet normal -0.45 -0.89 0
outer loop
vertex 20 -40 156
vertex 20 -40 147
vertex 26 -43 139
endloop
endfacet
facet normal -0.45 -0.89 0
outer loop
vertex 20 -40 156
vertex 26 -43 139
vertex 34 -47 136
endloop
endfacet
facet normal -0.39 -0.92 0.046
outer loop
vertex 20 -40 156
vertex 34 -47 136
vertex 61 -58 147
endloop
endfacet
facet normal -0.4 -0.92 0.0017
outer loop
vertex 20 -40 156
vertex 61 -58 147
vertex 52 -54 175
endloop
endfacet
facet normal -0.42 -0.91 0.034
outer loop
vertex 20 -40 156
vertex 52 -54 175
vertex 25 -42 164
endloop
endfacet
facet normal 0.32 0.95 0
outer loop
vertex 28 -38 139
vertex 22 -36 147
vertex 22 -36 156
endloop
endfacet
facet normal 0.46 0.88 0.06
outer loop
vertex 36 -42 136
vertex 28 -38 139
vertex 22 -36 156
endloop
endfacet
facet normal 0.4 0.91 0.0079
outer loop
vertex 63 -54 147
vertex 36 -42 136
vertex 22 -36 156
endloop
endfacet
facet normal 0.4 0.92 -0.0017
outer loop
vertex 54 -50 175
vertex 63 -54 147
vertex 22 -36 156
endloop
endfacet
facet normal 0.42 0.91 -0.034
outer loop
vertex 27 -38 164
vertex 54 -50 175
vertex 22 -36 156
endloop
endfacet
facet normal -0.73 0.29 -0.62
outer loop
vertex 26 -43 139
vertex 22 -36 147
vertex 28 -38 139
endloop
endfacet
facet normal -0.69 0.34 -0.64
outer loop
vertex 20 -40 147
vertex 22 -36 147
vertex 26 -43 139
endloop
endfacet
facet normal -0.3 0.12 -0.95
outer loop
vertex 34 -47 136
vertex 28 -38 139
vertex 36 -42 136
endloop
endfacet
facet normal -0.3 0.12 -0.95
outer loop
vertex 26 -43 139
vertex 28 -38 139
vertex 34 -47 136
endloop
endfacet
facet normal 0.31 -0.16 -0.94
outer loop
vertex 61 -58 147
vertex 36 -42 136
vertex 63 -54 147
endloop
endfacet
facet normal 0.33 -0.13 -0.94
outer loop
vertex 34 -47 136
vertex 36 -42 136
vertex 61 -58 147
endloop
endfacet
facet normal 0.84 -0.42 0.33
outer loop
vertex 52 -54 175
vertex 63 -54 147
vertex 54 -50 175
endloop
endfacet
facet normal 0.84 -0.42 0.33
outer loop
vertex 61 -58 147
vertex 63 -54 147
vertex 52 -54 175
endloop
endfacet
facet normal -0.31 0.16 0.94
outer loop
vertex 25 -42 164
vertex 54 -50 175
vertex 27 -38 164
endloop
endfacet
facet normal -0.31 0.16 0.94
outer loop
vertex 52 -54 175
vertex 54 -50 175
vertex 25 -42 164
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex 20 -40 147
vertex 22 -36 156
vertex 22 -36 147
endloop
endfacet
facet normal -0.89 0.45 0
outer loop
vertex 20 -40 156
vertex 22 -36 156
vertex 20 -40 147
endloop
endfacet
facet normal -0.74 0.37 0.56
outer loop
vertex 20 -40 156
vertex 27 -38 164
vertex 22 -36 156
endloop
endfacet
facet normal -0.74 0.37 0.56
outer loop
vertex 25 -42 164
vertex 27 -38 164
vertex 20 -40 156
endloop
endfacet
facet normal 0.85 -0.38 0.37
outer loop
vertex 77 -100 74
vertex 81 -95 70
vertex 125 3 70
endloop
endfacet
facet normal 0.86 -0.39 0.32
outer loop
vertex 69 -95 102
vertex 77 -100 74
vertex 125 3 70
endloop
endfacet
facet normal 0.79 -0.27 0.55
outer loop
vertex 69 -91 104
vertex 69 -95 102
vertex 125 3 70
endloop
endfacet
facet normal 0.85 -0.37 0.38
outer loop
vertex 79 -68 104
vertex 69 -91 104
vertex 125 3 70
endloop
endfacet
facet normal 0.86 -0.39 0.34
outer loop
vertex 55 -58 177
vertex 79 -68 104
vertex 125 3 70
endloop
endfacet
facet normal 0.83 -0.38 0.41
outer loop
vertex 43 -79 182
vertex 45 -79 178
vertex 55 -58 177
endloop
endfacet
facet normal 0.85 -0.41 0.32
outer loop
vertex 38 -76 199
vertex 43 -79 182
vertex 55 -58 177
endloop
endfacet
facet normal 0.86 -0.39 0.34
outer loop
vertex 39 -72 201
vertex 38 -76 199
vertex 55 -58 177
endloop
endfacet
facet normal 0.86 -0.38 0.35
outer loop
vertex 47 -54 201
vertex 39 -72 201
vertex 55 -58 177
endloop
endfacet
facet normal 0.77 -0.54 0.35
outer loop
vertex 48 -50 205
vertex 47 -54 201
vertex 55 -58 177
endloop
endfacet
facet normal 0.87 -0.38 0.32
outer loop
vertex 69 -2 205
vertex 48 -50 205
vertex 55 -58 177
endloop
endfacet
facet normal 0.85 -0.39 0.35
outer loop
vertex 72 1 201
vertex 69 -2 205
vertex 55 -58 177
endloop
endfacet
facet normal 0.89 -0.37 0.27
outer loop
vertex 81 22 200
vertex 72 1 201
vertex 55 -58 177
endloop
endfacet
facet normal 0.78 -0.39 0.49
outer loop
vertex 84 23 196
vertex 81 22 200
vertex 55 -58 177
endloop
endfacet
facet normal 0.86 -0.39 0.34
outer loop
vertex 89 19 179
vertex 84 23 196
vertex 55 -58 177
endloop
endfacet
facet normal 0.83 -0.38 0.41
outer loop
vertex 80 -3 177
vertex 89 19 179
vertex 55 -58 177
endloop
endfacet
facet normal 0.86 -0.39 0.34
outer loop
vertex 104 -13 104
vertex 80 -3 177
vertex 55 -58 177
endloop
endfacet
facet normal 0.87 -0.4 0.28
outer loop
vertex 116 12 102
vertex 114 9 104
vertex 104 -13 104
endloop
endfacet
facet normal 0.86 -0.39 0.34
outer loop
vertex 126 8 72
vertex 116 12 102
vertex 104 -13 104
endloop
endfacet
facet normal 0.87 -0.33 0.38
outer loop
vertex 125 3 70
vertex 126 8 72
vertex 104 -13 104
endloop
endfacet
facet normal 0.87 -0.32 0.39
outer loop
vertex 55 -58 177
vertex 125 3 70
vertex 104 -13 104
endloop
endfacet
facet normal -0.87 0.39 -0.3
outer loop
vertex 121 5 68
vertex 77 -93 68
vertex 73 -98 73
endloop
endfacet
facet normal -0.85 0.38 -0.36
outer loop
vertex 121 5 68
vertex 73 -98 73
vertex 64 -93 100
endloop
endfacet
facet normal -0.87 0.42 -0.27
outer loop
vertex 121 5 68
vertex 64 -93 100
vertex 65 -89 103
endloop
endfacet
facet normal -0.85 0.37 -0.37
outer loop
vertex 121 5 68
vertex 65 -89 103
vertex 75 -66 103
endloop
endfacet
facet normal -0.86 0.39 -0.34
outer loop
vertex 121 5 68
vertex 75 -66 103
vertex 51 -56 175
endloop
endfacet
facet normal -0.86 0.38 -0.34
outer loop
vertex 51 -56 175
vertex 41 -77 177
vertex 39 -78 181
endloop
endfacet
facet normal -0.86 0.37 -0.36
outer loop
vertex 51 -56 175
vertex 39 -78 181
vertex 34 -74 197
endloop
endfacet
facet normal -0.86 0.39 -0.34
outer loop
vertex 51 -56 175
vertex 34 -74 197
vertex 35 -70 199
endloop
endfacet
facet normal -0.86 0.38 -0.35
outer loop
vertex 51 -56 175
vertex 35 -70 199
vertex 43 -52 199
endloop
endfacet
facet normal -0.87 0.35 -0.35
outer loop
vertex 51 -56 175
vertex 43 -52 199
vertex 43 -48 203
endloop
endfacet
facet normal -0.85 0.39 -0.35
outer loop
vertex 51 -56 175
vertex 43 -48 203
vertex 65 0 203
endloop
endfacet
facet normal -0.92 0.33 -0.21
outer loop
vertex 51 -56 175
vertex 65 0 203
vertex 67 3 199
endloop
endfacet
facet normal -0.82 0.39 -0.41
outer loop
vertex 51 -56 175
vertex 67 3 199
vertex 77 23 198
endloop
endfacet
facet normal -0.89 0.37 -0.26
outer loop
vertex 51 -56 175
vertex 77 23 198
vertex 79 25 194
endloop
endfacet
facet normal -0.86 0.38 -0.34
outer loop
vertex 51 -56 175
vertex 79 25 194
vertex 84 21 177
endloop
endfacet
facet normal -0.67 0.31 -0.67
outer loop
vertex 51 -56 175
vertex 84 21 177
vertex 76 -1 175
endloop
endfacet
facet normal -0.86 0.39 -0.34
outer loop
vertex 51 -56 175
vertex 76 -1 175
vertex 100 -11 103
endloop
endfacet
facet normal -0.87 0.4 -0.28
outer loop
vertex 100 -11 103
vertex 110 11 103
vertex 112 14 101
endloop
endfacet
facet normal -0.86 0.39 -0.33
outer loop
vertex 100 -11 103
vertex 112 14 101
vertex 122 10 70
endloop
endfacet
facet normal -0.87 0.32 -0.37
outer loop
vertex 100 -11 103
vertex 122 10 70
vertex 121 5 68
endloop
endfacet
facet normal -0.85 0.41 -0.32
outer loop
vertex 100 -11 103
vertex 121 5 68
vertex 51 -56 175
endloop
endfacet
facet normal -0.13 -0.64 -0.75
outer loop
vertex 73 -98 73
vertex 77 -93 68
vertex 77 -100 74
endloop
endfacet
facet normal 0.054 -0.65 -0.76
outer loop
vertex 77 -100 74
vertex 77 -93 68
vertex 81 -95 70
endloop
endfacet
facet normal -0.39 -0.92 0.042
outer loop
vertex 64 -93 100
vertex 73 -98 73
vertex 69 -95 102
endloop
endfacet
facet normal -0.45 -0.89 0.03
outer loop
vertex 69 -95 102
vertex 73 -98 73
vertex 77 -100 74
endloop
endfacet
facet normal -0.43 -0.47 0.77
outer loop
vertex 65 -89 103
vertex 64 -93 100
vertex 69 -91 104
endloop
endfacet
facet normal -0.47 -0.39 0.79
outer loop
vertex 69 -91 104
vertex 64 -93 100
vertex 69 -95 102
endloop
endfacet
facet normal -0.2 0.087 0.98
outer loop
vertex 75 -66 103
vertex 65 -89 103
vertex 79 -68 104
endloop
endfacet
facet normal -0.2 0.087 0.98
outer loop
vertex 79 -68 104
vertex 65 -89 103
vertex 69 -91 104
endloop
endfacet
facet normal -0.44 -0.9 -0.021
outer loop
vertex 51 -56 175
vertex 75 -66 103
vertex 55 -58 177
endloop
endfacet
facet normal -0.44 -0.9 -0.023
outer loop
vertex 55 -58 177
vertex 75 -66 103
vertex 79 -68 104
endloop
endfacet
facet normal 0.16 -0.17 -0.97
outer loop
vertex 41 -77 177
vertex 51 -56 175
vertex 45 -79 178
endloop
endfacet
facet normal 0.35 -0.21 -0.91
outer loop
vertex 45 -79 178
vertex 51 -56 175
vertex 55 -58 177
endloop
endfacet
facet normal -0.16 -0.94 -0.31
outer loop
vertex 39 -78 181
vertex 41 -77 177
vertex 43 -79 182
endloop
endfacet
facet normal -0.4 -0.9 -0.2
outer loop
vertex 43 -79 182
vertex 41 -77 177
vertex 45 -79 178
endloop
endfacet
facet normal -0.47 -0.88 0.071
outer loop
vertex 34 -74 197
vertex 39 -78 181
vertex 38 -76 199
endloop
endfacet
facet normal -0.26 -0.96 0.092
outer loop
vertex 38 -76 199
vertex 39 -78 181
vertex 43 -79 182
endloop
endfacet
facet normal -0.53 -0.27 0.8
outer loop
vertex 35 -70 199
vertex 34 -74 197
vertex 39 -72 201
endloop
endfacet
facet normal -0.53 -0.27 0.8
outer loop
vertex 39 -72 201
vertex 34 -74 197
vertex 38 -76 199
endloop
endfacet
facet normal -0.37 0.17 0.91
outer loop
vertex 43 -52 199
vertex 35 -70 199
vertex 47 -54 201
endloop
endfacet
facet normal -0.37 0.17 0.91
outer loop
vertex 47 -54 201
vertex 35 -70 199
vertex 39 -72 201
endloop
endfacet
facet normal -0.49 -0.62 0.62
outer loop
vertex 43 -48 203
vertex 43 -52 199
vertex 48 -50 205
endloop
endfacet
facet normal -0.57 -0.5 0.65
outer loop
vertex 48 -50 205
vertex 43 -52 199
vertex 47 -54 201
endloop
endfacet
facet normal -0.37 0.17 0.91
outer loop
vertex 65 0 203
vertex 43 -48 203
vertex 69 -2 205
endloop
endfacet
facet normal -0.32 0.14 0.94
outer loop
vertex 69 -2 205
vertex 43 -48 203
vertex 48 -50 205
endloop
endfacet
facet normal 0.065 0.78 0.62
outer loop
vertex 67 3 199
vertex 65 0 203
vertex 72 1 201
endloop
endfacet
facet normal 0.07 0.77 0.63
outer loop
vertex 72 1 201
vertex 65 0 203
vertex 69 -2 205
endloop
endfacet
facet normal -0.39 0.24 0.89
outer loop
vertex 77 23 198
vertex 67 3 199
vertex 81 22 200
endloop
endfacet
facet normal -0.3 0.18 0.94
outer loop
vertex 81 22 200
vertex 67 3 199
vertex 72 1 201
endloop
endfacet
facet normal 0.14 0.85 0.5
outer loop
vertex 79 25 194
vertex 77 23 198
vertex 84 23 196
endloop
endfacet
facet normal 0.086 0.95 0.3
outer loop
vertex 84 23 196
vertex 77 23 198
vertex 81 22 200
endloop
endfacet
facet normal 0.4 0.91 -0.096
outer loop
vertex 84 21 177
vertex 79 25 194
vertex 89 19 179
endloop
endfacet
facet normal 0.4 0.91 -0.096
outer loop
vertex 89 19 179
vertex 79 25 194
vertex 84 23 196
endloop
endfacet
facet normal 0.42 -0.07 -0.91
outer loop
vertex 76 -1 175
vertex 84 21 177
vertex 80 -3 177
endloop
endfacet
facet normal 0.35 -0.058 -0.93
outer loop
vertex 80 -3 177
vertex 84 21 177
vertex 89 19 179
endloop
endfacet
facet normal 0.44 0.9 0.023
outer loop
vertex 100 -11 103
vertex 76 -1 175
vertex 104 -13 104
endloop
endfacet
facet normal 0.44 0.9 0.021
outer loop
vertex 104 -13 104
vertex 76 -1 175
vertex 80 -3 177
endloop
endfacet
facet normal -0.2 0.09 0.98
outer loop
vertex 110 11 103
vertex 100 -11 103
vertex 114 9 104
endloop
endfacet
facet normal -0.2 0.09 0.98
outer loop
vertex 114 9 104
vertex 100 -11 103
vertex 104 -13 104
endloop
endfacet
facet normal 0.053 0.53 0.85
outer loop
vertex 112 14 101
vertex 110 11 103
vertex 116 12 102
endloop
endfacet
facet normal 0.053 0.53 0.85
outer loop
vertex 116 12 102
vertex 110 11 103
vertex 114 9 104
endloop
endfacet
facet normal 0.44 0.9 0.025
outer loop
vertex 122 10 70
vertex 112 14 101
vertex 126 8 72
endloop
endfacet
facet normal 0.44 0.9 0.028
outer loop
vertex 126 8 72
vertex 112 14 101
vertex 116 12 102
endloop
endfacet
facet normal 0.37 -0.17 -0.91
outer loop
vertex 77 -93 68
vertex 121 5 68
vertex 81 -95 70
endloop
endfacet
facet normal 0.37 -0.17 -0.91
outer loop
vertex 81 -95 70
vertex 121 5 68
vertex 125 3 70
endloop
endfacet
facet normal 0.52 0.22 -0.82
outer loop
vertex 121 5 68
vertex 122 10 70
vertex 125 3 70
endloop
endfacet
facet normal 0.52 0.22 -0.82
outer loop
vertex 125 3 70
vertex 122 10 70
vertex 126 8 72
endloop
endfacet
facet normal -0.46 -0.89 -0.025
outer loop
vertex 60 -55 97
vertex 67 -58 73
vertex 75 -62 66
endloop
endfacet
facet normal -0.4 -0.92 0.015
outer loop
vertex 60 -55 97
vertex 75 -62 66
vertex 89 -68 69
endloop
endfacet
facet normal -0.41 -0.91 -0.0018
outer loop
vertex 60 -55 97
vertex 89 -68 69
vertex 71 -60 122
endloop
endfacet
facet normal -0.46 -0.89 0.023
outer loop
vertex 60 -55 97
vertex 71 -60 122
vertex 69 -59 121
endloop
endfacet
facet normal 0.34 0.94 -0.02
outer loop
vertex 96 -14 66
vertex 88 -11 73
vertex 81 -8 97
endloop
endfacet
facet normal 0.44 0.9 0.039
outer loop
vertex 110 -21 69
vertex 96 -14 66
vertex 81 -8 97
endloop
endfacet
facet normal 0.4 0.92 -0.0095
outer loop
vertex 93 -13 122
vertex 110 -21 69
vertex 81 -8 97
endloop
endfacet
facet normal 0.3 0.95 0.045
outer loop
vertex 90 -12 121
vertex 93 -13 122
vertex 81 -8 97
endloop
endfacet
facet normal -0.58 0.25 -0.77
outer loop
vertex 75 -62 66
vertex 88 -11 73
vertex 96 -14 66
endloop
endfacet
facet normal -0.56 0.25 -0.79
outer loop
vertex 67 -58 73
vertex 88 -11 73
vertex 75 -62 66
endloop
endfacet
facet normal 0.17 -0.077 -0.98
outer loop
vertex 89 -68 69
vertex 96 -14 66
vertex 110 -21 69
endloop
endfacet
facet normal 0.18 -0.077 -0.98
outer loop
vertex 75 -62 66
vertex 96 -14 66
vertex 89 -68 69
endloop
endfacet
facet normal 0.85 -0.4 0.33
outer loop
vertex 71 -60 122
vertex 110 -21 69
vertex 93 -13 122
endloop
endfacet
facet normal 0.86 -0.38 0.35
outer loop
vertex 89 -68 69
vertex 110 -21 69
vertex 71 -60 122
endloop
endfacet
facet normal -0.28 0.12 0.95
outer loop
vertex 69 -59 121
vertex 93 -13 122
vertex 90 -12 121
endloop
endfacet
facet normal -0.37 0.17 0.91
outer loop
vertex 71 -60 122
vertex 93 -13 122
vertex 69 -59 121
endloop
endfacet
facet normal -0.87 0.39 -0.3
outer loop
vertex 67 -58 73
vertex 81 -8 97
vertex 88 -11 73
endloop
endfacet
facet normal -0.87 0.39 -0.3
outer loop
vertex 60 -55 97
vertex 81 -8 97
vertex 67 -58 73
endloop
endfacet
facet normal -0.84 0.38 0.38
outer loop
vertex 60 -55 97
vertex 90 -12 121
vertex 81 -8 97
endloop
endfacet
facet normal -0.84 0.38 0.38
outer loop
vertex 69 -59 121
vertex 90 -12 121
vertex 60 -55 97
endloop
endfacet
facet normal -0.42 -0.91 0.017
outer loop
vertex 95 -108 80
vertex 73 -98 72
vertex 75 -99 68
endloop
endfacet
facet normal -0.43 -0.9 0.041
outer loop
vertex 95 -108 80
vertex 75 -99 68
vertex 99 -110 78
endloop
endfacet
facet normal -0.45 -0.89 0
outer loop
vertex 95 -108 80
vertex 99 -110 78
vertex 97 -109 86
endloop
endfacet
facet normal -0.45 -0.89 0
outer loop
vertex 95 -108 80
vertex 97 -109 86
vertex 93 -107 85
endloop
endfacet
facet normal 0.36 0.93 0.091
outer loop
vertex 91 -62 68
vertex 90 -62 72
vertex 111 -71 80
endloop
endfacet
facet normal 0.39 0.92 0.046
outer loop
vertex 116 -73 78
vertex 91 -62 68
vertex 111 -71 80
endloop
endfacet
facet normal 0.38 0.92 0.027
outer loop
vertex 113 -72 86
vertex 116 -73 78
vertex 111 -71 80
endloop
endfacet
facet normal 0.22 0.97 0.088
outer loop
vertex 109 -71 85
vertex 113 -72 86
vertex 111 -71 80
endloop
endfacet
facet normal -0.89 0.39 -0.22
outer loop
vertex 75 -99 68
vertex 90 -62 72
vertex 91 -62 68
endloop
endfacet
facet normal -0.79 0.37 -0.49
outer loop
vertex 73 -98 72
vertex 90 -62 72
vertex 75 -99 68
endloop
endfacet
facet normal 0.31 -0.14 -0.94
outer loop
vertex 99 -110 78
vertex 91 -62 68
vertex 116 -73 78
endloop
endfacet
facet normal 0.33 -0.14 -0.94
outer loop
vertex 75 -99 68
vertex 91 -62 68
vertex 99 -110 78
endloop
endfacet
facet normal 0.85 -0.37 0.37
outer loop
vertex 97 -109 86
vertex 116 -73 78
vertex 113 -72 86
endloop
endfacet
facet normal 0.88 -0.4 0.27
outer loop
vertex 99 -110 78
vertex 116 -73 78
vertex 97 -109 86
endloop
endfacet
facet normal -0.22 0.097 0.97
outer loop
vertex 93 -107 85
vertex 113 -72 86
vertex 109 -71 85
endloop
endfacet
facet normal -0.2 0.087 0.98
outer loop
vertex 97 -109 86
vertex 113 -72 86
vertex 93 -107 85
endloop
endfacet
facet normal -0.3 0.14 0.94
outer loop
vertex 73 -98 72
vertex 111 -71 80
vertex 90 -62 72
endloop
endfacet
facet normal -0.29 0.12 0.95
outer loop
vertex 95 -108 80
vertex 111 -71 80
vertex 73 -98 72
endloop
endfacet
facet normal -0.86 0.37 -0.34
outer loop
vertex 95 -108 80
vertex 109 -71 85
vertex 111 -71 80
endloop
endfacet
facet normal -0.83 0.37 -0.41
outer loop
vertex 93 -107 85
vertex 109 -71 85
vertex 95 -108 80
endloop
endfacet
facet normal -0.36 -0.93 0.03
outer loop
vertex -4 -29 346
vertex -2 -30 339
vertex 6 -33 342
endloop
endfacet
facet normal -0.42 -0.89 -0.17
outer loop
vertex -4 -29 346
vertex 6 -33 342
vertex 24 -41 339
endloop
endfacet
facet normal -0.4 -0.92 -0.02
outer loop
vertex -4 -29 346
vertex 24 -41 339
vertex 26 -42 345
endloop
endfacet
facet normal -0.4 -0.92 -0.057
outer loop
vertex -4 -29 346
vertex 26 -42 345
vertex 22 -41 357
endloop
endfacet
facet normal 0.45 0.89 0
outer loop
vertex 12 -21 342
vertex 4 -17 339
vertex 2 -16 346
endloop
endfacet
facet normal 0.3 0.89 -0.35
outer loop
vertex 29 -28 339
vertex 12 -21 342
vertex 2 -16 346
endloop
endfacet
facet normal 0.42 0.9 0.089
outer loop
vertex 32 -30 345
vertex 29 -28 339
vertex 2 -16 346
endloop
endfacet
facet normal 0.42 0.91 -0.01
outer loop
vertex 28 -28 357
vertex 32 -30 345
vertex 2 -16 346
endloop
endfacet
facet normal 0.28 -0.14 -0.95
outer loop
vertex 6 -33 342
vertex 4 -17 339
vertex 12 -21 342
endloop
endfacet
facet normal 0.3 -0.14 -0.94
outer loop
vertex -2 -30 339
vertex 4 -17 339
vertex 6 -33 342
endloop
endfacet
facet normal -0.15 0.058 -0.99
outer loop
vertex 24 -41 339
vertex 12 -21 342
vertex 29 -28 339
endloop
endfacet
facet normal -0.13 0.067 -0.99
outer loop
vertex 6 -33 342
vertex 12 -21 342
vertex 24 -41 339
endloop
endfacet
facet normal 0.77 -0.38 -0.51
outer loop
vertex 26 -42 345
vertex 29 -28 339
vertex 32 -30 345
endloop
endfacet
facet normal 0.88 -0.34 -0.35
outer loop
vertex 24 -41 339
vertex 29 -28 339
vertex 26 -42 345
endloop
endfacet
facet normal 0.85 -0.39 0.35
outer loop
vertex 22 -41 357
vertex 32 -30 345
vertex 28 -28 357
endloop
endfacet
facet normal 0.85 -0.42 0.32
outer loop
vertex 26 -42 345
vertex 32 -30 345
vertex 22 -41 357
endloop
endfacet
facet normal -0.86 0.4 -0.3
outer loop
vertex -2 -30 339
vertex 2 -16 346
vertex 4 -17 339
endloop
endfacet
facet normal -0.86 0.4 -0.3
outer loop
vertex -4 -29 346
vertex 2 -16 346
vertex -2 -30 339
endloop
endfacet
facet normal -0.33 0.15 0.93
outer loop
vertex -4 -29 346
vertex 28 -28 357
vertex 2 -16 346
endloop
endfacet
facet normal -0.33 0.15 0.93
outer loop
vertex 22 -41 357
vertex 28 -28 357
vertex -4 -29 346
endloop
endfacet
facet normal -0.46 -0.88 0.11
outer loop
vertex 127 -35 80
vertex 106 -25 72
vertex 107 -26 68
endloop
endfacet
facet normal -0.39 -0.92 -0.046
outer loop
vertex 127 -35 80
vertex 107 -26 68
vertex 132 -37 78
endloop
endfacet
facet normal -0.38 -0.92 -0.027
outer loop
vertex 127 -35 80
vertex 132 -37 78
vertex 129 -36 86
endloop
endfacet
facet normal -0.57 -0.82 0.051
outer loop
vertex 127 -35 80
vertex 129 -36 86
vertex 126 -34 85
endloop
endfacet
facet normal 0.35 0.93 0.087
outer loop
vertex 123 11 68
vertex 122 11 72
vertex 144 2 80
endloop
endfacet
facet normal 0.42 0.9 -0.06
outer loop
vertex 148 0 78
vertex 123 11 68
vertex 144 2 80
endloop
endfacet
facet normal 0.47 0.88 0.068
outer loop
vertex 145 1 86
vertex 148 0 78
vertex 144 2 80
endloop
endfacet
facet normal 0.28 0.95 0.11
outer loop
vertex 142 2 85
vertex 145 1 86
vertex 144 2 80
endloop
endfacet
facet normal -0.89 0.39 -0.22
outer loop
vertex 107 -26 68
vertex 122 11 72
vertex 123 11 68
endloop
endfacet
facet normal -0.87 0.39 -0.31
outer loop
vertex 106 -25 72
vertex 122 11 72
vertex 107 -26 68
endloop
endfacet
facet normal 0.32 -0.14 -0.94
outer loop
vertex 132 -37 78
vertex 123 11 68
vertex 148 0 78
endloop
endfacet
facet normal 0.32 -0.14 -0.94
outer loop
vertex 107 -26 68
vertex 123 11 68
vertex 132 -37 78
endloop
endfacet
facet normal 0.85 -0.37 0.37
outer loop
vertex 129 -36 86
vertex 148 0 78
vertex 145 1 86
endloop
endfacet
facet normal 0.85 -0.37 0.37
outer loop
vertex 132 -37 78
vertex 148 0 78
vertex 129 -36 86
endloop
endfacet
facet normal -0.28 0.12 0.95
outer loop
vertex 126 -34 85
vertex 145 1 86
vertex 142 2 85
endloop
endfacet
facet normal -0.25 0.11 0.96
outer loop
vertex 129 -36 86
vertex 145 1 86
vertex 126 -34 85
endloop
endfacet
facet normal -0.29 0.13 0.95
outer loop
vertex 106 -25 72
vertex 144 2 80
vertex 122 11 72
endloop
endfacet
facet normal -0.3 0.14 0.95
outer loop
vertex 127 -35 80
vertex 144 2 80
vertex 106 -25 72
endloop
endfacet
facet normal -0.85 0.39 -0.34
outer loop
vertex 127 -35 80
vertex 142 2 85
vertex 144 2 80
endloop
endfacet
facet normal -0.88 0.39 -0.26
outer loop
vertex 126 -34 85
vertex 142 2 85
vertex 127 -35 80
endloop
endfacet
facet normal -0.39 -0.91 0.15
outer loop
vertex 13 10 346
vertex 15 8 339
vertex 23 5 342
endloop
endfacet
facet normal -0.37 -0.91 0.22
outer loop
vertex 13 10 346
vertex 23 5 342
vertex 41 -3 339
endloop
endfacet
facet normal -0.41 -0.91 0.053
outer loop
vertex 13 10 346
vertex 41 -3 339
vertex 44 -4 345
endloop
endfacet
facet normal -0.41 -0.91 0.015
outer loop
vertex 13 10 346
vertex 44 -4 345
vertex 40 -2 357
endloop
endfacet
facet normal 0.36 0.93 -0.03
outer loop
vertex 29 18 342
vertex 21 21 339
vertex 19 22 346
endloop
endfacet
facet normal 0.42 0.89 0.17
outer loop
vertex 47 10 339
vertex 29 18 342
vertex 19 22 346
endloop
endfacet
facet normal 0.4 0.92 0.02
outer loop
vertex 49 9 345
vertex 47 10 339
vertex 19 22 346
endloop
endfacet
facet normal 0.4 0.92 0.057
outer loop
vertex 45 10 357
vertex 49 9 345
vertex 19 22 346
endloop
endfacet
facet normal 0.3 -0.14 -0.94
outer loop
vertex 23 5 342
vertex 21 21 339
vertex 29 18 342
endloop
endfacet
facet normal 0.3 -0.14 -0.94
outer loop
vertex 15 8 339
vertex 21 21 339
vertex 23 5 342
endloop
endfacet
facet normal -0.14 0.063 -0.99
outer loop
vertex 41 -3 339
vertex 29 18 342
vertex 47 10 339
endloop
endfacet
facet normal -0.14 0.063 -0.99
outer loop
vertex 23 5 342
vertex 29 18 342
vertex 41 -3 339
endloop
endfacet
facet normal 0.88 -0.34 -0.35
outer loop
vertex 44 -4 345
vertex 47 10 339
vertex 49 9 345
endloop
endfacet
facet normal 0.8 -0.37 -0.46
outer loop
vertex 41 -3 339
vertex 47 10 339
vertex 44 -4 345
endloop
endfacet
facet normal 0.87 -0.36 0.32
outer loop
vertex 40 -2 357
vertex 49 9 345
vertex 45 10 357
endloop
endfacet
facet normal 0.88 -0.34 0.35
outer loop
vertex 44 -4 345
vertex 49 9 345
vertex 40 -2 357
endloop
endfacet
facet normal -0.86 0.4 -0.3
outer loop
vertex 15 8 339
vertex 19 22 346
vertex 21 21 339
endloop
endfacet
facet normal -0.84 0.42 -0.36
outer loop
vertex 13 10 346
vertex 19 22 346
vertex 15 8 339
endloop
endfacet
facet normal -0.32 0.16 0.93
outer loop
vertex 13 10 346
vertex 45 10 357
vertex 19 22 346
endloop
endfacet
facet normal -0.32 0.13 0.94
outer loop
vertex 40 -2 357
vertex 45 10 357
vertex 13 10 346
endloop
endfacet
facet normal -0.42 -0.91 0.012
outer loop
vertex 22 -41 357
vertex -4 -29 346
vertex -2 -30 341
endloop
endfacet
facet normal -0.35 -0.93 -0.12
outer loop
vertex 22 -41 357
vertex -2 -30 341
vertex 24 -41 351
endloop
endfacet
facet normal 0.36 0.92 0.15
outer loop
vertex 21 22 341
vertex 19 22 346
vertex 45 10 357
endloop
endfacet
facet normal 0.38 0.92 0.13
outer loop
vertex 47 10 351
vertex 21 22 341
vertex 45 10 357
endloop
endfacet
facet normal 0.87 -0.39 0.29
outer loop
vertex 22 -41 357
vertex 47 10 351
vertex 45 10 357
endloop
endfacet
facet normal 0.87 -0.39 0.29
outer loop
vertex 24 -41 351
vertex 47 10 351
vertex 22 -41 357
endloop
endfacet
facet normal 0.3 -0.14 -0.94
outer loop
vertex 24 -41 351
vertex 21 22 341
vertex 47 10 351
endloop
endfacet
facet normal 0.31 -0.14 -0.94
outer loop
vertex -2 -30 341
vertex 21 22 341
vertex 24 -41 351
endloop
endfacet
facet normal -0.33 0.15 0.93
outer loop
vertex -4 -29 346
vertex 45 10 357
vertex 19 22 346
endloop
endfacet
facet normal -0.33 0.15 0.93
outer loop
vertex 22 -41 357
vertex 45 10 357
vertex -4 -29 346
endloop
endfacet
facet normal -0.86 0.38 -0.34
outer loop
vertex -2 -30 341
vertex 19 22 346
vertex 21 22 341
endloop
endfacet
facet normal -0.83 0.38 -0.41
outer loop
vertex -4 -29 346
vertex 19 22 346
vertex -2 -30 341
endloop
endfacet
facet normal -0.44 -0.9 -0.011
outer loop
vertex 19 -20 309
vertex 15 -18 307
vertex 50 -34 202
endloop
endfacet
facet normal -0.44 -0.9 -0.011
outer loop
vertex 19 -20 309
vertex 50 -34 202
vertex 54 -36 204
endloop
endfacet
facet normal 0.44 0.9 0.011
outer loop
vertex 59 -15 202
vertex 24 1 307
vertex 28 -1 309
endloop
endfacet
facet normal 0.33 0.94 -0.027
outer loop
vertex 62 -16 204
vertex 59 -15 202
vertex 28 -1 309
endloop
endfacet
facet normal 0.85 -0.4 0.33
outer loop
vertex 19 -20 309
vertex 62 -16 204
vertex 28 -1 309
endloop
endfacet
facet normal 0.87 -0.35 0.34
outer loop
vertex 54 -36 204
vertex 62 -16 204
vertex 19 -20 309
endloop
endfacet
facet normal 0.5 -0.2 -0.84
outer loop
vertex 54 -36 204
vertex 59 -15 202
vertex 62 -16 204
endloop
endfacet
facet normal 0.37 -0.17 -0.91
outer loop
vertex 50 -34 202
vertex 59 -15 202
vertex 54 -36 204
endloop
endfacet
facet normal -0.37 0.17 0.91
outer loop
vertex 15 -18 307
vertex 28 -1 309
vertex 24 1 307
endloop
endfacet
facet normal -0.37 0.17 0.91
outer loop
vertex 19 -20 309
vertex 28 -1 309
vertex 15 -18 307
endloop
endfacet
facet normal -0.85 0.4 -0.34
outer loop
vertex 50 -34 202
vertex 24 1 307
vertex 59 -15 202
endloop
endfacet
facet normal -0.85 0.4 -0.34
outer loop
vertex 15 -18 307
vertex 24 1 307
vertex 50 -34 202
endloop
endfacet
facet normal -0.45 -0.89 -0.011
outer loop
vertex 7 -11 347
vertex 5 -10 347
vertex 18 -16 307
endloop
endfacet
facet normal -0.45 -0.89 -0.011
outer loop
vertex 7 -11 347
vertex 18 -16 307
vertex 20 -17 307
endloop
endfacet
facet normal 0.45 0.89 0.022
outer loop
vertex 24 -3 307
vertex 10 3 347
vertex 12 2 347
endloop
endfacet
facet normal 0.45 0.89 0.022
outer loop
vertex 26 -4 307
vertex 24 -3 307
vertex 12 2 347
endloop
endfacet
facet normal 0.87 -0.34 0.36
outer loop
vertex 7 -11 347
vertex 26 -4 307
vertex 12 2 347
endloop
endfacet
facet normal 0.85 -0.39 0.34
outer loop
vertex 20 -17 307
vertex 26 -4 307
vertex 7 -11 347
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 20 -17 307
vertex 24 -3 307
vertex 26 -4 307
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 18 -16 307
vertex 24 -3 307
vertex 20 -17 307
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 5 -10 347
vertex 12 2 347
vertex 10 3 347
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 7 -11 347
vertex 12 2 347
vertex 5 -10 347
endloop
endfacet
facet normal -0.85 0.39 -0.36
outer loop
vertex 18 -16 307
vertex 10 3 347
vertex 24 -3 307
endloop
endfacet
facet normal -0.88 0.34 -0.34
outer loop
vertex 5 -10 347
vertex 10 3 347
vertex 18 -16 307
endloop
endfacet
facet normal 0.89 -0.4 0.2
outer loop
vertex 74 -133 77
vertex 148 33 77
vertex 152 44 81
endloop
endfacet
facet normal 0.91 -0.4 -0.036
outer loop
vertex 71 -140 79
vertex 74 -133 77
vertex 152 44 81
endloop
endfacet
facet normal 0.85 -0.38 0.38
outer loop
vertex 67 -144 84
vertex 71 -140 79
vertex 152 44 81
endloop
endfacet
facet normal 0.83 -0.37 0.42
outer loop
vertex 62 -145 93
vertex 67 -144 84
vertex 152 44 81
endloop
endfacet
facet normal 0.86 -0.39 0.34
outer loop
vertex -15 -111 325
vertex 62 -145 93
vertex 152 44 81
endloop
endfacet
facet normal 0.84 -0.47 0.28
outer loop
vertex -16 -108 333
vertex -15 -111 325
vertex 152 44 81
endloop
endfacet
facet normal 0.87 -0.32 0.38
outer loop
vertex -16 -102 338
vertex -16 -108 333
vertex 152 44 81
endloop
endfacet
facet normal 0.86 -0.4 0.33
outer loop
vertex -13 -93 341
vertex -16 -102 338
vertex 152 44 81
endloop
endfacet
facet normal 0.86 -0.38 0.34
outer loop
vertex 61 72 341
vertex -13 -93 341
vertex 152 44 81
endloop
endfacet
facet normal 0.89 -0.29 0.34
outer loop
vertex 64 79 339
vertex 61 72 341
vertex 152 44 81
endloop
endfacet
facet normal 0.81 -0.47 0.34
outer loop
vertex 69 84 334
vertex 64 79 339
vertex 152 44 81
endloop
endfacet
facet normal 0.86 -0.37 0.34
outer loop
vertex 73 85 325
vertex 69 84 334
vertex 152 44 81
endloop
endfacet
facet normal 0.9 -0.27 0.34
outer loop
vertex 150 51 92
vertex 73 85 325
vertex 152 44 81
endloop
endfacet
facet normal -0.84 0.37 -0.4
outer loop
vertex 146 46 79
vertex 143 35 75
vertex 69 -131 75
endloop
endfacet
facet normal -0.78 0.35 -0.51
outer loop
vertex 146 46 79
vertex 69 -131 75
vertex 65 -137 77
endloop
endfacet
facet normal -0.87 0.39 -0.31
outer loop
vertex 146 46 79
vertex 65 -137 77
vertex 61 -142 82
endloop
endfacet
facet normal -0.86 0.38 -0.34
outer loop
vertex 146 46 79
vertex 61 -142 82
vertex 57 -143 91
endloop
endfacet
facet normal -0.86 0.38 -0.34
outer loop
vertex 146 46 79
vertex 57 -143 91
vertex -20 -109 323
endloop
endfacet
facet normal -0.86 0.37 -0.35
outer loop
vertex 146 46 79
vertex -20 -109 323
vertex -22 -106 331
endloop
endfacet
facet normal -0.85 0.41 -0.32
outer loop
vertex 146 46 79
vertex -22 -106 331
vertex -21 -100 336
endloop
endfacet
facet normal -0.86 0.4 -0.33
outer loop
vertex 146 46 79
vertex -21 -100 336
vertex -18 -91 339
endloop
endfacet
facet normal -0.86 0.38 -0.34
outer loop
vertex 146 46 79
vertex -18 -91 339
vertex 55 74 339
endloop
endfacet
facet normal -0.85 0.39 -0.34
outer loop
vertex 146 46 79
vertex 55 74 339
vertex 59 81 337
endloop
endfacet
facet normal -0.87 0.35 -0.34
outer loop
vertex 146 46 79
vertex 59 81 337
vertex 63 86 332
endloop
endfacet
facet normal -0.81 0.48 -0.34
outer loop
vertex 146 46 79
vertex 63 86 332
vertex 68 88 323
endloop
endfacet
facet normal -0.84 0.42 -0.34
outer loop
vertex 146 46 79
vertex 68 88 323
vertex 145 53 90
endloop
endfacet
facet normal 0.32 -0.14 -0.94
outer loop
vertex 69 -131 75
vertex 143 35 75
vertex 74 -133 77
endloop
endfacet
facet normal 0.32 -0.14 -0.94
outer loop
vertex 74 -133 77
vertex 143 35 75
vertex 148 33 77
endloop
endfacet
facet normal 0.11 -0.38 -0.92
outer loop
vertex 65 -137 77
vertex 69 -131 75
vertex 71 -140 79
endloop
endfacet
facet normal 0.22 -0.35 -0.91
outer loop
vertex 71 -140 79
vertex 69 -131 75
vertex 74 -133 77
endloop
endfacet
facet normal 0 -0.71 -0.71
outer loop
vertex 61 -142 82
vertex 65 -137 77
vertex 67 -144 84
endloop
endfacet
facet normal -0.13 -0.72 -0.68
outer loop
vertex 67 -144 84
vertex 65 -137 77
vertex 71 -140 79
endloop
endfacet
facet normal -0.28 -0.93 -0.23
outer loop
vertex 57 -143 91
vertex 61 -142 82
vertex 62 -145 93
endloop
endfacet
facet normal -0.24 -0.94 -0.24
outer loop
vertex 62 -145 93
vertex 61 -142 82
vertex 67 -144 84
endloop
endfacet
facet normal -0.38 -0.93 0.011
outer loop
vertex -20 -109 323
vertex 57 -143 91
vertex -15 -111 325
endloop
endfacet
facet normal -0.38 -0.93 0.011
outer loop
vertex -15 -111 325
vertex 57 -143 91
vertex 62 -145 93
endloop
endfacet
facet normal -0.38 -0.89 0.24
outer loop
vertex -22 -106 331
vertex -20 -109 323
vertex -16 -108 333
endloop
endfacet
facet normal -0.45 -0.85 0.26
outer loop
vertex -16 -108 333
vertex -20 -109 323
vertex -15 -111 325
endloop
endfacet
facet normal -0.49 -0.51 0.71
outer loop
vertex -21 -100 336
vertex -22 -106 331
vertex -16 -102 338
endloop
endfacet
facet normal -0.42 -0.58 0.7
outer loop
vertex -16 -102 338
vertex -22 -106 331
vertex -16 -108 333
endloop
endfacet
facet normal -0.42 -0.16 0.89
outer loop
vertex -18 -91 339
vertex -21 -100 336
vertex -13 -93 341
endloop
endfacet
facet normal -0.42 -0.16 0.89
outer loop
vertex -13 -93 341
vertex -21 -100 336
vertex -16 -102 338
endloop
endfacet
facet normal -0.28 0.12 0.95
outer loop
vertex 55 74 339
vertex -18 -91 339
vertex 61 72 341
endloop
endfacet
facet normal -0.32 0.14 0.94
outer loop
vertex 61 72 341
vertex -18 -91 339
vertex -13 -93 341
endloop
endfacet
facet normal -0.21 0.38 0.9
outer loop
vertex 59 81 337
vertex 55 74 339
vertex 64 79 339
endloop
endfacet
facet normal -0.19 0.34 0.92
outer loop
vertex 64 79 339
vertex 55 74 339
vertex 61 72 341
endloop
endfacet
facet normal 0 0.71 0.71
outer loop
vertex 63 86 332
vertex 59 81 337
vertex 69 84 334
endloop
endfacet
facet normal 0 0.71 0.71
outer loop
vertex 69 84 334
vertex 59 81 337
vertex 64 79 339
endloop
endfacet
facet normal 0.36 0.85 0.39
outer loop
vertex 68 88 323
vertex 63 86 332
vertex 73 85 325
endloop
endfacet
facet normal 0.24 0.95 0.21
outer loop
vertex 73 85 325
vertex 63 86 332
vertex 69 84 334
endloop
endfacet
facet normal 0.38 0.93 -0.015
outer loop
vertex 145 53 90
vertex 68 88 323
vertex 150 51 92
endloop
endfacet
facet normal 0.5 0.86 0.04
outer loop
vertex 150 51 92
vertex 68 88 323
vertex 73 85 325
endloop
endfacet
facet normal 0.43 0.2 -0.88
outer loop
vertex 143 35 75
vertex 146 46 79
vertex 148 33 77
endloop
endfacet
facet normal 0.37 0.2 -0.91
outer loop
vertex 148 33 77
vertex 146 46 79
vertex 152 44 81
endloop
endfacet
facet normal 0.42 0.78 -0.46
outer loop
vertex 146 46 79
vertex 145 53 90
vertex 152 44 81
endloop
endfacet
facet normal 0.48 0.78 -0.41
outer loop
vertex 152 44 81
vertex 145 53 90
vertex 150 51 92
endloop
endfacet
endsolid stand
```

A simple block model, extruded from the outlines on the drawings. The detailed 3D design is the next step.

## Step by step

<img src="Docs/Art/timeline.svg" alt="Done: idea, drawings, control, simulation. Next: 3D design. Later: materials, learning, electronics, prototype" width="100%">

Open a step to see what it covers.

<details>
<summary><b>1. Idea ✓</b></summary>
<br>

A stand that finds its own balance instead of leaving that to you. [Where it came from](#where-the-idea-came-from). Ideas that were tried and rejected are in [Design decisions](Docs/Design%20decisions.md).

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
<summary><b>6. Materials, weight and cost</b></summary>
<br>

Choose the final material and process for each part, using the masses from the 3D model. The stand is about 3.3 kg, with 1.28 kg of that in the steel plate, and one prototype costs about US$919 in parts. Both should come down. Compare less ballast, a wider base and thinner parts, and re-run the push and slope tests on each. [Material choices so far](Docs/Material%20choices.md)

</details>

<details>
<summary><b>7. Learning</b></summary>
<br>

Add reinforcement learning on top of the control program. It makes small corrections while the safety checks stay in charge, and it has to beat the current program on pushes and slopes it has never seen.

</details>

<details>
<summary><b>8. Electronics</b></summary>
<br>

Turn the block diagram into a circuit design: four load cells, three motors, a dial, an ESP32-S3 and a two-cell battery.

</details>

<details>
<summary><b>9. Prototype</b></summary>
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
<td width="33%" align="center"><img src="Docs/Art/concept-empty.webp" alt="Concept image of the empty stand" width="100%"><br><sub>Empty</sub></td>
<td width="33%" align="center"><img src="Docs/Art/concept-upright.webp" alt="Concept image of the stand holding an iPad upright" width="100%"><br><sub>iPad upright</sub></td>
<td width="33%" align="center"><img src="Docs/Art/concept-sideways.webp" alt="Concept image of the stand holding an iPad sideways" width="100%"><br><sub>iPad sideways</sub></td>
</tr>
</table>

<sub>AI-generated, for illustrative purposes only. Some details differ from the design.</sub>

A sprung jaw closes on the top edge by itself, from a small iPhone on its side to a 13-inch iPad. It needs no motor and no power. A simpler bottom ledge was tested first, and it lost the device in about half of the bump and carry tests. [See the comparison](Docs/Design%20decisions.md#the-grip-is-a-ledge-enough).

## What's inside

<img align="right" src="Docs/Art/concept-exploded.webp" alt="Concept image of the whole stand taken apart" width="46%">

**It never needs its motors to stay standing.** Worm gears hold every joint with no power, and slip clutches let you move it by hand with a flat battery.

- **Four load cells** in the feet find the balance point.
- **Three worm-gear joints** set the angle and shift the weight.
- **A slip clutch in each joint** protects gears and fingers.
- **A 1.28 kg steel plate** keeps the weight low.
- **An ESP32-S3** checks the balance 100 times a second.
- **Two 18650 cells** charge over USB-C.

[Every part, with prices](Docs/Materials%20list.md)

<br clear="both">

<p align="center">
<img src="Docs/Art/concept-base.webp" alt="Concept image of the base from above, with four load cells, two battery cells and a circuit board" width="70%">
<br><sub>Inside the base: four load cells, two battery cells, the main board and the tilt dial. The shoulder motor is not shown.</sub>
</p>

<sub>AI-generated, for illustrative purposes only. Some details differ from the design.</sub>

## Materials

**Nothing is final yet.** Each part has a working choice, so that weight and price could be estimated. These are the trade-offs still to settle.

| Part | Working choice | Also considering | The trade-off |
|---|---|---|---|
| Arm links | 6061 aluminium | Printed nylon, die casting | Weight against flex and cost |
| Ballast plate | Mild steel | Less steel, wider base | Weight against desk space |
| Cradle | Aluminium plate | Bent sheet, printed nylon | Weight high up against stiffness |
| Base cover | ABS or PETG | Bent aluminium sheet | Cost and radio signal against feel |
| Worm wheels | Bronze | Acetal | Load and wear against noise and cost |

A first calculation for the arm links, under the worst load the design allows:

<img src="Docs/Art/materials.svg" alt="Both arm links weigh 304 grams in aluminium, 204 in magnesium, 105 in printed nylon and 143 in printed PETG. Flex at the screen is 0.02, 0.03, 0.75 and 0.83 degrees" width="100%">

Nylon would save about 200 g, but its flex uses up most of the 1 degree accuracy target. The bigger saving is the 1,280 g steel plate. [Full comparison and next steps](Docs/Material%20choices.md)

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
| Mechanical design | [Design decisions](Docs/Design%20decisions.md) · [Specifications](Docs/Design%20specifications.md) · [Material choices](Docs/Material%20choices.md) · [Materials list](Docs/Materials%20list.md) |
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
