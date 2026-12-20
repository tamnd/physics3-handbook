"""M2, Chapter 1, fig:sho-reading-a-curve. How to read A, T and phi from a graph of x(t) (@eq:sho-solution).

Drawn for x = A cos(omega0 t - phi) with phi = pi/3, so the first crest is at t = phi/omega0 = T/6. The amplitude
is marked from the middle line to a crest, the period from one crest to the next, and phi/omega0 from t = 0 to the
first crest.
"""

import math

from _m2_01 import X

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PHI = math.pi / 3
T1 = PHI / (2 * math.pi)        # the first crest, in units of T
assert abs(T1 - 1 / 6) < 1e-12

ALT = ("A graph of the position against time over about two periods: a cosine that starts below its crest, rises to "
       "its first crest a little after t = 0, and repeats. A vertical double arrow from the middle line to a crest is "
       "labelled A. A horizontal double arrow from the first crest to the second is labelled T. A short double arrow "
       "on the time axis from 0 to the time of the first crest is labelled phi over omega zero.")


@figure("m2-01-reading-a-curve", size=(FULL, 2.2), alt=ALT)
def reading(c):
    f = ph.Frame(c, (0, 2.1), (-1.35, 1.6), box=(0, 0, 6.6, 3.0))
    f.axes("t", "x", xticks=[], yticks=[], xat=0, grid=False)
    f.curve(lambda t: math.cos(2 * math.pi * t - PHI), 0, 2.1, color=X)
    for t in (T1, T1 + 1):
        c.segment(f(t, 0), f(t, 1.45), color="muted", width=style.CONSTR, dash="dashed")
    c.segment(f(T1 + 1.0, 0), f(T1 + 1.0, 1), color="ink", width=style.CTRL, arrow="<->")
    c.label(f(T1 + 1.0, 0.5), "A", pos="right", gap=2)
    c.segment(f(T1, 1.4), f(T1 + 1, 1.4), color="ink", width=style.CTRL, arrow="<->")
    c.label(f(T1 + 0.5, 1.4), "T", pos="above", gap=2)
    c.segment(f(0, -0.2), f(T1, -0.2), color="ink", width=style.CTRL, arrow="<->")
    c.label(f(T1 / 2, -0.2), "\\varphi/\\omega_0", pos="below", gap=2)
    c.label(f(0, 0), "0", pos="below left", size="footnotesize", gap=2)
