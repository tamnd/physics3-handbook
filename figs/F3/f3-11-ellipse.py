"""F3, Chapter 11, fig:eig-ellipse. The energy bowl of the carts of ex:eig-carts.

U = (k/2)(x1^2 + (x2 - x1)^2 + x2^2) with k = 20 N/m, x in metres, U in joules. In the mode coordinates
q1 = (x1 + x2)/sqrt 2 and q2 = (x1 - x2)/sqrt 2, U = (k/2) q1^2 + (3k/2) q2^2 (asserted at random points). So the
contour U = 1, 2, 3, 4 mJ is an ellipse with semi-axes sqrt(2U/k) along (1, 1) and sqrt(2U/3k) along (1, -1): 1.00 and
0.577 cm at 1 mJ, 2.00 and 1.155 cm at 4 mJ (asserted). (a) The contours over x1 and x2 in centimetres, with the mode
directions (accent). (b) The same contours over q1 and q2, upright.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

K = 20.0


def energy(x1, x2):
    return 0.5 * K * (x1 ** 2 + (x2 - x1) ** 2 + x2 ** 2)


rng = np.random.default_rng(11)
for x1, x2 in rng.normal(0, 0.02, (20, 2)):
    q1, q2 = (x1 + x2) / math.sqrt(2), (x1 - x2) / math.sqrt(2)
    assert abs(energy(x1, x2) - (0.5 * K * q1 ** 2 + 1.5 * K * q2 ** 2)) < 1e-15
LEVELS = (1e-3, 2e-3, 3e-3, 4e-3)
AXES = [(100 * math.sqrt(2 * u / K), 100 * math.sqrt(2 * u / (3 * K))) for u in LEVELS]
assert [round(v, 3) for v in AXES[0]] == [1.0, 0.577] and [round(v, 3) for v in AXES[3]] == [2.0, 1.155]
assert abs(energy(0.01 / math.sqrt(2), 0.01 / math.sqrt(2)) - 1e-3) < 1e-15

ALT = ("Two panels at one scale. (a) Four nested ellipses, the contours of the energy at 1, 2, 3 and 4 millijoules "
       "over the shifts x1 and x2 in centimetres. They are tilted by 45 degrees: long along the accent line through "
       "1, 1 and short along the accent line through 1, minus 1. (b) The same four ellipses over the mode "
       "coordinates q1 and q2, now upright, long along q1 and short along q2.")


def plane(c, xl, yl):
    r = 2.4
    c.path([(-r, 0), (r, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0, -r), (0, r)], color="ink", width=style.AXIS, arrow="->")
    c.label((r, 0), xl, pos="above", gap=3)
    c.label((0, r), yl, pos="left", gap=3)
    for t in (-2, -1, 1, 2):
        c.tick((t, 0), (0, 1))
        c.tick((0, t), (1, 0))
    c.label((2, 0), "2", pos="below right", gap=3, tick=True)
    c.label((0, 2), "2", pos="left", gap=3, tick=True)


@figure("f3-11-ellipse", size=(FULL, 2.6), panels=2, alt=ALT)
def ellipse(a, b):
    plane(a, "x_1", "x_2")
    a.arrow((-1.6, -1.6), (1.6, 1.6), color="accent", width=style.VECTOR, label="(1, 1)", pos="above right")
    a.arrow((-1.2, 1.2), (1.2, -1.2), color="accent", width=style.VECTOR, label="(1, -1)", pos="right")
    for s, t in AXES:
        ph.ellipse(a, (0, 0), s, t, angle=45, color="ink", width=style.VECTOR)
    a.caption = "over the shifts (cm)"

    plane(b, "q_1", "q_2")
    for s, t in AXES:
        ph.ellipse(b, (0, 0), s, t, angle=0, color="ink", width=style.VECTOR)
    b.caption = "over the mode coordinates (cm)"
