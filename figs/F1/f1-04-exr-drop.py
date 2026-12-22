"""F1, Chapter 4, fig:dan-exr-drop. A drop of water that wobbles: three shapes in a row, a long ellipse, the round
drop of radius R and a flat ellipse, with arrows between them in both directions and arrows on the long shape that
point toward the round one.
"""

import math

from phb.figlib import WIDE, figure, style, tint

R = 0.42
SHAPES = [(0.6, 0.78, 1.28), (2.1, 1.0, 1.0), (3.6, 1.28, 0.78)]     # x, the factor across, the factor up

ALT = ("Three shapes of a drop in a row, shaded in the accent. On the left a tall ellipse marked long, in the middle "
       "a circle marked round with its radius drawn and marked R, on the right a wide ellipse marked flat. Double "
       "arrows join the left shape to the middle one and the middle one to the right one. Two short arrows at the top "
       "and the bottom of the tall ellipse point in toward its centre.")


def ellipse(c, x, ax, ay):
    pts = [(x + R * ax * math.cos(2 * math.pi * k / 96), 0.8 + R * ay * math.sin(2 * math.pi * k / 96))
           for k in range(96)]
    c.path(pts, color="accent", width=0.8, closed=True, fill=tint("accent", 0.8))


@figure("f1-04-exr-drop", size=(WIDE, 1.7), alt=ALT)
def exr_drop(c):
    for (x, ax, ay), name in zip(SHAPES, ("long", "round", "flat")):
        ellipse(c, x, ax, ay)
        c.text((x, -0.02), name, pos="below", gap=2)
    c.path([(2.1, 0.8), (2.1 + R, 0.8)], color="ink", width=0.7)
    c.point((2.1, 0.8), r=1.4)
    c.label((2.1 + R / 2, 0.8), "R", pos="above", gap=2)
    for x0, x1 in ((0.6 + R * 0.78 + 0.12, 2.1 - R - 0.12), (2.1 + R + 0.12, 3.6 - R * 1.28 - 0.12)):
        c.arrow((x0, 0.8), (x1, 0.8), both=True, width=style.VECTOR)
    for s in (1, -1):
        y0 = 0.8 + s * (R * 1.28 + 0.2)
        c.arrow((0.6, y0), (0.6, y0 - s * 0.15), color="ink", width=style.VECTOR)
