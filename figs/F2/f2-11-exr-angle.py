"""F2, Chapter 11, fig:mcp-exr-angle. The relative uncertainty of the tower's height against the angle of sight
(exr:mcp-angle).

The law of propagation, u(h)/h of tower_law(theta), as a curve from 8 to 86 degrees, and the simulation,
u(y~)/y~ from 10^5 trials of the tower stream at each angle of ANG (angle_rel()), as points, on a logarithmic scale
from 0.02 to 0.3. The asserts check the numbers of the caption and of the exercise.
"""

import math

from _f2_11 import ANG, angle_rel, logticks, tower_law

from phb.figlib import figure, style
from phb.figlib import physics as ph

LAW, MC = angle_rel()
assert ANG == list(range(10, 90, 5)) and len(MC) == 16


def rel(th):
    t = tower_law(th)
    return t["u"] / t["h"]


A = {a: (lw, m) for a, lw, m in zip(ANG, LAW, MC)}
assert min(ANG, key=lambda a: A[a][0]) == 45 and min(ANG, key=lambda a: A[a][1]) == 45
assert f"{A[45][0]:.3f}" == f"{A[45][1]:.3f}" == "0.035"
assert [f"{A[a][1]:.5f}" for a in (70, 75, 85)] == ["0.05468", "0.07070", "0.23666"]
assert [f"{A[a][0]:.5f}" for a in (70, 75, 85)] == ["0.05434", "0.06984", "0.20103"]
assert all(abs(m / lw - 1) < 0.01 for a, (lw, m) in A.items() if a <= 70) and abs(A[75][1] / A[75][0] - 1) > 0.01
assert A[80][1] > 1.02 * A[80][0] and A[85][1] > 1.1 * A[85][0]
LO, HI = 0.02, 0.3
assert LO < min(LAW + MC) and max(LAW + MC) < HI and LO < rel(8) < HI and LO < rel(86) < HI

ALT = ("A plot of u(h)/h on a logarithmic scale from 0.02 to 0.3 against the angle theta from 0 to 90 degrees. A "
       "U-shaped curve falls from about 0.13 at 8 degrees to its lowest value, 0.035, at 45 degrees and rises to about"
       " 0.25 at 86 degrees. Sixteen dots, at 10 to 85 degrees in steps of 5, lie on the curve up to 75 degrees; at 80"
       " degrees a dot lies a little above it and at 85 degrees well above it, at about 0.24.")


@figure("f2-11-exr-angle", size=(4.25, 2.6), alt=ALT)
def angle_fig(c):
    f = ph.Frame(c, (0, 90), (math.log10(LO), math.log10(HI)), box=(0, 0, 3.2, 1.8))
    f.axes(r"\theta", "u(h)/h", r"^\circ", "", xticks=(0, 15, 30, 45, 60, 75, 90), yticks=[], grid=False, over=0.1)
    logticks(c, f, (0.02, 0.05, 0.1, 0.2), "y")
    f.curve(lambda th: math.log10(rel(th)), 8, 86, color="ink", width=style.CURVE)
    for a, (lw, m) in A.items():
        f.point(a, math.log10(m), color="accent", r=1.8)
