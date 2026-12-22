"""A1, Chapter 6, fig:dst-lab-setup. The set-up of lab:dst-phone-parallax: (a) the baseline on the ground, seen from
above with north up, with the phone on its tripod at the two ends A and B, the lines of sight to the tower and on to a
far hill, and the angle that the baseline makes at the tower; (b) the two photos, from A and from B, where the tower
stands at different places against the hill.

A drawing, not to scale: the baseline is drawn half as long as the distance of the tower, the hill only a little
beyond it, and the photos are cartoons. The program checks the direction of the shift of the model of _a1_06: seen
from the west end A the tower stands farther east of the hill (more pixels to the right) than seen from B.
"""

import math

import numpy as np

import _a1_01 as k1
import _a1_06 as k
from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

_, ROWS, _ = k.sample()
assert all(na > nb for *_, na, nb, _ in ROWS)

A, B, T = np.array([-0.6, 0.0]), np.array([0.6, 0.0]), np.array([0.0, 2.2])
HILL_Y = 3.2


def beyond(p, q, y):
    """The point at the height y on the line from p through q."""
    return p + (q - p) * (y - p[1]) / (q[1] - p[1])


ALT = ("A drawing in two parts, not to scale. On the left, a view from above with north up: two points A and B on "
       "the ground a baseline b apart, each with a phone on a tripod facing north. Lines of sight from A and from B "
       "meet at a tower further north and make a small angle there. Beyond the tower, dashed, they reach a far hill "
       "at two different places. On the right, two photos one above the other, from A and from B. Each shows the "
       "outline of the hill with a notch and the tower in front of it; in the photo from A the tower stands further "
       "to the right of the notch than in the photo from B.")


def photo(c, y0, n_shift, x_notch, title, name):
    """A cartoon photo with its bottom at y0: the hill with a notch at x_notch and the tower n_shift to the right."""
    w, h = 2.4, 1.2
    c.path([(0, y0), (w, y0), (w, y0 + h), (0, y0 + h)], color="ink", width=0.6, closed=True)
    sky = y0 + 0.62
    xn = x_notch
    hill = [(0, sky - 0.05), (xn - 0.5, sky + 0.08), (xn - 0.08, sky + 0.02), (xn, sky - 0.08), (xn + 0.08, sky + 0.02),
            (xn + 0.7, sky + 0.12), (w, sky)]
    c.path(hill, color="muted", width=0.8)
    xt = xn + n_shift
    c.path([(xt - 0.04, y0 + 0.2), (xt - 0.025, y0 + 0.95), (xt + 0.025, y0 + 0.95), (xt + 0.04, y0 + 0.2)],
           color="ink", width=0.7, fill="ink")
    c.path([(xt - 0.09, y0 + 0.95), (xt + 0.09, y0 + 0.95)], color="ink", width=0.9)
    c.path([(0, y0 + 0.2), (w, y0 + 0.2)], color="light", width=0.5)
    c.path([(xn, sky - 0.08), (xn, y0 + 0.08)], color="accent", width=0.5, dash="dashed")
    c.path([(xt, y0 + 0.08), (xt, y0 + 0.2)], color="accent", width=0.5, dash="dashed")
    c.path([(xn, y0 + 0.1), (xt, y0 + 0.1)], color="accent", width=0.6, arrow="<->")
    c.label(((xn + xt) / 2, y0 + 0.1), name, pos="above", gap=2)
    c.text((0, y0 + h), title, pos="above right", gap=2)


@figure("a1-06-lab-setup", size=(WIDE, 2.6), panels=2, share=False, ratios=(1, 1.25), alt=ALT)
def lab_setup(a, b):
    # (a) the plan
    for p in (A, B):
        c_ = beyond(p, T, HILL_Y)
        a.path([p, T], color="ink", width=0.6)
        a.path([T, c_], color="muted", width=0.5, dash="dashed")
        a.path([p + (-0.1, -0.1), p, p + (0.1, -0.1)], color="ink", width=0.8)
        a.point(p, r=1.6)
    a.path([(-1.3, HILL_Y - 0.05), (-0.6, HILL_Y + 0.05), (0.2, HILL_Y - 0.02), (1.3, HILL_Y + 0.06)],
           color="muted", width=0.9)
    a.text((1.3, HILL_Y), "far hill", pos="below left", gap=4, halo=True)
    a.path([T + (-0.07, -0.07), T + (0.07, -0.07), T + (0.07, 0.07), T + (-0.07, 0.07)], color="ink", width=0.6,
           fill="ink", closed=True)
    a.text(T, "tower", pos="right", gap=6, halo=True)
    a.angle(T, A, B, r"\varpi", r=18)
    a.label(A, "A", pos="left", gap=4)
    a.label(B, "B", pos="right", gap=4)
    ph.dimension(a, B, A, r"b", offset=0.35)
    a.text((0, -0.55), "tape on the ground", pos="below", gap=4)
    a.path([(-1.25, 1.3), (-1.25, 1.75)], color="ink", width=0.6, arrow="->")
    a.text((-1.25, 1.75), "N", pos="above", gap=2)
    k1.not_to_scale(a, (0.95, 0.75))
    # (b) the two photos
    photo(b, 1.45, 0.55, 0.9, "from A", r"n_\mathrm{A}")
    photo(b, 0.0, 0.33, 1.25, "from B", r"n_\mathrm{B}")
