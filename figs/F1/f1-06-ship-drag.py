"""F1, Chapter 6, fig:smy-ship-drag. Froude's method on the friction line of towing tanks. The line is the ITTC 1957
line C_F = 0.075/(log10 Re - 2)^2. The model of sec:smy-model-tests and its ship have one Froude number, so they have
one residual part C_R; each total C_T = C_F + C_R sits C_R above the line at its own Re. C_R is the value of
ex:smy-froude-method, from the measured drag of the model.
"""

import math

from phb.figlib import FULL, figure

from _f1_01 import Frame, log_ticks
from _f1_06 import C_R, RE_MODEL, RE_SHIP, cf_ittc

XR, YR = (1e6, 1e10), (0.0, 0.006)
RES = [10 ** (6 + 4 * k / 120) for k in range(121)]

ALT = ("A graph of a drag coefficient C, from 0 to 0.006 up, against the Reynolds number Re on a log axis from 10 to "
       "the 6 to 10 to the 10 across. A falling curve in the accent is marked C F, ITTC 1957. A dashed curve runs "
       "parallel to it, a fixed step higher. A dot on the dashed curve near Re = 10 to the 7 is marked model, and a "
       "dot near Re = 3 times 10 to the 9 is marked ship. Under each dot a brace from the solid curve up to the dot "
       "is marked C R, of the same length for the two dots.")


@figure("f1-06-ship-drag", size=(FULL, 2.6), alt=ALT)
def ship_drag(c):
    f = Frame(c, XR, YR, (0, 0, 4.2, 2.1), logx=True)
    xt, xl = log_ticks(6, 10)
    f.axes(xlabel=r"$\mathrm{Re}$", ylabel=r"$C$", xticks=xt, yticks=[0, 0.002, 0.004, 0.006], xticklabels=xl,
           yticklabels=["0", "0.002", "0.004", "0.006"])
    c.path([f(r, cf_ittc(r)) for r in RES], color="accent", width=1.2)
    c.path([f(r, cf_ittc(r) + C_R) for r in RES], color="ink", width=0.9, dash="dashed")
    c.text(f(1.5e8, cf_ittc(1.5e8)), r"$C_\mathrm{F}$, ITTC 1957", pos="below left", gap=4)
    for re, name, pos in ((RE_MODEL, "model", "above right"), (RE_SHIP, "ship", "above")):
        top, bot = f(re, cf_ittc(re) + C_R), f(re, cf_ittc(re))
        f.mark(re, cf_ittc(re) + C_R, color="ink", r=2.2)
        c.text(top, name, pos=pos, gap=5)
        c.brace((bot[0] - 0.05, bot[1]), (top[0] - 0.05, top[1]), label=r"C_\mathrm{R}")
