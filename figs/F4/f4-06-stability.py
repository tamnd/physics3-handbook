"""F4, Chapter 6, fig:pde-stability. The explicit method on a spike (the still of interactive/pde-stability).

explicit() of _f4_06: 41 points, a spike 40 K high at the middle, the ends at 0, 50 steps of u + r (second
difference). (a) r = 0.45, the start value of the moving figure: the grid values (dots) and the Gaussian of the true
equation, area 40 K h and sigma^2 = 2 r 50 h^2, peak 40/sqrt(2 pi 45) = 2.3788 K (line); the grid peak is 2.3677 K
(asserted). (b) r = 0.55: the values in units of 10^4 K, a zigzag between -2.1e4 and 2.1e4 (asserted: max 21351 K).
(c) |g| = |1 - 4 r| against r from 0 to 0.7, with the level 1 and r = 1/2 (dotted), and a dot at r = 0.45.
"""

import math

import numpy as np
from _f4_06 import H_SPIKE, J_SPIKE, N_STEPS, explicit

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

I = np.arange(J_SPIKE) - J_SPIKE // 2
U45 = explicit(0.45)
U55 = explicit(0.55)
S2 = 2 * 0.45 * N_STEPS
assert round(float(U45.max()), 4) == 2.3677 and round(H_SPIKE / math.sqrt(2 * math.pi * S2), 4) == 2.3788
assert round(float(U55.max())) == 21351 and float(U55.min()) < -2.0e4
assert abs(abs(1 - 4 * 0.55) ** 50 - 9100.4) < 0.1
XG = np.linspace(-20, 20, 401)
GAUSS = H_SPIKE / math.sqrt(2 * math.pi * S2) * np.exp(-XG ** 2 / (2 * S2))
R = np.linspace(0, 0.7, 141)

ALT = ("(a) Dots of the temperature on 41 grid points after 50 steps with r equal to 0.45: a smooth bump about 2.4 "
       "kelvin high that sits on a bell curve. (b) The same run with r equal to 0.55: the values flip sign from "
       "point to point and reach about plus and minus 20 thousand kelvin near the middle. (c) The size of the "
       "zigzag factor against r: a V shape that falls from 1 at r equal to 0 to 0 at 0.25 and rises through 1 at "
       "0.5, marked by dotted lines, to 1.8 at 0.7. A dot marks r equal to 0.45.")


@figure("f4-06-stability", size=(FULL, 1.9), panels=3, share=False, alt=ALT)
def stability(a, b, c):
    f = ph.Frame(a, (-20, 20), (0, 3.4), box=(0, 0, 1.4, 1.3))
    f.axes("i", "u", "", "K", xticks=[-20, 0, 20], yticks=[0, 1, 2, 3], grid=False, yat=-20)
    f.curve((XG, GAUSS), color="ink", width=style.VECTOR)
    for i, v in zip(I, U45):
        f.point(float(i), float(v), r=1.4, color="accent")
    a.label(f(-20, 3.4), "r = 0.45", pos="below right", size="small", gap=6, color="accent")
    a.caption = "stable"

    g = ph.Frame(b, (-20, 20), (-2.5, 3.9), box=(0, 0, 1.4, 1.3))
    g.axes("i", "u", "", "10^4\\,K", xticks=[-20, 0, 20], yticks=[-2, 0, 2], grid=False, yat=-20, xat=-2.5)
    b.path([g(-20, 0), g(20, 0)], color="light", width=style.GRID)
    g.curve((I.astype(float), U55 / 1e4), color="ink", width=style.CTRL)
    for i, v in zip(I, U55):
        g.point(float(i), float(v) / 1e4, r=1.4)
    b.label(g(20, 3.9), "r = 0.55", pos="below left", size="small", gap=6)
    b.caption = "unstable"

    h = ph.Frame(c, (0, 0.7), (0, 2), box=(0, 0, 1.4, 1.3))
    h.axes("r", "|g|", "", "", xticks=[0, 0.25, 0.5], yticks=[0, 1, 2], grid=False)
    c.path([h(0, 1), h(0.7, 1)], color="muted", width=style.CTRL, dash="dotted")
    c.path([h(0.5, 0), h(0.5, 2)], color="muted", width=style.CTRL, dash="dotted")
    h.curve((R, np.abs(1 - 4 * R)), color="ink", width=style.CURVE)
    h.point(0.45, 0.8, r=2.0, color="accent")
    c.caption = "the zigzag factor"
