"""M2, Chapter 2, fig:dmp-exr-cross. Strong damping from one place with four starting velocities (exr:dmp-cross).

gamma = 3 omega0, so s+ = -0.382 omega0 and s- = -2.618 omega0. The motion starts at x0 with v0/(omega0 x0) =
+1, 0, -1 and -3. Only the start with v0 < s- x0, the last, crosses zero, and it crosses once.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

GAM = 3.0
SP = -GAM / 2 + math.sqrt(GAM * GAM / 4 - 1)
SM = -GAM / 2 - math.sqrt(GAM * GAM / 4 - 1)
V0S = [1.0, 0.0, -1.0, -3.0]
assert round(SP, 3) == -0.382 and round(SM, 3) == -2.618


def x_of(t, v0):
    c1 = (v0 - SM) / (SP - SM)
    return c1 * np.exp(SP * t) + (1 - c1) * np.exp(SM * t)


T = np.linspace(0, 10, 1001)
assert [bool(np.any(x_of(T, v) < 0)) for v in V0S] == [False, False, False, True]

ALT = ("A graph of displacement against omega zero times t from 0 to 10 for four motions that start at the same "
       "point with different velocities. The one thrown outward first rises a little and then falls. The one "
       "released from rest and the one thrown inward slowly fall to zero without crossing it. The one thrown "
       "inward fastest crosses zero once, goes a little below and creeps back to zero from below.")


@figure("m2-02-exr-cross", size=(FULL, 2.2), alt=ALT)
def exr_cross(c):
    f = ph.Frame(c, (0, 10), (-0.3, 1.3), box=(0, -0.3 * 2.2, 8.0, 1.3 * 2.2))
    f.axes(r"\omega_0 t", r"x/x_0", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 0.5, 1], xat=0, over=0.2)
    cols = ["series1", "series2", "series3", "series4"]
    dashes = ["solid", "dashed", "dotted", "dash dot"]
    labels = ["+1", "0", "-1", "-3"]
    for v0, col, dash, lab in zip(V0S, cols, dashes, labels, strict=True):
        f.curve((T, x_of(T, v0)), color=col, dash=dash)
        c.label(f(0.9, float(x_of(np.array([0.9]), v0)[0])), lab, pos="above right", color=col)
    c.label(f(0, 1.3), r"v_0/\omega_0 x_0:", pos="right", color="ink", gap=6)
