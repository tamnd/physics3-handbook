"""Q2, Chapter 2, fig:sst-ex-circle. The circle of the radius 5.0 over the branches of eq:sst-branches, to be read by
the student: crossings at z = 1.31, 2.60, 3.84 and 4.91 (exr:sst-read-circle, asserted).
"""

import math
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import zeros  # noqa: E402

assert [f"{z:.2f}" for z in zeros(5.0)] == ["1.31", "2.60", "3.84", "4.91"]
ALT = ("A plane with z and zeta from 0 to 5.5 and a grid with a line at each half. A quarter circle around the "
       "origin meets both axes at 5.0. It crosses two solid and two dashed branches, at z near 1.3, 2.6, 3.8 and 4.9.")


@figure("q2-02-ex-circle", size=(WIDE, 3.5), alt=ALT)
def ex_circle(c):
    g = ph.Frame(c, (0, 5.5), (0, 5.5), box=(0, 0, 6.2, 6.2))
    for i in range(1, 12):
        c.segment(g(i / 2, 0), g(i / 2, 5.5), color="light", width=style.GRID)
        c.segment(g(0, i / 2), g(5.5, i / 2), color="light", width=style.GRID)
    g.axes("z", r"\zeta", "", "", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 1, 2, 3, 4, 5], over=(0.3, 0.2))
    for n in range(1, 5):
        lo = (n - 1) * math.pi / 2
        pts = [(lo, 0)]
        for i in range(1, 400):
            z = lo + math.pi / 2 * i / 400
            y = z * math.tan(z) if n % 2 else -z / math.tan(z)
            if y > 5.5 or z > 5.5:
                break
            pts.append((z, y))
        c.path([g(*p) for p in pts], color="ink", width=style.CURVE, dash="solid" if n % 2 else "dashed")
    c.path([g(5 * math.cos(t * math.pi / 180), 5 * math.sin(t * math.pi / 180)) for t in range(91)], color="accent",
           width=style.CURVE)
