"""M2, Chapter 5, fig:chn-predict. Three beads on a stretched string between two posts, with three starts:
(a) (1, sqrt 2, 1), (b) (1, 0, -1) and (c) (1, -sqrt 2, 1), the three modes of ex:chn-three. The string is straight
from bead to bead."""

import math

from _m2_05 import post
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Three drawings, a, b and c, each of a string between two posts with three beads on it, equally spaced, and a "
       "dotted line for the straight string. In a, all three beads are pulled up, the middle one furthest. In b, "
       "the left bead is up, the right bead is down by the same amount, and the middle bead is on the line. In c, "
       "the two outer beads are up and the middle bead is down, further than the outer beads are up.")

STARTS = ((1, math.sqrt(2), 1), (1, 0, -1), (1, -math.sqrt(2), 1))


@figure("m2-05-predict", size=(FULL * 0.8, 1.35), panels=3, alt=ALT)
def predict(a, b, c):
    s, h = 0.55, 0.32
    for cv, ys in zip((a, b, c), STARTS):
        cv.view(-0.25, 4 * s + 0.25, -0.75, 0.75)
        cv.path([(0, 0), (4 * s, 0)], color="muted", width=style.CONSTR, dash="dotted")
        pts = [(0, 0)] + [((j + 1) * s, h * y) for j, y in enumerate(ys)] + [(4 * s, 0)]
        cv.path(pts, color="ink", width=0.7)
        for p in pts[1:-1]:
            ph.ball(cv, p, 0.06)
        post(cv, 0, -0.7, 0.3, w=0.12)
        post(cv, 4 * s, -0.7, 0.3, w=0.12)
