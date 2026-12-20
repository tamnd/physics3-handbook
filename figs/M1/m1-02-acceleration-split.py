"""M1, Chapter 2, fig:acceleration-split.

A car on a bend of radius of curvature 80 m at 20 m/s, speeding up at 1.5 m/s^2. The acceleration has a part
a_par = 1.5 m/s^2 along the velocity and a part a_perp = v^2/rho = 5.0 m/s^2 toward the centre of curvature; its size is
5.22 m/s^2 at 73.3 degrees from the velocity. The arrows of a are drawn to scale (1 m/s^2 is 0.25 units).
"""

import math

import numpy as np

from phb.figlib import HALF, figure

V, AT, RHO = 20.0, 1.5, 80.0
AN = V * V / RHO
A = math.hypot(AT, AN)
ANG = math.degrees(math.atan2(AN, AT))
assert abs(AN - 5.0) < 1e-9 and abs(A - 5.22) < 0.01 and abs(ANG - 73.3) < 0.05
S = 0.25

ALT = ("A car moves on a bend that curves to the left. At the car the velocity points along the road. The "
       "acceleration arrow points forward and toward the inside of the bend; dashed lines split it into a short part "
       "along the velocity and a longer part across it, toward the centre of the bend.")


@figure("m1-02-acceleration-split", size=(HALF + 0.5, 2.4), alt=ALT)
def acceleration_split(c):
    Rd = 4.0
    ctr = np.array([0.0, Rd])
    a = np.radians(np.linspace(-120, -30, 80))
    road = [ctr + Rd * np.array([np.cos(t), np.sin(t)]) for t in a]
    c.curve(road, color="ink", width=0.8)
    p = ctr + Rd * np.array([0.0, -1.0])
    t_hat = np.array([1.0, 0.0])
    n_hat = np.array([0.0, 1.0])
    c.helper(p, ctr)
    c.point(ctr, None, r=1.2)
    c.label((p + ctr) / 2, r"\rho", pos="right")
    c.arrow(p, p + 1.3 * t_hat, color="ink", width=0.9, label=r"\mathbf{v}", pos="below")
    pa = p + S * AT * t_hat
    pn = p + S * AN * n_hat
    tip = p + S * (AT * t_hat + AN * n_hat)
    c.arrow(p, pa, color="muted", width=0.7)
    c.arrow(p, pn, color="muted", width=0.7)
    c.helper(pa, tip)
    c.helper(pn, tip)
    c.label(pa, r"a_\parallel", pos="below right", color="muted")
    c.label(pn, r"a_\perp", pos="left", color="muted")
    c.arrow(p, tip, color="accent", width=1.2, label=r"\mathbf{a}", pos="right")
    c.right_angle(p, pa, pn)
    c.point(p, None)
