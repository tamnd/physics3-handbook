"""M3, Chapter 4, fig:noe-bowl. The marble of @ex:noe-bowl, computed for 1.7 s. (a) Its distance rho from the axis,
between 0.062 m and 0.130 m. (b) The rate phi dot at which it goes round, between 4.6 rad/s and 20 rad/s. (c) p_phi/m =
rho^2 phi dot, level at 0.078 m^2/s."""

import numpy as np

import _m3_04 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TS, TH, THD, PH = k.bowl_path(1.7, 6800)
RHO = k.R * np.sin(TH)
PHD = k.LZ / RHO ** 2
assert abs(PHD.min() - 4.62) < 0.02 and abs(PHD.max() - 20.09) < 0.05
P = slice(None, None, 4)
ALT = ("Three graphs against the time from 0 to 1.7 seconds. (a) The distance from the axis swings four times "
       "between about 0.13 and 0.06 metres. (b) The rate round the axis has a sharp peak near 20 radians per "
       "second each time the distance is smallest, and sinks to about 5 between the peaks. (c) The distance squared "
       "times the rate is a level line at 0.078 square metres per second.")


@figure("m3-04-bowl", size=(FULL, 2.0), panels=3, alt=ALT)
def bowl(a, b, c):
    f = ph.Frame(a, (0, 1.7), (0, 0.15), box=(0, 0, 2.4, 2.0))
    f.axes("t", r"\rho", xunit="s", yunit="m", xticks=[0, 0.5, 1, 1.5], yticks=[0, 0.05, 0.10, 0.15])
    f.curve((TS[P], RHO[P]), color="series1", width=style.VECTOR)
    a.caption = "distance from the axis"
    g = ph.Frame(b, (0, 1.7), (0, 24), box=(0, 0, 2.4, 2.0))
    g.axes("t", r"\dot\phi", xunit="s", yunit="rad/s", xticks=[0, 0.5, 1, 1.5], yticks=[0, 5, 10, 15, 20])
    g.curve((TS[P], PHD[P]), color="series1", width=style.VECTOR)
    b.caption = "rate round the axis"
    h = ph.Frame(c, (0, 1.7), (0, 0.10), box=(0, 0, 2.4, 2.0))
    h.axes("t", r"\rho^2\dot\phi", xunit="s", yunit="m^2/s", xticks=[0, 0.5, 1, 1.5], yticks=[0, 0.05, 0.10])
    h.curve((TS[P], RHO[P] ** 2 * PHD[P]), color="series2", width=style.VECTOR)
    c.label(h(1.7, k.LZ), r"0.078", pos="below left", gap=3, color="series2")
    c.caption = "momentum per mass"
