"""F3, Chapter 14, fig:fsr-power. How the power of a square wave is shared among its harmonics.

Harmonic n carries b_n^2/2 = 8A^2/(n pi)^2 of the mean power A^2: 81.1 percent for n = 1, 9.0 for n = 3, 3.2 for n = 5
and 1.7 for n = 7. The running total reaches 93.3 percent at n = 5 and 97.5 percent at n = 15 (asserted).
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

NS = list(range(1, 16, 2))
P = {n: 800 / (n * math.pi) ** 2 for n in NS}
RUN = {}
_s = 0.0
for _n in NS:
    _s += P[_n]
    RUN[_n] = _s
assert abs(P[1] - 81.06) < 0.01 and abs(P[3] - 9.01) < 0.01 and abs(P[5] - 3.24) < 0.01 and abs(P[7] - 1.65) < 0.01
assert abs(RUN[5] - 93.31) < 0.01 and abs(RUN[15] - 97.47) < 0.01

ALT = ("A bar chart against the odd harmonic number n from 1 to 15. The bar of the first harmonic reaches 81 "
       "percent of the power; the bars of 3, 5 and 7 are 9.0, 3.2 and 1.7 percent, and the rest are smaller. Dots "
       "joined by a line show the running total: 81, 90, 93, 95 and so on, up to 97.5 percent at n = 15, below a "
       "dashed line at 100 percent.")


@figure("f3-14-power", size=(WIDE, 2.2), alt=ALT)
def power(c):
    f = ph.Frame(c, (0, 16.5), (0, 105), box=(0, 0, 3.4, 1.9))
    f.axes("", "", xticks=NS, yticks=(0, 20, 40, 60, 80, 100))
    c.label(f(0, 105) + (0, 0.2), r"\text{percent of the power}", pos="right", gap=2)
    c.label(f(16.5, 0) + (0.2, 0), r"n", pos="right", gap=2)
    c.path([f(0, 100), f(16.5, 100)], color="ink", width=style.CTRL, dash="dashed")
    for n in NS:
        c.region([f(n - 0.45, 0), f(n + 0.45, 0), f(n + 0.45, P[n]), f(n - 0.45, P[n])], color="accent", k=0.55,
                 edge="accent", width=style.CTRL)
    c.path([f(n, RUN[n]) for n in NS], color="ink", width=style.CTRL)
    for n in NS:
        c.point(f(n, RUN[n]), color="ink", r=1.5)
    c.label(f(1, P[1]), "81.1", pos="below", gap=5)
    c.label(f(3, P[3]), "9.0", pos="above", gap=2)
    c.label(f(5, P[5]), "3.2", pos="above", gap=2)
    c.label(f(9, RUN[9]), r"\text{running total}", pos="below right", gap=3)
