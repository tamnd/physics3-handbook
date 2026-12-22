"""F1, Chapter 2, fig:oom-exr-read-log. The period of the orbit of the eight planets against the semi-major axis of the
orbit on log axes, from data/F1/nasa-planets, with the ticks of 2 to 9 so that a point can be read off. Mars and
Neptune, the points of exr:oom-kepler-loglog, are open circles.
"""

import math

from phb.figlib import WIDE, figure

from _f1_01 import Frame, log_ticks
from _f1_02 import BODIES

PLANETS = [n for n, b in BODIES.items() if b[0] == "Sun" and n != "Pluto"]
XR, YR = (1e10, 1e13), (10, 1e5)            # a in m, period in days
POS = {"Mercury": "right", "Venus": "right", "Earth": "right", "Mars": "right", "Jupiter": "left",
       "Saturn": "left", "Uranus": "left", "Neptune": "left"}
assert len(PLANETS) == 8

ALT = ("A graph on log axes: the period of the orbit in days up, from 10 to 100 000, against the semi-major axis in "
       "metres across, from 10 to the 10 to 10 to the 13, with short ticks at 2 to 9 times each power of ten on both "
       "axes. Eight points, each with the name of its planet, rise on a straight line from Mercury at the lower left "
       "through Venus, Earth, Mars, Jupiter, Saturn and Uranus to Neptune at the upper right. The points of Mars and "
       "Neptune are open circles; the others are filled.")


@figure("f1-02-exr-read-log", size=(WIDE, 3.0), alt=ALT)
def read_log(c):
    f = Frame(c, XR, YR, (0, 0, 2.7, 2.4), logx=True, logy=True)
    xt, xl = log_ticks(10, 13)
    yt, yl = log_ticks(1, 5)
    yl = ["10", "100", "1000", "10^{4}", "10^{5}"]
    f.axes(xlabel="a (m)", ylabel="period (days)", xticks=xt, yticks=yt, xticklabels=xl, yticklabels=yl)
    for lo, hi, axis in ((10, 13, "x"), (1, 5, "y")):
        for k in range(lo, hi):
            for m in range(2, 10):
                v = m * 10.0**k
                if axis == "x":
                    c.tick(f(v, YR[0]), (0, 1), length=3, color="muted")
                    f.vline(v, color="light", width=0.25)
                else:
                    c.tick(f(XR[0], v), (1, 0), length=3, color="muted")
                    f.hline(v, color="light", width=0.25)
    for n in PLANETS:
        a, p = BODIES[n][4], BODIES[n][5]
        f.mark(a, p, color="accent", hollow=n in ("Mars", "Neptune"), r=2.2)
        c.text(f(a, p), n, pos=POS[n], gap=4)
