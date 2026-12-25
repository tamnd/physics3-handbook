"""S15, Chapter 4, fig:cen-exr-hills (exr:cen-hills). A coaster track over hatched ground (the level of zero), drawn
to scale at S units of the drawing for each metre: between the knots of KNOTS it follows half a cosine wave, flat at
each top and bottom. A is on the top of a hill 35.0 m high, B on the ground, C on the top of a hill 28.0 m high and D
on the top of a hill 36.0 m high (HL_* of _s15_04c.py). The cart stands at A with an open arrow of its velocity,
4.0 m/s. Double arrows mark the heights of A, C and D.
"""

import math

from _s15_03a import open_arrow
from _s15_04c import HL_HA, HL_HC, HL_HD, HL_V

from phb.figlib import figure, style
from phb.figlib import physics as ph

S = 0.056                     # units of the drawing for each metre
KNOTS = [(0.0, 26.0), (10.0, HL_HA), (30.0, 0.0), (47.0, HL_HC), (58.0, 12.0), (72.0, HL_HD), (86.0, 16.0)]
POINTS = {"A": KNOTS[1], "B": KNOTS[2], "C": KNOTS[3], "D": KNOTS[5]}
assert (HL_HA, HL_HC, HL_HD, HL_V) == (35.0, 28.0, 36.0, 4.0)

ALT = ("A roller coaster track over hatched ground. From the left it rises to the top of a hill at A, where a small "
       "cart stands with an open arrow to the right marked 4.0 m/s. The track falls to the ground at B, rises over a "
       "lower hill at C, dips, and rises to a hill at D, a little higher than A, then falls away to the right. "
       "Double arrows from the ground up to A, C and D are marked 35.0 m, 28.0 m and 36.0 m.")


def height(x):
    for (x0, h0), (x1, h1) in zip(KNOTS, KNOTS[1:]):
        if x0 <= x <= x1:
            return h0 + (h1 - h0) * (1 - math.cos(math.pi * (x - x0) / (x1 - x0))) / 2
    raise ValueError(x)


@figure("s15-04-exr-hills", size=(5.2, 2.2), alt=ALT)
def hills(c):
    x_end = KNOTS[-1][0]
    ph.ground(c, -0.05, x_end * S + 0.05, 0.0)
    pts = [(x * S, height(x) * S) for x in (x_end * i / 300 for i in range(301))]
    c.path(pts, color="ink", width=style.CURVE)
    xa, ha = POINTS["A"]
    ph.cart(c, (xa * S, ha * S), w=0.28, h=0.09, color="muted", k=0.6)
    open_arrow(c, (xa * S + 0.2, ha * S + 0.12), (xa * S + 0.72, ha * S + 0.12), w=0.03, head=0.11)
    c.label((xa * S + 0.72, ha * S + 0.12), r"4.0\,\mathrm{m/s}", pos="right", gap=3)
    for name, (x, h) in POINTS.items():
        if h > 0:
            ph.dimension(c, (x * S, 0.0), (x * S, h * S - 0.03), None, offset=0.0)
            c.label((x * S, 0.3), rf"{h:.1f}\,\mathrm{{m}}", pos="right", gap=3)
        pos = "below" if h == 0 else "above"
        c.label((x * S, h * S + (0.22 if name == "A" else 0.0)), rf"\mathrm{{{name}}}", pos=pos, gap=4)
