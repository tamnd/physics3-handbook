"""F4, Chapter 6, fig:pde-ground-wave. The yearly wave in the ground (the still of interactive/pde-ground).

The round model of Lincoln 11 SW (_f4_06): T = 12.9 C + 11.3 K exp(-z/d) cos(w (t - 207 d) - z/d), d = 4.2 m,
w = 2 pi/365.25 per day. (a) A year, 0 <= t <= 365.25 d, at the surface (dashed) and at z = 3.0 m, the start value of
the moving figure (accent): the swing 11.3 K * 0.48954 = 5.5318 K and the lag 41.522 d, the peak on day 248.52
(asserted). (b) The envelope 12.9 C +- 11.3 K exp(-z/d) against z for 0 <= z <= 15 m (ink), the mean (dotted) and the
depth z = 3.0 m (accent bar between the envelope curves).
"""

import math

import numpy as np
from _f4_06 import A0_G, D_G, DAY_G, P_YEAR, TBAR, W_DAY, ground

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

Z0 = 3.0
T = np.linspace(0, P_YEAR, 731)
FAC = math.exp(-Z0 / D_G)
LAG = Z0 / D_G / W_DAY
assert round(FAC, 5) == 0.48954 and round(A0_G * FAC, 4) == 5.5318 and round(LAG, 3) == 41.522
assert round(DAY_G + LAG, 2) == 248.52
assert abs(float(ground(Z0, DAY_G + LAG)) - (TBAR + A0_G * FAC)) < 1e-12
ZZ = np.linspace(0, 15, 301)
ENV = A0_G * np.exp(-ZZ / D_G)

ALT = ("(a) The temperature in degrees Celsius against the day of the year. A dashed cosine at the surface swings "
       "from about 2 to 24 degrees with its peak in late July. A highlighted cosine at 3 metres swings half as much, "
       "from about 7 to 18 degrees, and peaks about six weeks later. (b) Two curves against the depth from 0 to 15 "
       "metres close in on a dotted level line at 12.9 degrees, from 24 and 2 degrees at the surface. A highlighted "
       "bar at 3 metres spans the swing there.")


@figure("f4-06-ground-wave", size=(FULL, 2.0), panels=2, ratios=(1.3, 1.0), share=False, alt=ALT)
def ground_wave(a, b):
    f = ph.Frame(a, (0, 366), (0, 26), box=(0, 0, 2.5, 1.5))
    f.axes("t", "T", "d", "°C", xticks=[0, 120, 240, 360], yticks=[0, 10, 20], grid=False)
    f.curve((T, ground(0.0, T)), color="ink", width=style.CTRL, dash="dashed")
    f.curve((T, ground(Z0, T)), color="accent", width=style.CURVE)
    a.label(f(DAY_G, TBAR + A0_G), "z = 0", pos="above", size="small", gap=3)
    a.label(f(DAY_G + LAG, TBAR + A0_G * FAC), "z = 3.0\\,\\mathrm{m}", pos="above right", size="small", gap=3,
            color="accent")
    a.caption = "a year at two depths"

    g = ph.Frame(b, (0, 15), (0, 26), box=(0, 0, 1.9, 1.5))
    g.axes("z", "T", "m", "°C", xticks=[0, 5, 10, 15], yticks=[0, 10, 20], grid=False)
    g.curve((ZZ, TBAR + ENV), color="ink", width=style.VECTOR)
    g.curve((ZZ, TBAR - ENV), color="ink", width=style.VECTOR)
    b.path([g(0, TBAR), g(15, TBAR)], color="muted", width=style.CTRL, dash="dotted")
    b.path([g(Z0, TBAR - A0_G * FAC), g(Z0, TBAR + A0_G * FAC)], color="accent", width=style.CURVE)
    b.label(g(Z0, TBAR + A0_G * FAC), "z", pos="above", size="small", gap=3, color="accent")
    b.caption = "the swing shrinks"
