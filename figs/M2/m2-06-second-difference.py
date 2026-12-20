"""M2, Chapter 6, fig:weq-second-difference. The second difference of three neighbouring beads measures the bending.

(a) Three beads at x - a, x and x + a on the curve y = 1 - 0.3 x^2 (a curve that bends down). The chord of the two
outer beads passes below the middle bead by -(a^2/2) y'' = 0.3 a^2, which is half of y_{j+1} - 2 y_j + y_{j-1}
with the sign changed; the net pull on the middle bead is down, toward the chord. (b) On a straight piece the middle
bead lies on the chord and the pulls of its two neighbours cancel; on a piece that bends up the bead lies below the
chord and the net pull is up.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("(a) A curve that bends down with three beads on it, a distance a apart. A dashed chord joins the two outer "
       "beads and passes below the middle bead; a brace marks the gap between the middle bead and the midpoint of "
       "the chord. (b) Two short pieces of string with three beads each. On the straight piece the middle bead lies "
       "on the line of its neighbours and the net force on it is zero. On the piece that bends up the middle bead "
       "lies below its neighbours and the net force on it points up.")

A = 1.2


def y(x):
    return 1 - 0.3 * x ** 2


@figure("m2-06-second-difference", size=(FULL, 2.0), panels=2, ratios=(1.2, 1.0), share=False, alt=ALT)
def second_difference(a, b):
    xs = np.linspace(-2.0, 2.0, 200)
    a.path([(x, y(x)) for x in xs], color="ink", width=1.2)
    pts = [(-A, y(-A)), (0, y(0)), (A, y(A))]
    a.segment(pts[0], pts[2], color="muted", width=style.CTRL, dash="dashed")
    for p, name, pos in zip(pts, ("y_{j-1}", "y_j", "y_{j+1}"), ("above left", "above", "above right")):
        a.point(p, r=2.4, color="ink")
        a.label(p, name, pos=pos, gap=3)
    mid = (0, (y(-A) + y(A)) / 2)
    a.point(mid, r=1.8, color="accent", hollow=True)
    a.brace((0.1, y(0) - 0.04), (0.1, mid[1] + 0.02), "", color="accent", amplitude=4)
    a.text((0.25, (mid[1] + y(0)) / 2), "gap", pos="right", color="accent")
    for x0 in (-A, A):
        a.segment((x0, y(x0)), (x0, -0.55), color="muted", width=style.CONSTR, dash="dotted")
    base = -0.55
    for x0, x1 in ((-A, 0), (0, A)):
        a.arrow((x0, base), (x1, base), color="muted", both=True)
        a.label(((x0 + x1) / 2, base), "a", pos="below")
    a.view(-2.1, 2.1, -0.95, 1.4)
    a.caption = "the bead above the chord"

    for x0, curv, word in ((0.0, 0.0, "net force 0"), (2.6, 0.35, "net force up")):
        q = [(x0 - 0.9, 0.5 + curv), (x0, 0.5 - 0.0), (x0 + 0.9, 0.5 + curv)]
        xs = np.linspace(-1.1, 1.1, 60)
        b.path([(x0 + x, 0.5 + curv * (x / 0.9) ** 2) for x in xs], color="ink", width=1.2)
        for p in q:
            b.point(p, r=2.4, color="ink")
        for p in (q[0], q[2]):
            d = np.subtract(p, q[1])
            d = 0.7 * d / np.hypot(*d)
            ph.force(b, q[1], tuple(d), color="muted")
        if curv:
            ph.force(b, q[1], (0, 0.5), color="accent", width=1.3)
        b.text((x0, -0.05), word, pos="below")
    b.view(-1.3, 3.9, -0.45, 1.25)
    b.caption = "the pulls of the neighbours"
