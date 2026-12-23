"""B1, Chapter 7, fig:bol-evaporation, Section 2 (evaporation below the boiling point). Molecules at the surface of
water, not to scale. (a) In open air a few fast molecules leave the surface and the wind carries them away. (b) In a
closed jar the vapour builds up until as many molecules return to the water each second as leave it. The positions
come from a fixed random seed, so the drawing is the same each time."""

import random

from phb.figlib import figure

W, LEVEL, TOP = 4.0, 1.3, 3.4

ALT = ("Two drawings of water with molecules as dots, packed close in the water. (a) Open air: three dots above "
       "the surface move up and away along arrows, and an arrow labelled wind points to the right above them. "
       "(b) A closed jar with a lid: dots fill the space above the water, with some arrows pointing up away from "
       "the surface and as many pointing down into it. The space above is labelled vapour, and the water in both "
       "drawings is labelled water.")


def liquid(rng):
    pts = []
    for i in range(10):
        for j in range(4):
            x = 0.25 + i * (W - 0.5) / 9 + rng.uniform(-0.08, 0.08)
            y = 0.2 + j * 0.3 + rng.uniform(-0.05, 0.05)
            pts.append((x, y))
    return pts


def water(cv, rng):
    cv.region([(0, 0), (W, 0), (W, LEVEL), (0, LEVEL)], color="accent", k=0.8)
    cv.segment((0, LEVEL), (W, LEVEL), color="accent", width=0.8)
    for p in liquid(rng):
        cv.point(p, color="ink", r=1.3)


@figure("b1-07-evaporation", size=(4.8, 2.2), panels=2, alt=ALT)
def evaporation(a, b):
    rng = random.Random(7)
    water(a, rng)
    for (x0, y0), (x1, y1) in (((0.9, 1.6), (1.5, 2.4)), ((2.2, 1.9), (2.8, 2.8)), ((3.0, 1.55), (3.5, 2.2))):
        a.point((x0, y0), color="accent", r=1.8)
        a.arrow((x0, y0), (x1, y1), color="accent", width=0.7)
    a.arrow((0.4, 3.15), (2.6, 3.15), color="muted", width=1.0)
    a.text((2.6, 3.15), "wind", pos="right")
    a.text((W / 2, 0.0), "water", pos="below")
    a.caption = "open air"
    a.view(-0.3, W + 0.3, -0.6, TOP + 0.3)

    water(b, rng)
    b.polyline([(0, TOP), (0, 0), (W, 0), (W, TOP)], color="ink", width=1.2)
    b.region([(-0.15, TOP), (W + 0.15, TOP), (W + 0.15, TOP + 0.18), (-0.15, TOP + 0.18)], color="muted", k=0.3)
    gas = [(0.4, 2.9), (1.1, 2.3), (1.7, 3.0), (2.4, 2.5), (3.1, 2.95), (3.6, 2.2), (0.6, 1.9), (2.9, 1.95),
           (1.6, 1.7), (2.2, 1.95)]
    for p in gas:
        b.point(p, color="accent", r=1.6)
    for p, d in (((1.6, 1.7), (0.25, 0.45)), ((2.9, 1.95), (0.2, 0.45)), ((0.6, 1.9), (0.3, -0.45)),
                 ((2.2, 1.95), (-0.25, -0.5))):
        b.arrow(p, (p[0] + d[0], p[1] + d[1]), color="accent", width=0.7)
    b.text((W / 2, 2.75), "vapour", pos="center", halo=True)
    b.text((W / 2, 0.0), "water", pos="below")
    b.caption = "closed jar"
    b.view(-0.3, W + 0.3, -0.6, TOP + 0.3)
