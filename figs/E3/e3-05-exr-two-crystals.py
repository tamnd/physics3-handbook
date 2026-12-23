"""E3, Chapter 5, fig:pol-exr-two-crystals (an exercise). Two equal plates of calcite over a dot, seen from above, the
upper one turned by beta = 0, 45 and 90 degrees about its centre against the lower one. The plates are rectangles
(2.2 by 1.5), not squares, so that a turn of 90 degrees shows; the upper one sits a little off the lower one
(0.12, 0.1) so that both outlines show when beta = 0. The lower plate is grey, the upper one an accent outline over
it, see-through. The arrow on each plate is the direction in which that plate shifts the e image (the trace of its
principal plane, the lower one along x); the dashed lines from the dot carry the two directions and the arc
between them marks beta. The images of the dot are the answer of the exercise and are not drawn.
"""

import numpy as np

from _e3_05 import W, unit
from phb.figlib import figure, style

BETAS = (0.0, 45.0, 90.0)
WR, HR = 2.2, 1.5
OFF = np.array([0.12, 0.1])
assert abs(WR - HR) > 0.5


def rot(p, deg):
    u, v = unit(deg), unit(deg + 90)
    p = np.asarray(p, float)
    return p[..., 0:1] * u + p[..., 1:2] * v


def rect(centre, deg):
    corners = np.array([(-WR / 2, -HR / 2), (WR / 2, -HR / 2), (WR / 2, HR / 2), (-WR / 2, HR / 2)])
    return np.asarray(centre, float) + rot(corners, deg)


assert np.allclose(rot((1.0, 0.0), 90.0), (0.0, 1.0))

ALT = ("Three panels, each showing two equal rectangular plates of calcite over a dot, from above, with see-through "
       "outlines. The lower plate has an arrow along its long side; the upper plate has its own arrow, the direction "
       "in which it shifts the e image. (a) Beta zero: the plates lie almost on top of each other and the arrows are "
       "parallel. (b) The upper plate is turned by 45 degrees, the angle beta between the two directions. (c) The "
       "upper plate is turned by 90 degrees. The images of the dot are not shown.")


@figure("e3-05-exr-two-crystals", size=(W(1.0), 2.0), panels=3, alt=ALT)
def exr_two_crystals(a, b, c3):
    for c, beta in zip((a, b, c3), BETAS, strict=True):
        o = np.zeros(2)
        c.polygon(rect(o, 0.0), color="ink", width=style.VECTOR, fill="muted!14")
        c.polygon(rect(OFF, beta), color="accent", width=style.VECTOR, fill="accent!8", opacity=0.6)
        # the directions of the shifts from the dot, and beta between them
        c.segment(o, 0.85 * unit(0), color="muted", width=style.CONSTR, dash="dashed")
        if beta:
            c.segment(o, 0.85 * unit(beta), color="muted", width=style.CONSTR, dash="dashed")
            c.arc(o, 0.42, 0.0, beta, color="ink", width=style.CTRL)
            c.label(0.42 * unit(beta / 2), r"\beta", pos=beta / 2, gap=2.5)
        c.point(o, r=2.6, color="ink")
        # the arrows of the e shifts
        c.arrow((0.1, -0.35), (0.62, -0.35), color="ink", width=style.CURVE)
        p, q = OFF + rot((-0.95, 0.45), beta), OFF + rot((-0.25, 0.45), beta)
        c.arrow(p, q, color="accent", width=style.CURVE)
        c.caption = r"$\beta = 0$" if beta == 0 else rf"$\beta = {beta:.0f}^\circ$"
    a.text(rect(OFF, 0.0)[2] + (-0.3, 0.0), "upper plate", pos="above", color="accent", gap=3.0)
    a.text(rect(o, 0.0)[0] + (0.3, 0.0), "lower plate", pos="below", gap=3.0)
