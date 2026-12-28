"""Q2, Chapter 5, exr:brk-stack. A row of four films with the axes at 0, 30, 60 and 90 degrees.
"""

import os
import sys

from phb.figlib import WIDE, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import ket, row  # noqa: E402

ANGLES = (0, 30, 60, 90)
assert abs(row(ANGLES) - 0.421875) < 1e-12 and abs(row([0, 60, 90]) - 0.1875) < 1e-12
ALT = ("Four round films side by side, seen along the beam, with arrows from each to the next. The line on each "
       "film shows its axis. It lies flat on the first film, rises by 30 degrees on the second and by 60 degrees "
       "on the third, and stands upright on the fourth.")


@figure("q2-05-ex-films", size=(WIDE, 1.15), alt=ALT)
def ex_films(c):
    for i, t in enumerate(ANGLES):
        x, (u, v) = 2.0 * i, ket(t)
        c.region([(x + 0.6 * p, 0.6 * q) for p, q in map(ket, range(0, 360, 6))], color="muted", k=0.82, edge="ink")
        c.segment((x - 0.5 * u, -0.5 * v), (x + 0.5 * u, 0.5 * v), color="ink", width=style.CURVE)
        c.label((x, -0.6), rf"{t}^\circ", pos="below", size="footnotesize", gap=3)
        if i:
            c.arrow((x - 1.3, 0), (x - 0.7, 0), color="ink", width=style.VECTOR)
