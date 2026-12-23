"""A1, Chapter 8, exr:hrd-eclipse-times. A made-up primary eclipse, seen edge on, with no darkening of the limbs: the
small star passes in front of the large one. The contacts are at 1.0, 2.5, 3.5 and 5.0 h, so t14 = 4.0 h and
t23 = 1.0 h; with the relative speed v = 150 km/s of the exercise, R_L = v (t14 + t23)/4 = 0.970 R_sun and
R_S = v (t14 - t23)/4 = 0.582 R_sun. The flat bottom is 0.30 below 1: the small disk covers (0.582/0.970)^2 = 0.36
of the large one, so the large star gives 0.30/0.36 = 0.83 of the light. The curve is drawn with overlap() of _a1_08
from these numbers, so that the reader can read the four contacts on the grid.
"""

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_08 as t

V = 150.0 * 3600 / 6.957e5                         # R_sun per hour
T14, T23, MID = 4.0, 1.0, 3.0
RL, RS = V * (T14 + T23) / 4, V * (T14 - T23) / 4
assert abs(RL - 0.970) < 0.001 and abs(RS - 0.582) < 0.001
SHARE = 0.30 / (RS / RL) ** 2
assert abs(1 - t.eclipse_light(0, RL, RS, SHARE) - 0.30) < 1e-9

ALT = ("A graph of the light of a binary star, as a fraction of its light outside the eclipse, from 0.6 to 1.05, "
       "against time in hours from 0 to 6, on a fine grid with lines every 0.5 hours and every 0.05 in light. The "
       "light stays at 1 until 1.0 hour, falls along a curve to 0.70 at 2.5 hours, stays flat at 0.70 until 3.5 "
       "hours, and rises back to 1 at 5.0 hours.")


@figure("a1-08-exr-eclipse", size=(4.25, 2.8), aspect="auto", alt=ALT)
def exr_eclipse(c):
    f = ph.Frame(c, (0.0, 6.0), (0.6, 1.05), box=(0.0, 0.0, 3.6, 2.3))
    f.axes("t", r"\mathrm{light}", "h", "", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[0.6, 0.7, 0.8, 0.9, 1.0],
           yticklabels=["0.6", "0.7", "0.8", "0.9", "1"], grid=False, over=(0.15, 0.12))
    for k in range(13):
        c.path([f(0.5 * k, 0.6), f(0.5 * k, 1.05)], color="light", width=style.GRID)
    for k in range(10):
        y = 0.6 + 0.05 * k
        c.path([f(0, y), f(6, y)], color="light", width=style.GRID)
    hs = np.linspace(0, 6, 1201)
    c.path(f.pts(hs, [t.eclipse_light(abs(h - MID) * V, RL, RS, SHARE) for h in hs]), color="accent",
           width=style.CURVE)
