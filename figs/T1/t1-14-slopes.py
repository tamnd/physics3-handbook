"""T1, Chapter 14, fig:stt-slopes. The entropies of two Einstein solids in contact and their sum.

60 and 40 oscillators with 100 quanta, S/k = ln Omega by eq:stt-einstein. The tangents at 20 quanta in A have the slopes
ln(1 + N/q) of eq:stt-solid: ln 4 = 1.39 for A, and -ln 1.5 = -0.41 for B. Asserted: the values at 20 and 60 quanta.
"""

import math

from _t1_14 import solid

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

A = [math.log(solid(60, k)) for k in range(101)]
B = [math.log(solid(40, 100 - k)) for k in range(101)]
S = [x + y for x, y in zip(A, B)]
assert (round(A[20], 1), round(B[20], 1), round(S[20], 1), round(S[60], 1)) == (42.4, 72.7, 115.1, 132.2)
SA, SB = math.log(1 + 60 / 20), math.log(1 + 40 / 80)

ALT = ("Entropy in units of the Boltzmann constant, from 0 to 150, against the quanta in A from 0 to 100. The curve"
       " of A rises from 0 to 102, steeply at first. The curve of B falls from 80 to 0, slowly at first. Their sum "
       "rises from 80 to a flat top of 132 at 60 quanta and falls to 102. At 20 quanta short tangents show the "
       "steep slope of A and the slight slope of B. An arrow along the sum points toward the top.")


@figure("t1-14-slopes", size=(WIDE, 2.9), alt=ALT)
def slopes(c):
    f = ph.Frame(c, (0, 100), (0, 150), box=(0, 0, 3.6, 2.4))
    f.axes(r"q_\mathrm{A}", r"S/k_\mathrm{B}", "", "", xticks=[0, 20, 40, 60, 80, 100], yticks=[0, 50, 100, 150],
           over=0.14)
    q = list(range(101))
    c.path([f(20, 0), f(20, S[20])], color="muted", width=style.CTRL, dash="dashed")
    c.path([f(60, 0), f(60, S[60])], color="muted", width=style.CTRL, dash="dashed")
    f.curve((q, A), color="series1")
    f.curve((q, B), color="series2", dash="dash dot")
    f.curve((q, S), color="ink")
    for y, s, d in ((A[20], SA, 13), (B[20], -SB, 16)):
        c.path([f(20 - d, y - s * d), f(20 + d, y + s * d)], color="ink", width=style.VECTOR)
        c.point(f(20, y), r=1.9)
    c.point(f(20, S[20]), r=1.9)
    c.point(f(60, S[60]), r=1.9)
    c.arrow(f(23, S[23] + 9), f(40, S[40] + 9), width=style.VECTOR)
    c.label(f(100, A[100]), r"S_\mathrm{A}", pos="below left", gap=6, color="series1")
    c.label(f(88, B[88]), r"S_\mathrm{B}", pos="above right", gap=3, color="series2")
    c.label(f(80, S[80]), r"S_\mathrm{A} + S_\mathrm{B}", pos="above right", gap=2)
