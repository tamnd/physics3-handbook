"""F4, Chapter 6, fig:pde-relax. Jacobi sweeps on a square plate with one edge at 60 C and three at 20 C.

jacobi() of _f4_06, all inner values starting at 20 C. (a) The 7 x 7 inner values of a grid of 8 intervals after 100
sweeps, rounded to whole degrees, with the hot edge at the top; the centre (accent) is 29.994 C (asserted), and every
inner value is within 0.01 K of the mean of its four neighbours (asserted). (b) The centre against the number of
sweeps, 0 to 400, for 8 intervals (accent) and 16 intervals (dashed): 22.968, 29.698 and 29.994 C after 10, 50 and
100 sweeps for 8, and 27.686 C after 100 for 16; within 0.1 K of 30 C after 64 and 262 sweeps (asserted).
"""

import numpy as np
from _f4_06 import jacobi

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

U8, C8 = jacobi(8, 400)
U8_100, _ = jacobi(8, 100)
_, C16 = jacobi(16, 400)
assert [round(float(C8[k - 1]), 3) for k in (10, 50, 100)] == [22.968, 29.698, 29.994]
assert round(float(C16[99]), 3) == 27.686
assert int(np.argmax(np.abs(C8 - 30) < 0.1)) + 1 == 64 and int(np.argmax(np.abs(C16 - 30) < 0.1)) + 1 == 262
_m = 0.25 * (U8_100[2:, 1:-1] + U8_100[:-2, 1:-1] + U8_100[1:-1, 2:] + U8_100[1:-1, :-2])
assert float(np.abs(_m - U8_100[1:-1, 1:-1]).max()) < 0.01
N = np.arange(0, 401)
C8F = np.concatenate([[20.0], C8])
C16F = np.concatenate([[20.0], C16])

ALT = ("(a) A square grid of 7 by 7 numbers, the temperatures inside a plate whose top edge is at 60 degrees and "
       "whose other three edges are at 20. The numbers fall from about 45 near the middle of the top edge to about 21 "
       "near the bottom corners; the centre, highlighted, reads 30. (b) The centre temperature against the number of "
       "sweeps from 0 to 400. A highlighted curve for 8 intervals rises from 20 to 30 degrees within about 60 "
       "sweeps; a dashed curve for 16 intervals rises more slowly and reaches 30 after about 250.")


@figure("f4-06-relax", size=(FULL, 2.2), panels=2, ratios=(1.0, 1.15), share=False, alt=ALT)
def relax(a, b):
    a.view(-0.7, 8.7, -0.9, 8.9)
    a.path([(0, 0), (8, 0), (8, 8), (0, 8), (0, 0)], color="ink", width=style.AXIS)
    a.path([(0, 8), (8, 8)], color="accent", width=style.CURVE)
    a.label((4, 8), "60\\,\\mathrm{°C}", pos="above", size="small", gap=3)
    a.label((4, 0), "20\\,\\mathrm{°C}", pos="below", size="small", gap=3)
    a.label((0, 4), "20", pos="left", size="small", gap=3)
    a.label((8, 4), "20", pos="right", size="small", gap=3)
    for i in range(1, 8):
        for j in range(1, 8):
            v = int(round(float(U8_100[i, j])))
            a.label((j, i), str(v), pos="center", size="small", color="accent" if i == j == 4 else "ink")
    a.caption = "after 100 sweeps"

    g = ph.Frame(b, (0, 400), (20, 31), box=(0, 0, 2.2, 1.6))
    g.axes("n", "T_\\mathrm{c}", "", "°C", xticks=[0, 100, 200, 300, 400], yticks=[20, 25, 30], grid=False)
    b.path([g(0, 30), g(400, 30)], color="muted", width=style.CTRL, dash="dotted")
    g.curve((N, C16F), color="ink", width=style.VECTOR, dash="dashed")
    g.curve((N, C8F), color="accent", width=style.CURVE)
    b.text(g(70, 29.4), "8 intervals", pos="below right", size="small", gap=3, color="accent")
    b.text(g(160, 25.0), "16 intervals", pos="right", size="small", gap=4)
    b.caption = "the centre"
