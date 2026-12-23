"""F1, Chapter 11, fig:phe-iron. The Weisskopf estimates of the density, the bulk modulus and the speed of sound of
iron (eq:phe-density, eq:phe-bulk, _f1_11.RHO_EST, B_EST, C_EST) as parts of the measured values of Kittel (2005), on
a log axis. A dot at 1 would be exact; the shaded band runs from a third to three times the measured value.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_11 import B_EST, C_EST, C_FE, FE_B, FE_RHO, RHO_EST

ROWS = (("density", RHO_EST / FE_RHO), ("bulk modulus", B_EST / FE_B), ("speed of sound", C_EST / C_FE))
assert [round(v, 2) for _, v in ROWS] == [0.75, 0.26, 0.59]

ALT = ("A chart with three rows, marked density, bulk modulus and speed of sound, and a log axis across from 0.1 to "
       "10, marked estimate over measured value. A vertical line stands at 1, and a shaded band runs from a third to "
       "3. The dot of the density is at 0.75, the dot of the bulk modulus at 0.26, just left of the band, and the dot "
       "of the speed of sound at 0.59.")


@figure("f1-11-iron", size=(WIDE, 1.9), alt=ALT)
def iron(c):
    f = Frame(c, (0.1, 10.0), (0.0, 3.0), (1.45, 0.35, 4.0, 1.55), logx=True)
    f.axes(xlabel="estimate / measured", xticks=[0.1, 0.3, 1, 3, 10], xticklabels=["0.1", "0.3", "1", "3", "10"],
           grid=False)
    c.region([f(1 / 3, 0.0), f(3.0, 0.0), f(3.0, 3.0), f(1 / 3, 3.0)], color="accent")
    f.vline(1.0, color="muted", width=0.8)
    for i, (name, v) in enumerate(ROWS):
        y = 2.5 - i
        f.hline(y, x0=0.1, x1=10.0)
        f.mark(v, y, color="accent", r=2.6)
        c.text(f(0.1, y), name, pos="left", gap=6)
