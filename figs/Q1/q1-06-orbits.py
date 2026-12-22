"""Q1, Chapter 6, fig:rth-orbits. Orbits of eq:rth-orbit near a fixed nucleus for one energy and seven impact
parameters, in units of the distance of closest approach d. The dashed circle has the radius d; by eq:rth-rmin no
orbit comes nearer than d. The moving figure orbit-impact lets the reader drag b and the energy."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_06 import orbit  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A plot in the plane with both axes in units of d, from minus 6 to 4 across and from 0 to 6 up. A dot at the "
       "origin is the nucleus. Seven paths come in from the left along horizontal lines at the heights 0.1, 0.25, "
       "0.5, 1, 1.5, 2.5 and 4. The lowest path turns back almost along itself, never closer than about d to the "
       "nucleus. The path at 0.5 leaves straight upwards, turned through 90 degrees. The higher paths are bent less "
       "and less, and the path at 4 leaves almost horizontally. A dashed circle of radius d around the nucleus "
       "touches none of the paths.")

BS = (0.1, 0.25, 0.5, 1, 1.5, 2.5, 4)
RMIN = [0.5 * (1 + math.sqrt(1 + 4 * b * b)) for b in BS]
assert min(RMIN) > 1 and f"{2 * math.degrees(math.atan(0.5 / 0.1)):.0f}" == "157"


def inside(p) -> bool:
    return -6 <= p[0] <= 4 and 0 <= p[1] <= 6


@figure("q1-06-orbits", size=(FULL, 3.2), alt=ALT)
def orbits(c):
    g = ph.Frame(c, (-6, 4), (0, 6), box=(0, 0, 6.0, 3.6))
    g.axes("x/d", "y/d", xticks=range(-6, 5), yticks=range(0, 7))
    c.arc(g(0, 0), 3.6 / 6, 0, 180, color="ink", width=style.CTRL, dash="dashed")
    for b in BS:
        pts = [p for p in orbit(b, 1.0, rmax=14, n=1500) if inside(p)]
        q = [g(*p) for p in pts]
        c.path(q[:-1], color="accent", width=style.VECTOR)
        c.arrow(q[-2], q[-1], color="accent", width=style.VECTOR)
    c.point(g(0, 0), color="ink", r=2.4)
