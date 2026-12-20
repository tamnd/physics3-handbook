"""M2, Chapter 2, fig:dmp-phase-plane. The phase plane of weak and of strong damping.

The axes are x/x0 and v/(omega0 x0). (a) Weak damping, gamma = 0.3 omega0, from rest at x0: the point turns
clockwise round the origin on a spiral that closes in. (b) Strong damping, gamma = 4 omega0, from eight starts on
the unit circle: each path first runs quickly toward the dashed line v = s+ x, with the slow root
s+ = (-2 + sqrt 3) omega0 = -0.268 omega0, and then creeps along it into the origin.
"""

import math

import numpy as np
from _m2_02 import rk4

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SP = -2 + math.sqrt(3)
assert round(SP, 3) == -0.268

ALT = ("Two square graphs with displacement across and velocity up. In the first, a curve starts at the right on "
       "the axis and spirals clockwise into the origin, five turns or so. In the second, eight curves start on a "
       "circle; each runs quickly toward a dashed straight line through the origin with a small downward slope, "
       "and then slides slowly along it into the origin.")


def frame(c):
    f = ph.Frame(c, (-1.15, 1.15), (-1.15, 1.15))
    f.axes(r"x/x_0", r"v/\omega_0 x_0", xticks=[-1, 1], yticks=[-1, 1], xat=0, yat=0, grid=False, over=0.15)
    return f


@figure("m2-02-phase-plane", size=(FULL, 2.6), panels=2, share=True, alt=ALT)
def phase_plane(a, b):
    f = frame(a)
    _, x, v = rk4(1.0, 0.3, 1.0, 0.0, 30.0, 6000)
    f.curve((x, v), color="accent")
    k = 400
    a.arrow(f(x[k], v[k]), f(x[k + 8], v[k + 8]), color="accent", width=style.VECTOR)
    a.caption = r"$\gamma = 0.3\,\omega_0$"
    g = frame(b)
    g.curve(lambda s: SP * s, -1.15, 1.15, color="muted", width=style.CTRL, dash="dashed")
    for k in range(8):
        th = math.pi / 8 + k * math.pi / 4
        _, x, v = rk4(1.0, 4.0, math.cos(th), math.sin(th), 12.0, 3000)
        keep = (np.abs(x) <= 1.15) & (np.abs(v) <= 1.15)
        g.curve((x[keep], v[keep]), color="accent", width=style.VECTOR)
        b.point(g(x[0], v[0]), color="accent", r=1.6)
    b.label(g(-0.52, -0.52 * SP + 0.05), r"v = s_+ x", pos="above", color="mutedtext")
    b.caption = r"$\gamma = 4\,\omega_0$"
