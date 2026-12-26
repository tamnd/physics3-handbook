"""F4, Chapter 10, fig:bsl-functions. The Bessel functions J_0, J_1, J_2 and Y_0 from x = 0 to 20.

J_0 in accent, J_1 and J_2 in ink, thinner, Y_0 dashed (y0() of _f4_10, from x = 0.11, where it is -1.47, near the
bottom of the frame). The zeros of J_0 below 20, 2.4048, 5.5201, 8.6537, 11.7915, 14.9309, 18.0711 (asserted to 4
digits), are dots on the axis. Each curve is labelled near its first peak or, for Y_0, near its first rise.
"""

import numpy as np
from _f4_10 import _zeros, jn, y0

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

X = np.linspace(0, 20, 801)
XY = np.linspace(0.11, 20, 800)
Z0 = _zeros(0, 6)
assert [round(z, 4) for z in Z0] == [2.4048, 5.5201, 8.6537, 11.7915, 14.9309, 18.0711]
assert -1.6 < y0(0.11) < -1.4

ALT = ("Four curves from x = 0 to 20 that swing about zero with a slowly shrinking height. The highlighted J0 starts "
       "at 1; J1 and J2 start at 0 and reach their first peaks, about 0.58 and 0.49, further out. The dashed Y0 "
       "comes up from far below at the left edge and then swings like the others. Dots on the axis mark the six "
       "zeros of J0 below 20.")


@figure("f4-10-functions", size=(WIDE, 2.0), alt=ALT)
def functions(c):
    f = ph.Frame(c, (0, 20), (-1.5, 1.1), box=(0, 0, 4.0, 1.8))
    f.axes("x", "", "", "", xticks=[0, 5, 10, 15, 20], yticks=[-1, 0, 1], grid=False, xat=-1.5)
    c.path([f(0, 0), f(20, 0)], color="light", width=style.GRID)
    f.curve((XY, y0(XY)), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((X, jn(2, X)), color="ink", width=style.CTRL)
    f.curve((X, jn(1, X)), color="ink", width=style.VECTOR)
    f.curve((X, jn(0, X)), color="accent")
    for z in Z0:
        f.point(z, 0.0, color="accent", r=1.5)
    c.label(f(0.4, 1.0), "J_0", pos="right", size="small", gap=2, color="accent")
    c.label(f(1.84, float(jn(1, 1.84))), "J_1", pos="above", size="small", gap=2)
    c.label(f(3.05, float(jn(2, 3.05))), "J_2", pos="above right", size="small", gap=2)
    c.label(f(0.3, float(y0(0.3))), "Y_0", pos="right", size="small", gap=3)
