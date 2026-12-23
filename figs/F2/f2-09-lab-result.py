"""F2, Chapter 9, fig:lsq-lab-result. The simulated lab in the plane of g and c (lab:lsq-pendulum-lengths).

The dot is the fit, (PE_GFIT, PE_CFIT) of _f2_09, with c in mm. The ellipse is the set of points at one standard
uncertainty from it, for u(g) = PE_UG, u(c) = PE_UC and the covariance PE_COV_GC, so the correlation PE_R_GC = +0.90
tilts it up to the right; its extent along each axis is the standard uncertainty of that quantity. The cross marks
the values used to simulate the readings, (PE_G, PE_C). The asserts check the printed numbers, the frame, and how far
the cross lies from the dot in the metric of the ellipse.
"""

import math

from _f2_09 import PE_C, PE_CFIT, PE_COV_GC, PE_G, PE_GFIT, PE_R_GC, PE_UC, PE_UG

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

C_MM, UC_MM, CTRUE_MM = 1000 * PE_CFIT, 1000 * PE_UC, 1000 * PE_C
R = PE_COV_GC / (PE_UG * PE_UC)
assert abs(R - PE_R_GC) < 1e-12
assert (f"{PE_GFIT:.4f}", f"{C_MM:.1f}", f"{PE_R_GC:+.2f}") == ("9.8152", "81.3", "+0.90")
assert (f"{PE_G:.4f}", f"{CTRUE_MM:.1f}") == ("9.8100", "80.0")
ZG, ZC = (PE_G - PE_GFIT) / PE_UG, (CTRUE_MM - C_MM) / UC_MM
DIST = math.sqrt((ZG * ZG + ZC * ZC - 2 * R * ZG * ZC) / (1 - R * R))   # 1 on the ellipse
assert 1.1 < DIST < 1.3                                                  # the cross lies just outside the ellipse
ELL = [(PE_GFIT + PE_UG * math.cos(t), C_MM + UC_MM * (R * math.cos(t) + math.sqrt(1 - R * R) * math.sin(t)))
       for t in (2 * math.pi * k / 144 for k in range(144))]
X0, X1, Y0, Y1 = 9.785, 9.845, 78.5, 84.5
assert all(X0 < g < X1 and Y0 < y < Y1 for g, y in ELL)
D = 0.035                                                                # half the arm of the cross, in inches
Q = (9.800, 83.3)                                                        # the end of the leader to the label fit

ALT = ("A plot of c in mm, from 79 to 84, against g in m/s^2, from 9.79 to 9.84. A shaded ellipse, tilted up to the "
       "right, surrounds a dot at g = 9.8152 and c = 81.3, joined by a thin line to the label fit above "
       "it. A note in the lower right corner reads r = +0.90. A cross labelled used "
       "to simulate stands at g = 9.8100 and c = 80.0, just outside the lower right edge of the ellipse.")


@figure("f2-09-lab-result", size=(WIDE, 2.6), alt=ALT)
def lab_result(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1), box=(0, 0, 3.0, 2.2))
    gt = (9.79, 9.80, 9.81, 9.82, 9.83, 9.84)
    f.axes("g", "c", r"m/s^2", "mm", xticks=gt, xticklabels=[f"{t:.2f}" for t in gt],
           yticks=(79, 80, 81, 82, 83, 84), grid=False, over=0.12)
    c.region([f(g, y) for g, y in ELL], color="accent", edge="accent", width=style.VECTOR)
    f.point(PE_GFIT, C_MM, color="accent", r=1.8)
    c.segment(f(PE_GFIT, C_MM), f(*Q), color="ink", width=style.CONSTR)
    c.label(f(*Q), r"\text{fit}", pos="above", gap=2)
    p = f(PE_G, CTRUE_MM)
    for s in (1, -1):
        c.segment(p + (-D, -s * D), p + (D, s * D), color="ink", width=style.VECTOR)
    c.label(p, r"\text{used to simulate}", pos="below right", gap=5)
    c.label(f(X1, Y0), rf"r = {PE_R_GC:+.2f}", pos="above left", gap=6)
