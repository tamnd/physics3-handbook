"""F4, Chapter 7, fig:sep-tent. The aluminium rod hot in the middle, as the series evolves.

u0 = 60 K, tau1 = 93.145 s. (a) The tent at t = 0 (dashed) and the profiles after 10, 30 and 120 s from the 50 odd terms
of B_TENT. (b) The middle against t from 0 to 200 s from 2000 odd terms (accent), and the first mode (dashed). At the
middle: 45.878, 35.541, 25.554 and 13.410 C after 10, 30, 60 and 120 s; the first mode gives 43.683 after 10 s and is
within 0.02 K of the full series after 60 s (asserted).
"""

import math

import numpy as np
from _f4_07 import B_TENT, L_AL, TAU1, fixed, tent0, tent_b

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.linspace(0, L_AL, 1201)
XC = 100 * X
PROF = {t: fixed(X, t, B_TENT) for t in (10, 30, 120)}
BIG = [tent_b(n) for n in range(1, 4000)]
TM = np.linspace(0, 200, 801)
MID = np.array([float(fixed(L_AL / 2, t, BIG)) for t in TM])
ONE = B_TENT[0] * np.exp(-TM / TAU1)
assert [round(float(fixed(L_AL / 2, t, BIG)), 3) for t in (10, 30, 60, 120)] == [45.878, 35.541, 25.554, 13.410]
assert round(float(ONE[40]), 3) == 43.683 and abs(MID[240] - ONE[240]) < 0.02 and abs(MID[0] - 60) < 0.01
assert round(60 - B_TENT[0], 1) == 11.4 and abs(MID[0] - ONE[0] - 11.366) < 0.01
assert round(math.log(B_TENT[0]) * TAU1, 1) == 361.8

ALT = ("(a) Temperature along a rod 30 centimetres long. A dashed tent peaks at 60 degrees at the middle; after 10 "
       "seconds the profile has a rounded top near 46 degrees, after 30 seconds (highlighted) a smooth arch near 36 "
       "degrees, and after 120 seconds a low arch near 13 degrees. (b) The middle temperature against time from 0 to "
       "200 seconds: the full curve (highlighted) starts at 60 and falls steeply at first, while the dashed first mode "
       "starts at 48.6; the two merge within about a minute and fall together towards zero.")


@figure("f4-07-tent", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def tent(a, b):
    f = ph.Frame(a, (0, 30), (0, 65), box=(0, 0, 2.0, 1.45))
    f.axes("x", "T", "cm", "^\\circ C", xticks=[0, 10, 20, 30], yticks=[0, 20, 40, 60], grid=False)
    f.curve((XC, tent0(X)), color="ink", width=style.VECTOR, dash="dashed")
    for t in (10, 30, 120):
        f.curve((XC, PROF[t]), color="accent" if t == 30 else "ink", width=style.CURVE if t == 30 else style.VECTOR)
    a.label(f(15, float(PROF[10][600])), "10\\,\\mathrm{s}", pos="below", size="small", gap=4)
    a.label(f(15, float(PROF[30][600])), "30\\,\\mathrm{s}", pos="below", size="small", color="accent", gap=3)
    a.label(f(15, float(PROF[120][600])), "120\\,\\mathrm{s}", pos="above", size="small", gap=2)
    a.caption = "the profile"

    g = ph.Frame(b, (0, 200), (0, 65), box=(0, 0, 2.0, 1.45))
    g.axes("t", "T_\\mathrm{mid}", "s", "^\\circ C", xticks=[0, 100, 200], yticks=[0, 20, 40, 60], grid=False)
    g.curve((TM, ONE), color="ink", width=style.VECTOR, dash="dashed")
    g.curve((TM, MID), color="accent", width=style.CURVE)
    b.caption = "the middle"
