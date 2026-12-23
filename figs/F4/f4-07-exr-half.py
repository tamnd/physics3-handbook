"""F4, Chapter 7, fig:sep-exr-half (exr:sep-half). The aluminium rod with its left half at 40 C, the right at 0 C.

Both ends in ice water, tau1 = 93.145 s, b_n = 80 K (1 - cos(n pi/2))/(n pi): 25.465, 25.465, 8.4883, 0, 5.0930 and
8.4883 K for n = 1 to 6 (asserted). The start (dashed) and the profile after 10, 60 (accent) and 150 s from 399 terms,
with a dot at the hottest point: 8.40, 12.53 and 14.85 cm (asserted). Mode 2 falls below 1 % of mode 1 after 143.0 s.
"""

import math

import numpy as np
from _f4_07 import L_AL, TAU1, fixed

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

X = np.linspace(0, L_AL, 3001)
XC = 100 * X
B = [80 * (1 - math.cos(n * math.pi / 2)) / (n * math.pi) for n in range(1, 400)]
assert [round(v, 4) for v in B[:6]] == [25.4648, 25.4648, 8.4883, 0.0, 5.093, 8.4883]
assert round(TAU1 * math.log(100) / 3, 1) == 143.0
PROF = {t: fixed(X, t, B) for t in (10, 60, 150)}
HOT = {t: int(PROF[t].argmax()) for t in PROF}
assert [round(float(XC[HOT[t]]), 2) for t in (10, 60, 150)] == [8.40, 12.53, 14.85]

ALT = ("Temperature along a rod 30 centimetres long, with both ends at 0 degrees. The dashed start is 40 degrees on "
       "the left half and 0 on the right half. After 10 seconds the step is a rounded hump about 35 degrees high with "
       "its top near 8 centimetres; after 60 seconds (highlighted) a lower hump about 14 degrees high with its top "
       "near 12.5 centimetres; after 150 seconds a low arch about 5 degrees high, almost centred. A dot marks the "
       "top of each.")


@figure("f4-07-exr-half", size=(WIDE, 1.9), alt=ALT)
def exr_half(c):
    f = ph.Frame(c, (0, 30), (0, 44), box=(0, 0, 3.0, 1.6))
    f.axes("x", "T", "cm", "^\\circ C", xticks=[0, 10, 15, 20, 30], yticks=[0, 20, 40], grid=False)
    f.curve(([0, 0, 15, 15, 30], [0, 40, 40, 0, 0]), color="ink", width=style.VECTOR, dash="dashed")
    for t in (10, 60, 150):
        col = "accent" if t == 60 else "ink"
        f.curve((XC, PROF[t]), color=col, width=style.CURVE if t == 60 else style.VECTOR)
        f.point(float(XC[HOT[t]]), float(PROF[t][HOT[t]]), r=2.0, color=col)
    for t in (10, 60, 150):
        c.label(f(float(XC[HOT[t]]), float(PROF[t][HOT[t]])), f"{t}\\,\\mathrm{{s}}",
                pos="above right" if t == 10 else "above left",
                size="small", color="accent" if t == 60 else "ink", gap=3)
