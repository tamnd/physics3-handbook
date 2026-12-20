"""M1, Chapter 10, fig:exr-crate-slope and exr:crate-tip-or-slide. A crate 0.60 m wide and 1.20 m high on a ramp at
the angle alpha (drawn at 20 degrees), with its weight at its centre, the normal force of the ramp at the point of
the base right below the centre (so that the three forces meet), and the friction of the ramp up the slope. The
answers: it tips at arctan(0.30/0.60) = 26.6 degrees; with mu_s = 0.40 it slides first, at 21.8 degrees; with
mu_s = 0.60 it tips first."""

import math

from _m1_10 import FRICTION, NORMAL, WEIGHT, add, cg_mark, dim, force, mul, polar, rot
from _m1_04 import block_on, wedge

from phb.figlib import FULL, figure

B, H, A = 0.60, 1.20, 20.0
TIP = math.degrees(math.atan(B / H))
assert round(TIP, 1) == 26.6 and round(math.degrees(math.atan(0.40)), 1) == 21.8
assert round(math.degrees(math.atan(0.60)), 1) == 31.0 and math.atan(0.40) < math.atan(B / H) < math.atan(0.60)
S = 1.4     # units of the drawing for each metre
K = 0.5     # units of the drawing for the weight

ALT = ("A ramp rises to the right at the angle alpha. A tall crate stands square on it, 0.60 metres wide and 1.20 "
       "metres high. From its centre the weight points straight down. The normal force of the ramp points out of the "
       "slope from a point of the base, and the friction of the ramp points up the slope along the base.")


@figure("m1-10-exr-crate-slope", size=(FULL, 2.3), alt=ALT)
def crate(c):
    wedge(c, (0, 0), 4.2, A)
    c.angle((0, 0), (1, 0), polar(1, A), label="\\alpha", r=26)
    u, n = polar(1, A), polar(1, A + 90)
    base = mul(2.4, u)
    g = block_on(c, base, B * S, H * S, A)
    cg_mark(c, g, r=0.06)
    a = math.radians(A)
    force(c, g, (0, -K), "mg", color=WEIGHT, pos="right")
    # the normal force acts where the vertical through G meets the base, (h/2) tan(alpha) down the slope from the
    # middle of the base: then its torque about G cancels the torque of the friction, and the three forces meet
    p = add(base, mul(-H * S / 2 * math.tan(a), u))
    assert abs(add(g, mul(-1, p))[0]) < 1e-9 and abs(H * S / 2 * math.tan(a)) < B * S / 2
    force(c, p, mul(K * math.cos(a), n), "F_N", color=NORMAL, pos="left")
    force(c, add(p, mul(0.04, n)), mul(K * math.sin(a), u), "F_{f,s}", color=FRICTION, pos="below right")
    corner = add(base, mul(-B * S / 2, u))
    dim(c, corner, add(corner, mul(B * S, u)), "0.60\\,\\mathrm{m}", off=mul(-0.3, n), pos="below right")
    left = add(corner, mul(-0.05, u))
    dim(c, left, add(left, mul(H * S, n)), "1.20\\,\\mathrm{m}", off=mul(-0.3, u), pos="left")
    assert abs(rot(u, 90)[0] - n[0]) < 1e-12
