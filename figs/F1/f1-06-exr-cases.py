"""F1, Chapter 6, fig:smy-exr-cases. The speed over the terminal speed, v/v_t = sqrt(1 - exp(-2 g y / v_t^2)), against
the distance y of the fall from rest on a log axis, for stacks of 1, 4 and 9 paper cases with v_t = 1.05 sqrt(n) m/s,
the values of the simulated readings of sec:smy-cases-lab. The dashed line marks v/v_t = 0.99, for exr:smy-case-height.
"""

import math

from phb.figlib import FULL, figure

from _f1_01 import Frame
from _f1_04 import G_N
from _f1_06 import LAB_VT1

XR, YR = (0.01, 3.0), (0.0, 1.1)
YS = [10 ** (-2 + math.log10(300) * k / 150) for k in range(151)]
STACKS = [(1, "accent"), (4, "ink"), (9, "muted")]

ALT = ("A graph of v over v t, from 0 to 1.1 up, against the distance of the fall y in metres on a log axis, from "
       "0.01 to 3 across. Three curves of the same shape rise from left to right and bend over towards 1, each one "
       "further to the right: the curve marked n = 1 is nearly at 1 after about 0.2 metres, the curve marked n = 4 "
       "after about 0.9 metres, and the curve marked n = 9 after about 2 metres. A horizontal dashed line is at 0.99.")


def fall_for(r, n):
    """The distance of the fall at which the stack of n cases has the speed r v_t."""
    vt = LAB_VT1 * math.sqrt(n)
    return -math.log(1 - r * r) * vt**2 / (2 * G_N)


def ratio(y, n):
    vt = LAB_VT1 * math.sqrt(n)
    return math.sqrt(1 - math.exp(-2 * G_N * y / vt**2))


@figure("f1-06-exr-cases", size=(FULL, 2.4), alt=ALT)
def exr_cases(c):
    f = Frame(c, XR, YR, (0, 0, 4.2, 1.9), logx=True)
    f.axes(xlabel=r"$y$ (m)", ylabel=r"$v/v_\text{t}$", xticks=[0.01, 0.1, 1], yticks=[0, 0.5, 1],
           xticklabels=["0.01", "0.1", "1"], yticklabels=["0", "0.5", "1"])
    c.path([f(0.01, 0.99), f(3, 0.99)], color="muted", width=0.8, dash="dashed")
    for n, col in STACKS:
        c.path([f(y, ratio(y, n)) for y in YS], color=col, width=1.1)
    for (n, _), col in zip(STACKS, ("accent", "ink", "mutedtext")):
        c.text(f(fall_for(0.6, n), 0.6), f"$n = {n}$", pos="right", gap=4, color=col)
    c.text(f(3, 0.99), "0.99", pos="right", gap=4, color="mutedtext")
