"""Q2, Chapter 7, exr:agm-ring-electrons. The levels of rings with 6 and 10 electrons, and the light of the first jump.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07 import H, ME, near  # noqa: E402

LAM = {n: 4 * ME * 2.99792458e8 * (0.140e-9) ** 2 * n / H * 1e9 for n in (2, 6, 10, 14, 18)}
assert near(LAM[10], 323, 0) and near(LAM[18], 582, 0) and near(LAM[14], 452, 0)
ALT = ("Picture a: two columns of energy levels at 0, 1, 4 and 9 units. The lowest level has one line and each other level two "
       "lines. In the ring with 6 electrons the levels 0 and 1 are full. In the ring with 10 electrons the levels 0, 1 and 4 "
       "are full. Picture b: a graph of the wavelength against N. Five dots at N equal to 2, 6, 10, 14 and 18 lie on a "
       "straight line from the origin, with 65, 194, 323, 452 and 582 nanometres.")


@figure("q2-07-ex-ring", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def ring(a, b):
    k = 0.42
    for e in (0, 1, 4, 9):
        a.label((-0.9, k * e), str(e), pos="left", size="footnotesize", gap=3)
    for j, n in enumerate((6, 10)):
        x, left = 0.4 + 2.4 * j, n
        for m in range(4):
            for u in ((0,) if m == 0 else (-0.45, 0.45)):
                a.segment((x + u - 0.36, k * m * m), (x + u + 0.36, k * m * m), color="ink", width=style.CURVE)
                if left:
                    left -= 2
                    for d in (-0.14, 0.14):
                        a.point((x + u + d, k * m * m + 0.12), color="accent", r=2.0)
        assert left == 0
        a.label((x, -0.25), f"N = {n}", pos="below", size="footnotesize", gap=3)
    g = ph.Frame(b, (0, 20), (0, 700), box=(0, 0, 4.4, 3.9))
    for i in range(1, 11):
        b.segment(g(2 * i, 0), g(2 * i, 700), color="light", width=style.GRID)
    for i in range(1, 15):
        b.segment(g(0, 50 * i), g(20, 50 * i), color="light", width=style.GRID)
    g.axes("N", r"\lambda", "", "nm", xticks=[0, 4, 8, 12, 16, 20], yticks=[200, 400, 600], over=(0.08, 0.08))
    b.segment(g(0, 0), g(20, LAM[10] * 2), color="muted", width=style.CTRL)
    for n, v in LAM.items():
        b.point(g(n, v), color="accent", r=2.6)
    a.caption, b.caption = "the levels", "the first jump"
