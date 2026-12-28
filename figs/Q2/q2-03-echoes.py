"""Q2, Chapter 3, fig:tnl-echoes. The waves that a barrier of 2.0 eV and 0.50 nm sends back at its first clear energy,
3.504 eV: from the front edge r = 0.208, then the ones that went once and twice through and back (eq:tnl-echoes). The
paths are drawn apart, although all run along one line.
"""

import math
import os
import sys

from phb.figlib import WIDE, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03 import EPS, Walls  # noqa: E402

E = 2 + (math.pi / 0.5) ** 2 * EPS
K1, K2 = math.sqrt(E / EPS), math.sqrt((E - 2) / EPS)
R = (K1 - K2) / (K1 + K2)
ECHO = [R, -R * (1 - R * R), -R ** 3 * (1 - R * R)]
assert [f"{x:.3f}" for x in ECHO] == ["0.208", "-0.199", "-0.009"]
assert abs(R - R * (1 - R * R) / (1 - R * R)) < 1e-12 and abs(Walls(E, [(2.0, 0.5)]).t - 1) < 1e-9
ALT = ("A grey strip, the barrier, between two upright edges. An arrow 1 comes from the upper left to the front "
       "edge. From there a path runs down in a zigzag between the two edges. At the front edge three arrows leave "
       "to the left, one below the other, marked 0.208, minus 0.199 and minus 0.009. At the back edge three "
       "arrows leave to the right.")


@figure("q2-03-echoes", size=(WIDE, 2.5), alt=ALT)
def echoes(c):
    x0, x1, d = 0.0, 2.6, 0.62
    c.region([(x0, 0.2), (x1, 0.2), (x1, 4.6), (x0, 4.6)], color="muted", k=0.75)
    for x in (x0, x1):
        c.segment((x, 0.2), (x, 4.6), color="ink", width=style.VECTOR)
    y = 4.0
    c.arrow((x0 - 2.0, y + 0.5), (x0, y), color="ink", width=style.CURVE)
    c.label((x0 - 2.0, y + 0.5), "1", pos="left", gap=4)
    for n, e in enumerate(ECHO):
        c.arrow((x0, y), (x0 - 2.0, y - 0.5), color="accent", width=style.CURVE)
        c.label((x0 - 2.0, y - 0.5), f"{e:+.3f}", pos="left", gap=4, color="accent")
        c.arrow((x0, y), (x1, y - d), color="ink", width=style.AXIS)
        c.arrow((x1, y - d), (x1 + 1.6, y - d - 0.4), color="ink", width=style.AXIS)
        if n < 2:
            c.arrow((x1, y - d), (x0, y - 2 * d), color="ink", width=style.AXIS)
        y -= 2 * d
