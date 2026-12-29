"""M3, Chapter 7, fig:rgd-window. What a tossed phone can show: the time from the release to the first zero of
omega_2 against the rate Omega about axis 2, for the start (eps Omega, Omega, eps Omega) with eps = 0.02, 0.05 and
0.1, from Euler's equations (_m3_07.spins; the time scales exactly as 1/Omega, so one run at 10 rad/s serves). The
flat lines are the flights 2 sqrt(2h/g) of a phone that rises h = 0.3, 0.5 and 0.8 m; the grey band beyond
2000 degrees a second (34.9 rad/s) is where many gyroscopes clip. The numbers of the text are asserted: the first
flip at 0.94 s for the opening toss, at 0.29 s for 25 rad/s with 5 percent, the next one 0.48 s later, and
lambda = 19.4 per second at 25 rad/s."""

import math

import numpy as np

import _m3_07 as k
from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

G = 9.81
EPS = (0.02, 0.05, 0.1)
TT, WS = k.spins([(e * 10, 10, e * 10) for e in EPS] + [(0.1, 10, 0.1)], 2.5)
Z = [k.zeros(TT, WS[:, n, 1]) for n in range(4)]
FIRST = {e: Z[n][0] * 10 for n, e in enumerate(EPS)}      # first zero times Omega, in rad
assert round(Z[3][0], 2) == 0.94
assert [round(FIRST[e] / 10, 3) for e in EPS] == [0.855, 0.737, 0.646]
assert round(FIRST[0.05] / 25, 2) == 0.29 and round((Z[1][1] - Z[1][0]) * 10 / 25, 2) == 0.48
assert round(25 * k.growth(), 1) == 19.4
FLIGHT = {h: 2 * math.sqrt(2 * h / G) for h in (0.3, 0.5, 0.8)}
assert round(FLIGHT[0.5], 2) == 0.64 and round(FLIGHT[0.8], 2) == 0.81
ALT = ("A graph of time, in seconds, against the spin rate from 10 to 40 radians per second. Three falling curves "
       "give the time to the first flip for wobbles of 2, 5 and 10 percent; at 10 radians per second they lie near "
       "0.65 to 0.85 seconds, and at 25 near 0.26 to 0.34. Three flat lines mark the flights of a phone that rises "
       "0.3, 0.5 and 0.8 metres, at 0.49, 0.64 and 0.81 seconds. A grey band covers rates above 34.9 radians per "
       "second, where the gyroscope clips. The curves fall below the flat line for half a metre from about 10 to 14 "
       "radians per second on.")


@figure("m3-07-window", size=(WIDE, 2.4), alt=ALT)
def window(c):
    f = ph.Frame(c, (10, 40), (0, 1.0), box=(0, 0, 4.2, 2.2))
    c.region([f(k.GYRO, 0), f(40, 0), f(40, 1.0), f(k.GYRO, 1.0)], color="ink", k=0.88)
    c.label(f(37.5, 0.9), r"\text{clips}", pos="center", color="mutedtext", size="small")
    f.axes(r"\Omega", "t", "rad/s", "s", xticks=[10, 15, 20, 25, 30, 35, 40], yticks=[0, 0.5, 1.0])
    om = np.linspace(10, 40, 121)
    for e, col in zip(EPS, ("series1", "series2", "series3")):
        f.curve((om, FIRST[e] / om), color=col, width=style.CURVE)
        c.label(f(10.3, FIRST[e] / 10.3), rf"{round(100 * e)}\,\%", pos="left", color=col, size="small", gap=3)
    for h, t in FLIGHT.items():
        c.path([f(10, t), f(k.GYRO, t)], color="ink", width=style.CTRL, dash="dashed")
        c.label(f(k.GYRO, t), rf"{h:g}\ \mathrm{{m}}", pos="right", size="small", gap=2)
