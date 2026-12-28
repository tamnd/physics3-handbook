"""F4, Chapter 10, fig:bsl-can. The can of ex:bsl-can heating in a retort, eq:bsl-cylinder-heat.

a = 3.7 cm, D = 1.5e-7 m^2/s, so a^2/D = 9127 s; the can starts at 70 °C in a retort at 121 °C. T = 121 - 51
theta/theta_0 with thirty modes. (a) T across the can, r from -3.7 to 3.7 cm, at 5, 20, 40 and 69 min (accent), each
labelled at the centre. The centre is at 70.0, 83.8, 103.2 and 115.1 °C (asserted). (b) T at the centre against t from
0 to 100 min (accent), at t = 0 the start, 70 °C, which thirty modes miss, and the first mode alone (dashed, drawn
from 62 °C up); a dot where the centre reaches 115 °C, at 68.7 min (asserted). A dotted line at 121 °C in both panels.
"""

import math

import numpy as np
from _f4_10 import _zeros, jn

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A, D, T0, TR = 0.037, 1.5e-7, 70.0, 121.0
TAU = A * A / D
Z = _zeros(0, 30)
C = [2 / (j * float(jn(1, j))) for j in Z]


def temp(s, minutes, terms=30):
    s = np.asarray(s, float)
    th = sum(c * jn(0, j * np.abs(s)) * math.exp(-j * j * minutes * 60 / TAU) for c, j in list(zip(C, Z))[:terms])
    return TR - (TR - T0) * th


TIMES = [5, 20, 40, 69]
assert [round(float(temp(0.0, t)), 1) for t in TIMES] == [70.0, 83.8, 103.2, 115.1]
lo, hi = 60.0, 80.0
for _ in range(50):
    m = 0.5 * (lo + hi)
    lo, hi = (m, hi) if temp(0.0, m) < 115 else (lo, m)
T115 = 0.5 * (lo + hi)
assert round(T115, 1) == 68.7
assert abs(float(temp(0.0, 30)) - float(temp(0.0, 30, terms=1))) < 0.2

S = np.linspace(-1, 1, 801)
TT = np.linspace(0, 100, 501)
TC = np.array([T0] + [float(temp(0.0, t)) for t in TT[1:]])
T1 = TR - (TR - T0) * C[0] * np.exp(-Z[0] ** 2 * TT * 60 / TAU)
K1 = T1 >= 62

ALT = ("(a) Temperature across a can 7.4 centimetres wide, from 60 to 125 degrees, at 5, 20, 40 and 69 minutes. Each "
       "curve is pinned at 121 degrees at both walls and dips to a flat bottom in the middle, at 70, 84, 103 and 115 "
       "degrees. (b) The temperature at the centre against time from 0 to 100 minutes: flat at 70 for the first few "
       "minutes, then rising and levelling off toward 121. The first mode alone, dashed, starts below the frame and "
       "joins the full curve by about 25 minutes. A dot marks 115 degrees at 69 minutes.")


@figure("f4-10-can", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def can(a, b):
    f = ph.Frame(a, (-3.7, 3.7), (60, 125), box=(0, 0, 2.5, 1.65))
    f.axes("r", "T", "cm", "^\\circ C", xticks=[-3.7, 0, 3.7], yticks=[60, 80, 100, 120], grid=False, yat=-3.7)
    a.path([f(-3.7, TR), f(3.7, TR)], color="muted", width=style.CONSTR, dash="dotted")
    for t in TIMES:
        f.curve((3.7 * S, temp(S, t)), color="accent", width=style.CURVE if t == 69 else style.VECTOR)
        a.label(f(0.0, float(temp(0.0, t))), f"{t}\\,\\mathrm{{min}}", pos="below", size="small", gap=2)
    a.caption = "across the can"

    g = ph.Frame(b, (0, 100), (60, 125), box=(0, 0, 2.5, 1.65))
    g.axes("t", "T", "min", "^\\circ C", xticks=[0, 25, 50, 75, 100], yticks=[60, 80, 100, 120], grid=False)
    b.path([g(0, TR), g(100, TR)], color="muted", width=style.CONSTR, dash="dotted")
    g.curve((TT[K1], T1[K1]), color="ink", width=style.VECTOR, dash="dashed")
    g.curve((TT, TC), color="accent")
    g.point(T115, 115.0, color="accent", r=1.8)
    b.label(g(T115, 115.0), "115\\,^\\circ\\mathrm{C}", pos="below right", size="small", gap=3)
    b.caption = "at the centre"
