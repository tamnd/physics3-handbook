"""F4, Chapter 7, fig:sep-steady. The aluminium rod with its ends at 0 C and 100 C, starting at 20 C.

hot(x, t) of _f4_07: the steady line 100 C x/L plus 399 sine modes of B_HOT, tau1 = 93.145 s. (a) T at t = 0 (the flat
start, dotted), 10, 60 (accent) and 300 s, and the steady line (dashed). (b) The transient w = T - T_s at the same
times; at t = 0 it is the line 20 C - 100 C x/L. The middle reads 20.0, 30.0 and 48.5 C after 10, 60 and 300 s, and is
within 1 K of 50 C after 339.3 s (asserted).
"""

import math

import numpy as np
from _f4_07 import B_HOT, L_AL, TAU1, hot

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.linspace(0, L_AL, 1201)
XC = 100 * X
TIMES = (10, 60, 300)
PROF = {t: hot(X, t) for t in TIMES}
STEADY = 100 * X / L_AL
assert [round(float(hot(L_AL / 2, t)), 1) for t in TIMES] == [20.0, 30.0, 48.5]
assert round(TAU1 * math.log(-B_HOT[0]), 1) == 339.3
assert abs(float(PROF[10][0])) < 1e-9 and abs(float(PROF[10][-1]) - 100) < 1e-9
I18 = 720

ALT = ("(a) Temperature along a rod 30 centimetres long, held at 0 degrees at the left end and 100 degrees at the "
       "right. The dotted start is flat at 20 degrees. Later profiles bend from the start towards a dashed straight "
       "line from 0 to 100: after 10 seconds only the ends have moved, after 60 seconds (highlighted) the middle is at "
       "30 degrees, and after 300 seconds the profile is close to the line. (b) The difference between the temperature "
       "and the straight line at the same times. It starts as a dotted falling line from plus 20 to minus 80 kelvin; "
       "at later times it is zero at both ends and shrinks into a single dip.")


@figure("f4-07-steady", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def steady(a, b):
    f = ph.Frame(a, (0, 30), (0, 100), box=(0, 0, 2.0, 1.45))
    f.axes("x", "T", "cm", "^\\circ C", xticks=[0, 10, 20, 30], yticks=[0, 50, 100], grid=False)
    f.curve((XC, STEADY), color="ink", width=style.VECTOR, dash="dashed")
    f.curve(([0, 30], [20, 20]), color="ink", width=style.VECTOR, dash="dotted")
    for t in TIMES:
        f.curve((XC, PROF[t]), color="accent" if t == 60 else "ink", width=style.CURVE if t == 60 else style.VECTOR)
    a.label(f(28, float(PROF[10][1120])), "10\\,\\mathrm{s}", pos="below right", size="small", gap=2)
    a.label(f(20, float(PROF[60][800])), "60\\,\\mathrm{s}", pos="below right", size="small", color="accent", gap=2)
    a.label(f(8, float(PROF[300][320])), "300\\,\\mathrm{s}", pos="above left", size="small", gap=2)
    a.caption = "the temperature"

    g = ph.Frame(b, (0, 30), (-85, 25), box=(0, 0, 2.0, 1.45))
    g.axes("x", "w", "cm", "K", xticks=[0, 10, 20, 30], yticks=[-80, -40, 0, 20], grid=False)
    b.path([g(0, 0), g(30, 0)], color="muted", width=style.CTRL)
    g.curve((XC, 20 - STEADY), color="ink", width=style.VECTOR, dash="dotted")
    for t in TIMES:
        g.curve((XC, PROF[t] - STEADY), color="accent" if t == 60 else "ink",
                width=style.CURVE if t == 60 else style.VECTOR)
    b.label(g(18, float(PROF[60][I18] - STEADY[I18])), "60\\,\\mathrm{s}", pos="above", size="small",
            color="accent", gap=2)
    b.caption = "the transient"
