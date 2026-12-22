"""S14, Chapter 9, fig:wgt-field (sec:wgt-weight). (a) The Earth, not to scale, with four small bodies on its surface at
90, 25, 155 and 270 degrees; the weight of each points to the centre. (b) Three bodies of 1, 2 and 3 kg, dropped near
the ground, with their weights 9.81, 19.6 and 29.4 N (m g with g = 9.81 m/s^2), drawn to one scale: the weight of
each kilogram is 9.81 N for all three.
"""

import math

import numpy as np

from _s14_09a import G

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 0.026                     # units of the drawing for each newton in (b)
MASSES = (1.0, 2.0, 3.0)

ALT = ("Two panels. (a) A circle marked Earth, with four small squares on its edge: at the top, the bottom, the left "
       "and the upper right. From each square an arrow points toward the centre of the circle; the top one is "
       "marked weight. (b) Three squares in the air above a hatched ground line, marked 1 kg, 2 kg and 3 kg, each larger "
       "than the one before. From each an arrow points down, marked 9.81 N, 19.6 N and 29.4 N; the arrows are one, "
       "two and three times as long. Under them the words 9.81 N for each kilogram.")


@figure("s14-09-field", size=(5.3, 2.2), panels=2, ratios=(1.0, 1.25), alt=ALT)
def field(a, b):
    R = 0.75
    a.circle((0.0, 0.0), R, color="ink", width=style.VECTOR, fill="muted!12")
    a.text((0.0, -0.08), "Earth", pos="center")
    for i, ang in enumerate((90.0, 25.0, 155.0, 270.0)):
        u = np.array([math.cos(math.radians(ang)), math.sin(math.radians(ang))])
        bx = ph.block(a, tuple((R + 0.07) * u), w=0.14, h=0.14, angle=ang - 90.0)
        ph.force(a, bx.center, -0.38 * u, kind="weight")
        if i == 0:
            a.text((0.09, 0.88), "weight", pos="right", gap=4, color="series1")   # above the outline of the Earth

    ph.ground(b, -0.3, 2.3, 0.0)
    for i, m in enumerate(MASSES):
        s = 0.16 + 0.06 * m
        x = 0.35 + 0.85 * i
        top = 1.3
        bx = ph.block(b, (x, top - s / 2), w=s, h=s)
        b.text((x - s / 2, top - s / 2), f"{m:.0f} kg", pos="left", gap=3)
        w = m * G
        ph.force(b, bx.side("bottom"), (0.0, -K * w), kind="weight")
        b.text((x, top - s - K * w / 2), f"{w:.3g} N", pos="right", gap=4, color="series1")
    b.text((1.2, -0.2), "9.81 N for each kilogram", pos="below", gap=2)
