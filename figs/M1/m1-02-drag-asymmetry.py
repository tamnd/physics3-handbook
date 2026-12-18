"""M1, Chapter 2, fig:drag-asymmetry.

The table tennis ball of Section 2.4 (vt = 8.38 m/s) thrown at 20 m/s and 45 degrees, at intervals of 0.1 s. It rises
for 0.75 s and falls for 1.00 s; the top is at x = 5.92 m, 62 percent of the range 9.59 m. It lands at 7.0 m/s, 71
degrees below the horizontal.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from _m1_02 import VT_TT, drag_path  # noqa: E402

from phb.figlib import FULL, figure  # noqa: E402

V0, TH, DT = 20.0, 45.0, 1e-3
PTS, TF = drag_path(V0, TH, VT_TT, dt=DT, every=1)
TOP = int(PTS[:, 1].argmax())
T_UP = TOP * DT
T_DOWN = TF - T_UP
STROBE = PTS[: len(PTS) - 1: 100]
VEND = (PTS[-2] - PTS[-3]) / DT
assert abs(T_UP - 0.75) < 0.005 and abs(T_DOWN - 1.00) < 0.006 and abs(TF - 1.752) < 0.001
assert abs(PTS[TOP, 0] - 5.92) < 0.01 and abs(PTS[-1, 0] - 9.59) < 0.01
assert abs(math.hypot(*VEND) - 7.0) < 0.05 and abs(math.degrees(math.atan2(-VEND[1], VEND[0])) - 70.6) < 0.2

ALT = ("Dots show a table tennis ball every 0.1 s. They start far apart near the origin and climb to a top near "
       "x = 6 m and y = 3.9 m. After the top they come closer together and fall steeply to land near 9.6 m. A "
       "dotted vertical line marks the top; the rise to its left lasts 0.75 s and the fall to its right lasts "
       "1.00 s.")


@figure("m1-02-drag-asymmetry", size=(FULL, 2.3), alt=ALT)
def asymmetry(c):
    c.axes(0, 11, 0, 4.6, xlabel=r"x\ \mathrm{(m)}", ylabel=r"y\ \mathrm{(m)}", xticks=range(0, 11, 2),
           yticks=(0, 1, 2, 3, 4), over=0.4)
    c.curve(PTS, color="muted", width=0.5)
    for p in STROBE:
        c.point(p, None, color="accent", r=1.6)
    c.point(PTS[-1], None, color="accent", r=1.6)
    top = PTS[TOP]
    c.segment((top[0], 0), (top[0], 4.4), color="muted", width=0.5, dash="dotted")
    c.label((top[0] / 2, 4.3), r"\text{rise } 0.75\ \mathrm{s}", pos="center")
    c.label(((top[0] + PTS[-1, 0]) / 2 + 0.6, 4.3), r"\text{fall } 1.00\ \mathrm{s}", pos="center")
    c.label(PTS[-1], r"9.59\ \mathrm{m}", pos="above right", size="footnotesize")
    np.testing.assert_allclose(STROBE[0], (0.0, 0.0))
