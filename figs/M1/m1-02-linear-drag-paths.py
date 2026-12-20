"""M1, Chapter 2, fig:linear-drag-paths.

Paths under linear drag, a = g - (g/vt) v, at 20 m/s and 45 degrees, for vt = 40, 20 and 10 m/s, and in vacuum. The
ranges are 27.2 m, 20.0 m and 12.7 m (vacuum 40.8 m). Each path tends to the vertical line x = v0x vt / g: 57.7 m,
28.8 m and 14.4 m; the figure draws the last two.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _m1_02 import G, drag_path, flight, vacuum_path  # noqa: E402

from phb.figlib import FULL, figure  # noqa: E402

V0, TH = 20.0, 45.0
VTS = (40.0, 20.0, 10.0)
VX = V0 * math.cos(math.radians(TH))
RANGES = [flight(V0, TH, vt, "linear")[0] for vt in VTS]
assert [round(r, 1) for r in RANGES] == [27.2, 20.0, 12.7]

ALT = ("A dashed parabola from the origin lands near 41 m. Three solid paths start in the same direction but land "
       "shorter, near 27 m, 20 m and 13 m, as the terminal speed drops from 40 to 10 m/s. Each bends down steeply "
       "near its end. Two vertical dotted lines mark the limits that the two shortest paths approach.")


@figure("m1-02-linear-drag-paths", size=(FULL - 0.5, 2.2), alt=ALT)
def linear_paths(c):
    c.axes(0, 44, 0, 11.5, xlabel=r"x\ \mathrm{(m)}", ylabel=r"y\ \mathrm{(m)}", xticks=range(0, 45, 10),
           yticks=(0, 5, 10), over=1.5)
    pts, _ = vacuum_path(V0, TH)
    c.curve(pts, color="muted", width=0.9, dash="dashed")
    c.segment((33.5, 10.6), (35.5, 10.6), color="muted", width=0.9, dash="dashed")
    c.label((35.8, 10.6), r"\text{vacuum}", pos="right", color="muted")
    for k, vt in enumerate(VTS):
        col = f"series{k + 1}"
        pts, _ = drag_path(V0, TH, vt, "linear")
        c.curve(pts, color=col, width=1.2)
        ky = 9.4 - 1.2 * k
        c.segment((33.5, ky), (35.5, ky), color=col, width=1.2)
        c.label((35.8, ky), rf"v_t = {vt:.0f}\ \mathrm{{m/s}}", pos="right", color=col)
        xl = VX * vt / G
        if xl < 44:
            c.segment((xl, 0), (xl, 11), color=col, width=0.5, dash="dotted")
