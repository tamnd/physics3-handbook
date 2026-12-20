"""M1, Chapter 2, fig:projectile-parabola (the static state of the moving figure `projectile`).

Three paths in vacuum at 20 m/s, at 30, 45 and 60 degrees. The ranges are v0^2 sin(2 theta)/g: 35.3 m, 40.8 m and
35.3 m; the heights are v0^2 sin^2(theta)/(2g): 5.1 m, 10.2 m and 15.3 m.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _m1_02 import range_flat, vacuum_path  # noqa: E402

from phb.figlib import FULL, figure  # noqa: E402

V0 = 20.0
ANGLES = (30.0, 45.0, 60.0)
assert abs(range_flat(V0, 45) - 40.77) < 0.01 and abs(range_flat(V0, 30) - range_flat(V0, 60)) < 1e-9

ALT = ("Three parabolic paths start from the origin at 20 m/s. The path at 45 degrees lands furthest, near 41 m. "
       "The paths at 30 and 60 degrees land at the same point, near 35 m; the 60 degree path goes three times as "
       "high.")


@figure("m1-02-projectile-parabola", size=(FULL - 0.2, 2.1), alt=ALT)
def parabola(c):
    c.axes(0, 44, 0, 16, xlabel=r"x\ \mathrm{(m)}", ylabel=r"y\ \mathrm{(m)}", xticks=range(0, 45, 10),
           yticks=(0, 5, 10, 15), over=1.5)
    for k, th in enumerate(ANGLES):
        pts, _ = vacuum_path(V0, th)
        col = f"series{k + 1}"
        c.curve(pts, color=col, width=1.2, dash=("solid", "dashed", "dotted")[k])
        top = pts[len(pts) // 2]
        c.label(top, rf"{th:.0f}^\circ", pos="above", color=col)
