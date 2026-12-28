"""M3, Chapter 5, fig:orb-j2. A satellite on the equator, between 6900 km and 7100 km from the centre of the Earth,
with the J2 term of the Earth's flattening: the direction of each near point over one day, from the orbit equation
(dots), and the rate 3 pi J2 (R/p)^2 per orbit of @ex:orb-j2, 7.2 degrees a day (line). The near point moves forward,
in the direction of the motion."""

import math

import numpy as np

import _m3_05 as k
from phb.figlib import figure, style
from phb.figlib import physics as ph

TS, WS = k.satellite(1.0, 400)
RATE = math.degrees(k.DW_SAT) * k.DAY / k.T_SAT
SLOPE = np.polyfit(TS, WS, 1)[0]
assert round(RATE, 1) == 7.2 and abs(SLOPE - RATE) < 0.1 and len(TS) >= 15
ALT = ("A graph of the direction of the near point in degrees, from 0 to 8, against the time from 0 to 1 day. Fifteen "
       "dots rise in a straight line from 0 to about 7 degrees, one for each orbit, and a straight line of slope 7.2 "
       "degrees a day passes through them.")


@figure("m3-05-j2", size=(3.4, 2.2), aspect="auto", alt=ALT)
def j2(a):
    f = ph.Frame(a, (0, 1.05), (0, 8.5), box=(0, 0, 3.0, 2.0))
    f.axes("t", r"\varpi", xunit="d", yunit="deg", xticks=[0, 0.25, 0.5, 0.75, 1.0], yticks=[0, 2, 4, 6, 8])
    f.curve(lambda t: RATE * t, 0, 1.05, color="series1", width=style.CURVE)
    for t, w in zip(TS, WS):
        f.point(t, w, color="series2", r=2.0)
    a.label(f(0.55, RATE * 0.55), r"7.2^\circ\ \text{a day}", pos="above left", color="series1", gap=4)
