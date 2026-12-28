"""Q2, Chapter 8, fig:hyd-three-pictures. The state 2p_z as a cut, as 900 dots and as a surface that holds 90 percent.
"""

import math
import os
import sys

from phb.figlib import FULL, figure

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_08 import near, radial  # noqa: E402
from _q2_08b import Orbital, bar, cut, dots  # noqa: E402

STATE = Orbital(2, 1)
PART = math.sqrt(0.01672)  # |psi| on the surface, as a part of its largest value
DOTS = dots(2, 1, 900, 1931)
R = radial(2, 1)


def held(part):
    """The chance to find the electron where |psi| is above part times its largest value."""
    total, m = 0.0, 1200
    for i in range(m):
        c = (i + 0.5) / m
        q = STATE.band(0, part * abs(R(2)) / c)
        if q:
            total += sum((R(r) * r) ** 2 for r in (q[0] + (q[1] - q[0]) * (j + 0.5) / 200 for j in range(200))) * (q[1] - q[0]) / 200 * 3 * c * c / m
    return total


SHAPE = STATE.shape(0, STATE.arcs[0], PART)
assert near(held(PART), 0.900, 3), held(PART)
assert abs(max(z for _, z in SHAPE) - 9.13) < 0.02 and abs(max(x for x, _ in SHAPE) - 6.32) < 0.02, (max(z for _, z in SHAPE), max(x for x, _ in SHAPE))
assert all(abs(x) < 11.4 and abs(z) < 13.4 for x, z in DOTS)
ALT = ("Three pictures of the same state, one above and one below the middle. a: two rounded spots in three tones, the upper one red, the lower one grey, with a white strip between "
       "them. b: two clouds of dots with the same place and size, one above and one below, and nearly no dots at the height of the proton. c: two smooth "
       "bodies like flattened balls, the upper one red with a plus sign, the lower one white with a minus sign.")


def width(z):
    """The radius of the surface at the height z."""
    f = lambda x: math.hypot(x, z) * math.exp(-math.hypot(x, z) / 2) * z / math.hypot(x, z) - PART * 2 / math.e  # noqa: E731
    a, b = 0.0, 12.0
    for _ in range(50):
        h = (a + b) / 2
        a, b = (h, b) if f(h) > 0 else (a, h)
    return a


@figure("q2-08-three-pictures", size=(FULL, 2.6), panels=3, share=False, alt=ALT)
def pictures(*panels):
    for p in panels:
        p.view(-11.5, 11.5, -13.5, 13.5)
    a, b, c = panels
    cut(a, 2, 1, (0, 0), 1)
    a.point((0, 0), color="ink", r=0.7)
    bar(a, 11, -13, 1, 5)
    a.caption = "a cut"
    for q in DOTS:
        b.point(q, color="ink", r=0.5)
    b.caption = "900 measurements"
    for s, tint in ((1, "accent!40"), (-1, "white")):
        c.path([(x, s * z) for x, z in SHAPE], color="ink", width=0.9, closed=True, fill=tint, layer=1)
        for z in (1.6, 3.4, 5.4, 7.4):
            w = width(z)
            c.path([(w * math.cos(math.radians(t)), s * z - 0.16 * w * math.sin(math.radians(t))) for t in range(0, 181, 5)], color="muted", width=0.5, layer=2)
        c.label((0, s * 4.4), "+" if s > 0 else "-", pos="center")
    c.caption = "a surface"
