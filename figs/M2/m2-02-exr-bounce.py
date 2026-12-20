"""M2, Chapter 2, fig:dmp-exr-bounce. The bounce test of a car, recorded (exr:dmp-bounce).

The body is pushed down by x0 and let go. The motion is the exact weak-damping solution of Section 2.2 with the
first overshoot 0.25 x0 and T_d = 0.90 s, so b/b_c = 0.404, omega0 = 7.63 rad/s and gamma = 6.16 1/s.
"""

import math

import numpy as np
from _m2_02 import from_rest

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

OVER, TD = 0.25, 0.90
_l = -math.log(OVER) / math.pi
RATIO = _l / math.sqrt(1 + _l * _l)
WD = 2 * math.pi / TD
W0 = WD / math.sqrt(1 - RATIO * RATIO)
GAM = 2 * RATIO * W0
assert round(RATIO, 3) == 0.404 and round(W0, 2) == 7.63 and round(GAM, 2) == 6.16
assert abs(from_rest(np.array([TD / 2]), W0, GAM)[0] + OVER) < 1e-12

ALT = ("A graph of the displacement of a car body against time from 0 to 2 seconds, in units of the first push x "
       "zero. The curve starts at 1, crosses zero, dips to minus 0.25 at 0.45 seconds, comes back to a small "
       "positive bump near 0.9 seconds and settles. A dotted line marks minus 0.25.")


@figure("m2-02-exr-bounce", size=(FULL, 2.2), alt=ALT)
def exr_bounce(c):
    f = ph.Frame(c, (0, 2.0), (-0.5, 1.05), box=(0, -0.7, 8.0, 1.47))
    f.axes("t", r"x/x_0", "s", "", xticks=[0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0],
           yticks=[-0.5, -0.25, 0, 0.25, 0.5, 0.75, 1], xat=0, over=0.2)
    t = np.linspace(0, 2.0, 800)
    f.curve((t, from_rest(t, W0, GAM)), color="accent")
    c.segment(f(0, -OVER), f(TD / 2, -OVER), color="muted", width=style.CONSTR, dash="dotted")
