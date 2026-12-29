"""Q2, Chapter 12, fig:vwk-slit. The slit of the experiment in Grenoble.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12b import near  # noqa: E402

FALL = 9.81 / 2 / 5 ** 2 * 1e6 / 1e4 * 0.1  # the drop in units of 10 micrometres after 1 cm at 5 m/s
H = 2.0     # the slit: 20 micrometres
assert near(FALL, 1.962, 1e-3)


def bounces(top, x0, x1):
    """A ball that bounces to the height top, from x0 to x1."""
    half = math.sqrt(top / FALL)
    out = []
    for i in range(401):
        x = x0 + (x1 - x0) * i / 400
        u = (x - x0) % (2 * half) - half
        out.append((x, top - FALL * u * u))
    return out


ALT = ("A long flat slit seen from the side, 10 centimetres long and 20 micrometres high. Below is the mirror, above a plate with a rough lower side. "
       "Neutrons come from the left. A black curve of low bounces goes through the slit to a detector on the right. A red curve rises higher, meets "
       "the rough plate and is thrown back downward at an angle.")


@figure("q2-12-slit", size=(FULL, 1.9), alt=ALT)
def slit(c):
    c.region([(0, 0), (10, 0), (10, -0.5), (0, -0.5)], color="ink", k=0.75, edge="ink")
    teeth = [(0.1 * i, H + (0.1 if i % 2 else 0)) for i in range(101)]
    c.region(teeth + [(10, H + 0.55), (0, H + 0.55)], color="ink", k=0.75, edge="ink")
    c.region([(11.2, -0.5), (12, -0.5), (12, H + 0.55), (11.2, H + 0.55)], color="ink", k=0.9, edge="ink")
    c.path(bounces(0.9, -0.95, 11.2), color="ink", width=style.CURVE)
    top, half = 2.7, math.sqrt(2.7 / FALL)
    xs = [-0.9 + 0.01 * i for i in range(400)]
    red = [(x, top - FALL * (x - 0.1 - half) ** 2) for x in xs]
    red = [p for p in red if p[1] >= 0 or p[0] < 0.1]
    red = [p for p in red if p[0] >= 0.1]
    cut = next(i for i, p in enumerate(red) if p[1] > H)
    c.path(red[:cut], color="accent", width=style.CURVE)
    x = red[cut][0]
    c.arrow((x, H - 0.02), (x + 0.5, 0.75), color="accent", width=style.CURVE)
    c.arrow((8.8, 0), (8.8, H), color="ink", width=style.VECTOR)
    c.arrow((8.8, H), (8.8, 0), color="ink", width=style.VECTOR)
    c.label((8.8, 1.45), "h", pos="right", gap=3)
    c.text((5, -0.25), "mirror", pos="center")
    c.text((5, H + 0.33), "rough plate", pos="center")
    c.text((11.6, H + 0.6), "detector", pos="above")
