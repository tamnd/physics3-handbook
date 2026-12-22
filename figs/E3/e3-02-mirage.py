"""E3, Chapter 2, fig:rfr-mirage. A mirage over a hot road. The ray from the sky is drawn as a parabola, the path of
a ray in an index that grows linearly with the height (eq:rfr-graded for small angles); it grazes the road and rises
to the eye. Drawn back from the eye along its last direction (dashed), it seems to come from below the horizon. The
angles are drawn about 50 times larger than they are.
"""

import numpy as np

from _e3_02 import W, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

EYE = np.array([9.6, 1.0])
X0, Y0 = 5.0, 0.06
K = (EYE[1] - Y0) / (EYE[0] - X0) ** 2


def path(x):
    return Y0 + K * (x - X0) ** 2


SLOPE = 2 * K * (EYE[0] - X0)
XI = EYE[0] - (EYE[1] + 0.45) / SLOPE
assert path(0.0) > EYE[1]

ALT = ("A long straight road with a person on the right. The air close to the road is hot, drawn as shaded layers "
       "that fade upward into cool air. A ray from the sky at the left comes down at a small angle, curves near the "
       "road without touching it, and rises to the eye of the person. A dashed line continues the last part of the "
       "ray straight back from the eye, below the level of the road, where the eye sees an image of the sky, like "
       "a pool of water on the road.")


@figure("e3-02-mirage", size=(W(1.0), 1.6), alt=ALT)
def mirage(c):
    c.view(-0.8, 10.6, -0.7, 1.75)
    for i, k in enumerate((0.7, 0.8, 0.88, 0.94)):
        h = 0.08 * (i + 1)
        c.region([(-0.5, 0.0), (10.3, 0.0), (10.3, h), (-0.5, h)], color="accent", k=k)
    ph.ground(c, -0.5, 10.3, 0.0)
    xs = np.linspace(-0.3, EYE[0], 200)
    pts = np.stack([xs, path(xs)], 1)
    c.path(pts, color="accent", width=style.CURVE)
    c.arrow(pts[40], pts[46], color="accent", width=style.CURVE)
    c.arrow(pts[150], pts[156], color="accent", width=style.CURVE)
    c.segment(EYE, (XI, -0.45), color="muted", width=style.CTRL, dash="dashed")
    ph.person(c, (EYE[0] + 0.15, 0.0), h=1.15)
    c.text((-0.3, path(-0.3)), "from the sky", pos="above right")
    c.text((XI, -0.45), "image of the sky", pos="left")
    c.text((0.0, 0.02), "hot air", pos="above right")
    c.text((2.0, 1.3), "cool air", pos="above")
    c.text((1.0, -0.22), "hot road", pos="below right")
