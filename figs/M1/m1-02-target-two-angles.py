"""M1, Chapter 2, fig:target-two-angles.

A ball thrown at 15 m/s hits a target 12 m away and 5.0 m up on two paths, at 41.4 and 71.2 degrees, the roots of the
quadratic in tan(theta) of Example ex:target-angle.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _m1_02 import G, vacuum_path  # noqa: E402

from phb.figlib import HALF, figure  # noqa: E402

V0, D, Y = 15.0, 12.0, 5.0
K = G * D * D / (2 * V0 * V0)
DISC = D * D - 4 * K * (Y + K)
ROOTS = sorted(math.degrees(math.atan((D + s * math.sqrt(DISC)) / (2 * K))) for s in (-1, 1))
assert abs(ROOTS[0] - 41.40) < 0.01 and abs(ROOTS[1] - 71.22) < 0.01

ALT = ("Two paths start at the origin at 15 m/s and pass through a target 12 m away and 5 m up: a low path at "
       "41 degrees that reaches it a little after its highest point, and a high path at 71 degrees that comes down "
       "steeply onto it.")


@figure("m1-02-target-two-angles", size=(HALF + 0.5, 2.3), alt=ALT)
def target(c):
    c.axes(0, 16, 0, 11, xlabel=r"x\ \mathrm{(m)}", ylabel=r"y\ \mathrm{(m)}", xticks=(0, 4, 8, 12, 16),
           yticks=(0, 5, 10), over=0.8)
    for k, th in enumerate(ROOTS):
        pts, _ = vacuum_path(V0, th)
        keep = pts[pts[:, 0] <= D + 1e-9]
        col = f"series{k + 1}"
        c.curve(keep, color=col, dash=("solid", "dashed")[k])
        c.label(keep[len(keep) // 3], rf"{th:.1f}^\circ", pos="left" if k else "below right", color=col)
    c.point((D, Y), "T", pos="right")
    c.helper((D, 0), (D, Y))
