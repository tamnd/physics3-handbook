"""F3, Chapter 14, fig:fsr-gibbs. The overshoot at a jump moves but does not shrink.

The square wave near its jump at t = 0, with S_N for N = 9, 49 and 199. The first peak is at t = T/(2(N + 1)):
0.05 T, 0.01 T and 0.0025 T, and it overshoots by 0.0912, 0.0896 and 0.0895 of the jump 2A (asserted). The dashed
line is the limit 1 + 2 x 0.0894899 = 1.179.
"""

import numpy as np
from _f3_14 import GIBBS, partial

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = np.linspace(-0.1, 0.2, 6001)
NS = (9, 49, 199)
for _N, _o in zip(NS, (0.0912, 0.0896, 0.0895)):
    _tp = 0.5 / (_N + 1)
    assert abs((partial("square", _N, _tp) - 1) / 2 - _o) < 1e-4
TOP = 1 + 2 * GIBBS

ALT = ("Three graphs of the square wave near its jump from minus A to plus A at t = 0, from t = minus 0.1 T to "
       "0.2 T, each with a partial sum in the accent colour, for N = 9, 49 and 199. Each sum rises through the "
       "jump, overshoots to the same height, 1.18 A, marked by a dashed line, and then ripples about A. As N "
       "grows the rise gets steeper and the first peak moves closer to the jump, from 0.05 T to 0.0025 T, but its "
       "height stays the same.")


def panel(c, N, cap):
    f = ph.Frame(c, (-0.1, 0.2), (-1.3, 1.45), box=(0, 0, 1.45, 1.6))
    f.axes("", "", xticks=(-0.1, 0, 0.1, 0.2), yticks=(-1, 0, 1), xat=-1.3, yat=-0.1,
           xticklabels=("", "0", "0.1", "0.2"))
    c.path([f(-0.1, 0), f(0.2, 0)], color="light", width=style.GRID)
    c.label(f(0.2, -1.3) + (0.2, 0), r"t/T", pos="right", gap=2)
    c.path([f(-0.1, -1), f(0, -1), f(0, 1), f(0.2, 1)], color="muted", width=style.CTRL)
    c.path([f(-0.1, TOP), f(0.2, TOP)], color="ink", width=style.CTRL, dash="dashed")
    f.curve((T, partial("square", N, T)), color="accent", width=style.VECTOR)
    c.caption = cap


@figure("f3-14-gibbs", size=(FULL, 2.2), panels=3, share=False, alt=ALT)
def gibbs(a, b, c):
    panel(a, 9, r"$N = 9$")
    panel(b, 49, r"$N = 49$")
    panel(c, 199, r"$N = 199$")
