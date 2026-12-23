"""B1, Chapter 5, fig:bik-predict, the Predict box. Left: a bicycle and its rider from behind, at rest and leaning by
5 degrees. Right: a rider from above on a straight road before a bend to the left. Not to scale."""

import math

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_05 import rear, rot, top

ALT = ("Two frames. a: a bicycle and its rider seen from behind on a hatched ground, leaning a little to the left; "
       "the angle between the bicycle and a dashed vertical line is marked 5 degrees. b: a road seen from above, "
       "going straight up the page and then bending to the left, with a dashed line along its middle and a bicycle "
       "on the straight part going up.")


def road(rc: float, k: int = 60):
    """The middle of the road: straight up to y = 2, then a quarter circle of radius 2 to the left."""
    pts = [(0.0, -0.4), (0.0, 2.0)]
    for i in range(1, k + 1):
        a = math.radians(90 * i / k)
        pts.append((-2.0 + 2.0 * math.cos(a), 2.0 + 2.0 * math.sin(a)))
    return np.array(pts)


@figure("b1-05-predict", size=(4.5, 2.4), panels=2, alt=ALT)
def predict(a, b):
    a.caption = "at rest"
    ph.ground(a, -1.1, 1.1, 0.0)
    rear(a, (0, 0), 5.0, s=2.0, cm=False)
    a.helper((0, 0), (0, 3.5))
    a.angle((0, 0), (0, 1), rot((0, 1), 5.0), label=r"5^\circ", r=110)
    a.view(-1.25, 1.25, -0.4, 3.7)

    b.caption = "before a bend"
    mid = road(2.0)
    for s in (-0.7, 0.7):
        edge = []
        for i in range(len(mid)):
            j = min(i + 1, len(mid) - 1)
            i0 = j - 1
            t = mid[j] - mid[i0]
            t = t / np.linalg.norm(t)
            edge.append(mid[i] + s * np.array([t[1], -t[0]]))
        b.path(edge, color="ink", width=1.0)
    b.path(mid, color="muted", width=0.6, dash="dashed")
    top(b, (0.0, 0.0), 0.0, 0.0, s=0.8)
    b.view(-2.3, 1.0, -0.5, 4.1)
