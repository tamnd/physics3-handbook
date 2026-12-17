"""M1, Chapter 2, fig:same-range-pairs.

Paths at 15 m/s in pairs of complementary angles, 20 and 70 degrees, 35 and 55 degrees. Each pair lands at one point,
but the steep path flies longer and higher. Ranges: 14.7 m and 21.6 m.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _m1_02 import range_flat, vacuum_path  # noqa: E402

from phb.figlib import WIDE, figure  # noqa: E402

V0 = 15.0
PAIRS = ((20.0, 70.0), (35.0, 55.0))
for a, b in PAIRS:
    assert abs(range_flat(V0, a) - range_flat(V0, b)) < 1e-9

ALT = ("Four parabolic paths at 15 m/s. The paths at 20 and 70 degrees meet the ground at the same point, near 15 m; "
       "the paths at 35 and 55 degrees meet it at another common point, near 22 m. In each pair the steeper path "
       "goes much higher.")


@figure("m1-02-same-range-pairs", size=(WIDE, 2.2), alt=ALT)
def pairs(c):
    c.axes(0, 24, 0, 11, xlabel=r"x\ \mathrm{(m)}", ylabel=r"y\ \mathrm{(m)}", xticks=(0, 5, 10, 15, 20),
           yticks=(0, 5, 10), over=1.0)
    for k, (a, b) in enumerate(PAIRS):
        col = f"series{k + 1}"
        for th, dash in ((a, "solid"), (b, "dashed")):
            pts, _ = vacuum_path(V0, th)
            c.curve(pts, color=col, width=1.1, dash=dash)
            if th == 55.0:
                c.label(pts[int(0.78 * len(pts))], rf"{th:.0f}^\circ", pos="above right", color=col)
            else:
                c.label(pts[len(pts) // 2], rf"{th:.0f}^\circ", pos="above", color=col)
        c.point((range_flat(V0, a), 0), None, color=col)
