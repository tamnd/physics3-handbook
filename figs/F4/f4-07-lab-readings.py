"""F4, Chapter 7, fig:sep-lab-readings. The simulated run of the lab of the heated rod (_f4_07b).

The readings CORR of the four sensors, corrected by step 4 (offsets from the minute in the air), against t from 0 to
20 min. (a) The readings every 30 s (dots; the top sensor in accent), the fit S_i - A_i exp(-lam t) of step 5 for
t >= 300 s (lines), and the water at 70 C (thin line). (b) The gaps S_i - T_i on a log scale from 0.1 to 60 K,
every 10 s while the gap is above 0.1 K, with the fitted lines for t >= 300 s and a dashed line of the slope
-1/tau1 = -1/372.58 s of perfect foam through the fit of the top at 300 s. The fitted slope is -lam = -1/278.83 s
(asserted in _f4_07b).
"""

import math

import numpy as np
from _f4_07 import TAUQ, T_WATER
from _f4_07b import CORR, LAM, PS, T_LAB

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert round(TAUQ, 2) == 372.58
I30 = [i for i, t in enumerate(T_LAB) if t >= 0 and t % 30 == 0]
I10 = [i for i, t in enumerate(T_LAB) if t >= 0 and t % 10 == 0]
TF = np.linspace(300, 1200, 181)
FIT = [s - a * np.exp(-LAM * TF) for s, a in PS]
LO, HI = math.log(0.1), math.log(60)
GAP = [[(T_LAB[i] / 60, math.log(PS[j][0] - CORR[i, j])) for i in I10 if PS[j][0] - CORR[i, j] > 0.1]
       for j in range(4)]
assert all(len(g) > 100 for g in GAP)
TOP300 = math.log(PS[3][1] * math.exp(-LAM * 300))

ALT = ("(a) Temperature against time from 0 to 20 minutes. Four rows of dots start at 20 degrees and rise, the lowest "
       "sensor first and fastest; smooth fitted curves follow the dots from 5 minutes on. They level off near 63, "
       "58, 55 and 55 degrees, well below a thin line at 70 degrees; the top sensor (highlighted) ends lowest. (b) "
       "The gap between each sensor and its final value on a logarithmic scale against time. After 5 minutes the "
       "four noisy traces become parallel falling straight lines with the fitted lines on them. A dashed line for "
       "perfect foam falls less steeply.")


@figure("f4-07-lab-readings", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def readings(a, b):
    f = ph.Frame(a, (0, 20), (15, 75), box=(0, 0, 2.0, 1.5))
    f.axes("t", "T", "min", "°C", xticks=[0, 5, 10, 15, 20], yticks=[20, 40, 60], grid=False)
    a.path([f(0, T_WATER), f(20, T_WATER)], color="muted", width=style.CTRL)
    a.label(f(0, T_WATER), "70\\,\\mathrm{°C}", pos="above right", size="small", gap=2)
    for j in range(4):
        col = "accent" if j == 3 else "ink"
        for i in I30:
            f.point(T_LAB[i] / 60, float(CORR[i, j]), r=1.0, color=col)
        f.curve((TF / 60, FIT[j]), color=col, width=style.CURVE if j == 3 else style.VECTOR)
    a.label(f(20, float(FIT[0][-1])), "7.5\\,\\mathrm{cm}", pos="above left", size="small", gap=3)
    a.label(f(20, float(FIT[3][-1])), "30\\,\\mathrm{cm}", pos="below left", size="small", color="accent", gap=3)
    a.caption = "the readings"

    g = ph.Frame(b, (0, 20), (LO, HI), box=(0, 0, 2.0, 1.5))
    g.axes("t", "S_i - T_i", "min", "K", xticks=[0, 5, 10, 15, 20],
           yticks=[math.log(v) for v in (0.1, 1, 10)], yticklabels=["0.1", "1", "10"], grid=False)
    for j in range(4):
        col = "accent" if j == 3 else "ink"
        g.curve(([p[0] for p in GAP[j]], [p[1] for p in GAP[j]]), color=col, width=style.CTRL)
        g.curve((TF / 60, np.log(PS[j][1]) - LAM * TF), color=col, width=style.CURVE if j == 3 else style.VECTOR)
    td = np.linspace(300, 1200, 2)
    g.curve((td / 60, TOP300 - (td - 300) / TAUQ), color="ink", width=style.VECTOR, dash="dashed")
    b.text(g(14, TOP300 - (840 - 300) / TAUQ), "perfect foam", pos="above right", size="small", gap=2)
    b.caption = "the gaps"
