"""F4, Chapter 7, fig:sep-quarter. The rod of the opening: the lower end at 70 C, the top insulated, from 20 C.

quarter(x, t) of _f4_07 with 400 modes, tau1 = 4 L^2/(pi^2 D) = 372.58 s. (a) T against the height x in cm at t = 0
(dashed), 1, 3, 6 (accent), 12 and 24 min. (b) The gap 70 C - T at the four sensors on a log scale from 0.1 to 60 K
against t from 0 to 30 min. After 6 min the four gaps fall with the slope -1/tau1 to within 2 % (asserted), in the
ratios 0.38268 : 0.70711 : 0.92388 : 1 of sin(pi x/(2L)).
"""

import math

import numpy as np
from _f4_07 import L_AL, TAUQ, T_WATER, X_SENS, quarter

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.linspace(0, L_AL, 1201)
XC = 100 * X
MINS = (1, 3, 6, 12, 24)
PROF = {m: quarter(X, 60 * m) for m in MINS}
TM = np.linspace(0, 30, 721)
GAP = [T_WATER - np.array([float(quarter(x, 60 * t)) for t in TM]) for x in X_SENS]
for gp in GAP:
    s = (math.log(gp[720]) - math.log(gp[144])) / ((TM[720] - TM[144]) * 60)
    assert abs(s * TAUQ + 1) < 0.02
assert [round(math.sin(math.pi * x / (2 * L_AL)), 5) for x in X_SENS] == [0.38268, 0.70711, 0.92388, 1.0]
assert all(float(np.diff(PROF[m])[-1]) < 1e-3 for m in MINS)
LO, HI = math.log(0.1), math.log(60)
assert TM[480] == 20.0

ALT = ("(a) Temperature against the height along the rod, from 0 at the water to 30 centimetres at the top. The "
       "dashed start is flat at 20 degrees. The profiles after 1, 3, 6 (highlighted), 12 and 24 minutes fall from 70 "
       "degrees at the water and are flat at the top; the later ones lie higher. (b) The gap between 70 degrees and "
       "each sensor on a logarithmic scale against time from 0 to 30 minutes. The four curves start at 50 kelvin and "
       "become four parallel falling straight lines after a few minutes, the top sensor (highlighted) above the "
       "others.")


@figure("f4-07-quarter", size=(FULL, 1.95), panels=2, share=False, alt=ALT)
def quarter_fig(a, b):
    f = ph.Frame(a, (0, 30), (15, 75), box=(0, 0, 2.0, 1.45))
    f.axes("x", "T", "cm", "^\\circ C", xticks=[0, 10, 20, 30], yticks=[20, 40, 60], grid=False)
    f.curve(([0, 30], [20, 20]), color="ink", width=style.VECTOR, dash="dashed")
    for m in MINS:
        f.curve((XC, PROF[m]), color="accent" if m == 6 else "ink", width=style.CURVE if m == 6 else style.VECTOR)
    a.label(f(25.5, float(PROF[1][1020])), "1\\,\\mathrm{min}", pos="above", size="small", gap=3)
    for m in (6, 24):
        a.label(f(30, float(PROF[m][-1])), f"{m}\\,\\mathrm{{min}}", pos="right", size="small",
                color="accent" if m == 6 else "ink", gap=2)
    a.caption = "the profiles"

    g = ph.Frame(b, (0, 30), (LO, HI), box=(0, 0, 2.0, 1.45))
    g.axes("t", "\\Delta T", "min", "K", xticks=[0, 10, 20, 30],
           yticks=[math.log(v) for v in (0.1, 1, 10)], yticklabels=["0.1", "1", "10"], grid=False)
    for k, gp in enumerate(GAP):
        keep = gp > 0.1
        g.curve((TM[keep], np.log(gp[keep])), color="accent" if k == 3 else "ink",
                width=style.CURVE if k == 3 else style.VECTOR)
    b.label(g(20, math.log(GAP[3][480])), "30\\,\\mathrm{cm}", pos="above right", size="small", color="accent", gap=2)
    b.label(g(20, math.log(GAP[0][480])), "7.5\\,\\mathrm{cm}", pos="below left", size="small", gap=2)
    b.caption = "the gaps"
