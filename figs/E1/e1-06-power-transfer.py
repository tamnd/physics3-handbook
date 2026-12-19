"""E1, Chapter 6, fig:cur-power-transfer. The power in the load and the efficiency, against the load resistance.

A battery with E = 1.5 V and r = 0.5 ohm drives a load R. (a) The power in the load, P = E^2 R/(R + r)^2, is zero
for R = 0 (all the power stays in the battery) and for very large R (no current). It is largest, E^2/4r = 1.125 W,
when R = r. (b) The efficiency, the fraction of the power from the source that reaches the load, is R/(R + r). At the
peak of (a) it is only 50 %; at R = 2.5 ohm (Example ex:cur-battery-load) it is 83 %.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

EMF, R_INT = 1.5, 0.5


def p_load(R):
    return EMF ** 2 * R / (R + R_INT) ** 2


rs = np.linspace(0, 5, 2001)
assert abs(rs[np.argmax(p_load(rs))] - R_INT) < 0.003
assert abs(p_load(R_INT) - 1.125) < 1e-12 and abs(p_load(2.5) - 0.625) < 1e-12

ALT = ("Two graphs against the load resistance R, from 0 to 5 ohms. The first shows the power in the load: it rises "
       "from zero, has a peak of 1.125 watts at R equal to r, 0.5 ohms, and then falls slowly. The second shows the "
       "efficiency R over R plus r: it rises from zero, passes 50 percent at R equal to r and 83 percent at 2.5 "
       "ohms, and comes near 100 percent for large R.")


@figure("e1-06-power-transfer", size=(FULL, 2.0), panels=2, alt=ALT)
def power(a, b):
    f = ph.Frame(a, (0, 5), (0, 1.3), box=(0, 0, 2.4, 1.8))
    f.axes("R", "P", r"\text{Ω}", "W", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 0.5, 1.0])
    f.curve(p_load, 0, 5, color="accent", n=400)
    a.path([f(R_INT, 0), f(R_INT, 1.125)], color="muted", width=style.CONSTR, dash="dotted")
    f.point(R_INT, 1.125)
    a.label(f(R_INT, 1.125), r"R = r", pos="above right", size="footnotesize")
    a.caption = "power in the load"
    g = ph.Frame(b, (0, 5), (0, 1.1), box=(0, 0, 2.4, 1.8))
    g.axes("R", r"\eta", r"\text{Ω}", "", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 0.5, 1.0])
    g.curve(lambda R: R / (R + R_INT), 0, 5, color="accent", n=400)
    for R in (R_INT, 2.5):
        e = R / (R + R_INT)
        b.path([g(R, 0), g(R, e)], color="muted", width=style.CONSTR, dash="dotted")
        g.point(R, e)
    b.label(g(R_INT, 0.5), r"50\ \%", pos="right", size="footnotesize")
    b.label(g(2.5, 2.5 / 3), r"83\ \%", pos="below right", size="footnotesize")
    b.caption = "efficiency"
