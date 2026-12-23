"""S14, Chapter 12, fig:spr-hooke-graph (01-spr-hooke), the still of the moving figure spr-hooke. The force on the test
spring of _s14_12a.py against its extension: k = 25 N/m, a straight line to the limit of proportionality P (5.5 N,
0.220 m), then the curve x = F/k + BEND (F - F_P)^2 with BEND = 0.03 m/N^2 up to seven loads. E is the elastic limit
(6.0 N, 0.2475 m). The dots are one to seven loads of 100 g (0.981 N each). A dashed line of slope k from the seventh
dot down to the extension axis shows the spring as the seven loads come off; it meets the axis at 0.0561 m.
"""

import numpy as np

from _s14_12a import F_E, F_P, K, LOADS, X_E, X_LOADS, X_P, X_SET, extension

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A graph of the force in newtons, from 0 to 7, against the extension in metres, from 0 to 0.35. Seven dots lie "
       "on a line. The line is straight from the origin to a point marked P, then bends to the right, and a point "
       "marked E lies a little further along it. The words P, limit of proportionality and E, elastic limit stand "
       "at the top left. A dashed line runs from the last dot down to the extension axis, parallel to the straight "
       "part, and meets the axis to the right of the origin. It is marked loads taken off.")


@figure("s14-12-hooke-graph", size=(4.6, 2.6), aspect="auto", alt=ALT)
def hooke_graph(c):
    f = ph.Frame(c, (0, 0.36), (0, 7.6), box=(0, 0, 3.5, 2.1))
    f.axes("x", "F", "m", "N", xticks=[0, 0.1, 0.2, 0.3], yticks=[0, 2, 4, 6], grid=False, over=(0.15, 0.12))
    Fs = np.linspace(0, LOADS[7], 200)
    c.path([f(extension(F), F) for F in Fs], color="accent", width=2.0)
    for x, F in zip(X_LOADS[1:], LOADS[1:]):
        f.point(x, F)
    for x, F, name in ((X_P, F_P, "P"), (X_E, F_E, "E")):
        c.circle(tuple(f(x, F)), 0.045, color="ink", width=0.9, fill="white")
        c.label(f(x, F), name, pos="above left", gap=3)
    c.path([f(X_LOADS[7], LOADS[7]), f(X_SET, 0.0)], color="muted", dash="dashed")
    xm = 0.5 * (X_LOADS[7] + X_SET) + 0.004
    c.text(f(xm, 0.5 * LOADS[7]), "loads taken off", pos="right", gap=5)
    c.label(f(0.012, 7.0), "P", pos="right", gap=0)
    c.text(f(0.035, 7.0), "limit of proportionality", pos="right", gap=0)
    c.label(f(0.012, 6.2), "E", pos="right", gap=0)
    c.text(f(0.035, 6.2), "elastic limit", pos="right", gap=0)
    assert K == 25.0
