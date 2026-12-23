"""F4, Chapter 5, fig:lpl-exr-overshoot. The overshoot of the step against R.

L = 100 mH, C = 1.0 uF. For R < R_c = 632.46 ohm the overshoot is 100 exp(-pi alpha/omega_d) percent, alpha = R/2L,
omega_d = sqrt(omega_0^2 - alpha^2); it is zero from R_c on. Dots: 35.09 % at 200 ohm and 10 % at 373.88 ohm
(asserted, with the Q = 0.84580 of the solution).
"""

import math

import numpy as np
from _f4_05 import C, L, W0

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

RC = 2 * math.sqrt(L / C)


def over(r):
    a = r / (2 * L)
    return 100 * math.exp(-math.pi * a / math.sqrt(W0 * W0 - a * a)) if r < RC else 0.0


R = np.linspace(0, 700, 701)
OV = np.array([over(r) for r in R])
z = math.log(10) / math.pi
Q10 = math.sqrt(1 + z * z) / (2 * z)
R10 = W0 * L / Q10
assert round(Q10, 5) == 0.8458 and round(R10, 2) == 373.88
assert round(over(200), 2) == 35.09 and abs(over(R10) - 10) < 1e-9

ALT = ("A graph of the overshoot in percent against the resistance from 0 to 700 ohm. A coloured curve falls from "
       "100 percent at 0 ohm, steeply at first, and reaches zero at about 632 ohm, where a tick is marked R c. Two "
       "dots on it mark 35 percent at 200 ohm and 10 percent at about 374 ohm.")


@figure("f4-05-exr-overshoot", size=(WIDE, 1.8), alt=ALT)
def exr_overshoot(c):
    f = ph.Frame(c, (0, 700), (0, 110), box=(0, 0, 3.2, 1.55))
    f.axes("R\\;(\\Omega)", "\\text{overshoot}", "", "\\%", xticks=[0, 200, 400, RC], yticks=[0, 50, 100],
           xticklabels=["0", "200", "400", "R_\\mathrm{c}"], grid=False)
    f.curve((R, OV), color="accent", width=style.CURVE)
    f.point(200, over(200), r=1.8)
    f.point(R10, 10, r=1.8)
    c.label(f(200, over(200)), "35.1\\,\\%", pos="right", size="small", gap=4)
    c.label(f(R10, 10), "10\\,\\%", pos="above right", size="small", gap=3)
