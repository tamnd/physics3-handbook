"""Q2, Chapter 13, fig:tdp-measured. The dip of the beam at the resonance of lithium 7, with its full width at half depth.
"""

import os
import sys

from phb.figlib import figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_13 import CURVE, near  # noqa: E402

LOW = min(p for _, p in CURVE)
HALF = (100 + LOW) / 2


def cross(pts):
    """The field at which the line through the points passes half depth for the first time."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if (y0 - HALF) * (y1 - HALF) <= 0:
            return x0 + (x1 - x0) * (HALF - y0) / (y1 - y0)


L, R = cross(CURVE), cross(CURVE[::-1])
assert near(L, 0.33688, 4) and near(1000 * (R - L), 3.1, 1)
ALT = ("Eighteen red points of the beam in percent against the field from 0.331 to 0.348 tesla, joined by a thin line. They stay near 100 up to 0.334, "
       "fall to 61 at 0.338 and rise to 97 at 0.342 and to 100. A double arrow at 81 percent shows the full width, 3.1 millitesla.")


@figure("q2-13-measured", size=(4.6, 2.8), alt=ALT)
def measured(c):
    f = ph.Frame(c, (0.33, 0.349), (50, 105), box=(0, 0, 8, 4.4))
    f.axes("B_0", "", "T", "", xticks=(0.33, 0.335, 0.34, 0.345), yticks=(50, 60, 70, 80, 90, 100), over=(0.3, 0.25))
    c.text(f(0.33, 105) + (0, 0.25), r"beam (\%)", pos="right", gap=4)
    c.path([f(x, y) for x, y in CURVE], color="muted", width=style.VECTOR)
    c.arrow(f(L, HALF), f(R, HALF), color="ink", width=style.VECTOR, both=True)
    c.label(f(R, HALF), r"3.1\,\mathrm{mT}", pos="right", gap=7)
    for x, y in CURVE:
        f.point(x, y, color="accent", r=2.2)
