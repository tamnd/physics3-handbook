"""B1, Chapter 1, fig:kck-range. The range on flat ground of a football kicked at 25 m/s, against the launch angle:
without air, and with quadratic drag for C_D = 0.25 and C_D = 0.5 (no spin). The ranges are computed by RK4. The dots
mark the best angle of each curve, found on a grid of 0.1 degree; the asserts check the numbers of the text."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b1_01 import BALLS, range_2d, terminal_speed  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

M, D, _, _ = BALLS["football"]
V0 = 25.0
ANG = [1 + 88 * k / 44 for k in range(45)]
CASES = [(None, "muted", "dashed", r"\text{no air}"), (0.25, "accent", "solid", r"C_\mathrm{D} = 0.25"),
         (0.5, "ink", "solid", r"C_\mathrm{D} = 0.5")]


def best(vt, lo, hi):
    grid = [lo + 0.1 * k for k in range(int(round((hi - lo) / 0.1)) + 1)]
    r = [range_2d(V0, a, vt, dt=1e-3) for a in grid]
    i = max(range(len(r)), key=r.__getitem__)
    return grid[i], r[i]


DATA = {}
for cd, *_ in CASES:
    vt = None if cd is None else terminal_speed(M, D, cd)
    pts = [(a, range_2d(V0, a, vt, dt=1e-3)) for a in ANG]
    b = (45.0, range_2d(V0, 45, None)) if cd is None else best(vt, 36, 45)
    DATA[cd] = (pts, b)
assert abs(DATA[None][1][1] - 63.71) < 0.01
assert abs(DATA[0.25][1][0] - 41.4) < 0.05 and abs(DATA[0.25][1][1] - 40.1) < 0.1
assert abs(DATA[0.5][1][0] - 39.4) < 0.05 and abs(DATA[0.5][1][1] - 30.5) < 0.1

ALT = ("A graph of range in metres, from 0 to 70, against the launch angle in degrees, from 0 to 90. A dashed hump "
       "for no air peaks at 45 degrees near 64 metres. Two solid humps lie below it: one for a drag coefficient of "
       "0.25 peaks near 41 degrees and 40 metres, and one for 0.5 peaks near 39 degrees and 30 metres. A dot marks "
       "the top of each hump.")


@figure("b1-01-range", size=(4.6, 2.5), aspect="auto", alt=ALT)
def range_fig(c):
    ph.plot_frame(c, 0, 90, 0, 70, x=r"\theta", xunit=r"^\circ", y="R", yunit="m",
                  xticks=[0, 15, 30, 45, 60, 75, 90], yticks=[0, 20, 40, 60])
    for (cd, col, dash, name), lab_at in zip(CASES, (60, 62, 64)):
        pts, (a, r) = DATA[cd]
        c.curve(pts, color=col, dash=dash)
        c.point((a, r), color=col)
        q = min(pts, key=lambda p: abs(p[0] - lab_at))
        c.label(q, name, pos="above right", color=col)
