"""M1, Chapter 2, fig:best-angle-vs-drag.

The launch angle of the largest range on level ground against v0/vt, for linear and for quadratic drag, found by a
golden-section search over paths computed by RK4. The dotted line is the first-order result for linear drag,
45 - 13.5 v0/vt degrees. The marks are the golf ball (v0/vt = 0.617, 43.1 degrees) and the table tennis ball
(v0/vt = 2.39, 34.8 degrees) of Section 2.4 at 20 m/s.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _m1_02 import VT_GOLF, VT_TT, best_angle  # noqa: E402

from phb.figlib import HALF, figure  # noqa: E402

VT = 10.0
RATIOS = [0.0] + [0.1 * k for k in range(1, 31)]
QUAD = [45.0] + [best_angle(VT * r, VT, "quadratic") for r in RATIOS[1:]]
LIN = [45.0] + [best_angle(VT * r, VT, "linear", lo=5.0) for r in RATIOS[1:]]
SLOPE = math.degrees(1 / (3 * math.sqrt(2)))
GOLF = (20 / VT_GOLF, best_angle(20.0, VT_GOLF))
TT = (20 / VT_TT, best_angle(20.0, VT_TT))
assert abs(SLOPE - 13.5) < 0.01 and abs(LIN[1] - (45 - SLOPE * 0.1)) < 0.2
assert abs(GOLF[1] - 43.1) < 0.05 and abs(TT[1] - 34.8) < 0.05
assert min(LIN) > 25

ALT = ("Two curves start at 45 degrees when there is no drag and fall as the ratio of the launch speed to the "
       "terminal speed grows from 0 to 3. The curve for linear drag falls faster, to about 27 degrees; the curve "
       "for quadratic drag falls to about 33 degrees. A dotted straight line is tangent to the linear curve at the "
       "start. Two dots on the quadratic curve mark a golf ball near 43 degrees and a table tennis ball near 35 "
       "degrees.")


@figure("m1-02-best-angle-vs-drag", size=(HALF + 0.6, 2.2), aspect="auto", alt=ALT)
def best_angles(c):
    c.axes(0, 3, 25, 46, xlabel=r"v_0/v_t", ylabel=r"\theta_\text{best}\ (^\circ)", xticks=(0, 1, 2, 3),
           yticks=(25, 30, 35, 40, 45), over=0.1, origin=(0, 25))
    c.curve(list(zip(RATIOS, QUAD)), color="series1", width=1.2)
    c.curve(list(zip(RATIOS, LIN)), color="series2", width=1.2, dash="dashed")
    c.segment((0, 45), (1.4, 45 - SLOPE * 1.4), color="muted", width=0.6, dash="dotted")
    c.label((1.4, QUAD[14]), r"\text{quadratic}", pos="above right", color="series1")
    c.label((2.3, LIN[23]), r"\text{linear}", pos="below left", color="series2")
    c.point(GOLF, None, color="series1")
    c.label(GOLF, r"\text{golf}", pos="above right", color="series1")
    c.point(TT, None, color="series1")
    c.label((2.15, 34.0), r"\text{table tennis}", pos="below", color="series1")
