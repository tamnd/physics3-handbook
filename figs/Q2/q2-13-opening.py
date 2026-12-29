"""Q2, Chapter 13, fig:tdp-opening. The beam of Rabi between its magnets, and the resonance of lithium 7.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_13 import CURVE, near  # noqa: E402

M, UP = 0.16, 1.6  # the slope between the magnets; the page shows the bends too large
K = 0.672 / 1.755  # the bend in the magnets that brings the beam back onto the detector
S0 = 1.3 * K - M


def beam(x, turned=False):
    """The height of the beam at the place x; a turned nucleus is bent the wrong way by the second magnet."""
    if x < -3.5:
        return S0 * (x + 4.2)
    if x < -2.2:
        return S0 * (x + 4.2) - K / 2 * (x + 3.5) ** 2
    if x < 2.2:
        return -M * x
    s = -1 if turned else 1
    d = min(x, 3.5) - 2.2
    return -M * x + s * K / 2 * d * d + max(x - 3.5, 0) * s * K * 1.3


assert near(beam(4.2), 0, 9) and near(beam(4.2, True), -1.344, 3) and near(min(p for _, p in CURVE), 61.2, 9)
ALT = ("Picture a: the way of a beam from left to right through a magnet A, a long middle magnet with a red wire loop in its middle, and a "
       "magnet B. The beam rises from the source, is bent down in A, runs straight on through the loop, is bent back up in B and hits the detector. "
       "A dashed red way leaves it in B, is bent further down and misses the detector. Picture b: the beam in percent against the "
       "field from 0.330 to 0.348 tesla. It stays near 100, falls to 61 at 0.338 and is back near 100 at 0.344.")


@figure("q2-13-opening", size=(FULL, 2.6), panels=2, share=False, ratios=(3, 2), alt=ALT)
def opening(a, b):
    for x0, x1, name in ((-3.5, -2.2, "A"), (2.2, 3.5, "B")):
        a.region([(x0, -2.3), (x1, -2.3), (x1, 1.9), (x0, 1.9)], color="muted", k=0.7, edge="ink")
        a.text(((x0 + x1) / 2, 1.9), name, pos="above", gap=3)
    a.region([(-1.9, -2.3), (1.9, -2.3), (1.9, 1.9), (-1.9, 1.9)], color="muted", k=0.88, edge="ink")
    a.text((0, 1.9), "steady field", pos="above", gap=3)
    a.path([(-0.6, -0.65), (0.6, -0.65), (0.6, 0.65), (-0.6, 0.65)], color="accent", width=style.VECTOR, closed=True)
    a.text((0, -0.65), "loop", pos="below", color="accent", gap=4)
    xs = [-4.2 + 0.1 * i for i in range(85)]
    a.path([(x, UP * beam(x, True)) for x in xs if x >= 2.15], color="accent", width=style.VECTOR, dash="dashed", arrow="->")
    a.path([(x, UP * beam(x)) for x in xs], color="ink", width=style.CURVE)
    a.point((-4.2, 0), color="ink", r=2.2)
    a.segment((4.25, -0.45), (4.25, 0.45), color="ink", width=2 * style.CURVE)
    a.text((-4.2, 0), "source", pos="below", gap=8)
    a.text((4.25, 0.45), "detector", pos="above", gap=4)
    a.view(-4.9, 4.9, -2.8, 2.6)
    f = ph.Frame(b, (0.33, 0.35), (50, 105), box=(0, 0, 3.4, 3.4))
    f.axes("B_0", "", "T", "", xticks=(0.33, 0.34, 0.35), yticks=(60, 80, 100), over=(0.15, 0.2))
    b.text(f(0.33, 105) + (0, 0.2), r"beam (\%)", pos="right", gap=4)
    b.path([f(x, y) for x, y in CURVE], color="muted", width=style.AXIS)
    for x, y in CURVE:
        f.point(x, y, color="accent")
    a.caption, b.caption = "the way of the molecules", "the beam at the detector"
