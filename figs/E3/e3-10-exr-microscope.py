"""E3, Chapter 10, fig:dif-exr-microscope. An oil-immersion objective over a point of an object: the sketch of
exr:dif-microscope.

Seen from the side, not to scale (drawing units). The slide (y from -0.3 to 0) carries the object, a point at the
origin on its top face. A thin cover glass (y from 0.04 to 0.16) lies over it, and a drop of oil fills the space
between the cover glass and the flat lower face of the front lens of the objective, at y = 0.65. The front lens is a
half disc of radius 0.9 on that face, held in the tapered housing of the objective. The oil has nearly the index of
the glass, so the rays from the point run straight up to the lens: the cone from the point to the edges of the face
used, x = -0.85 to 0.85, has the half-angle alpha = atan(0.85 / 0.65) = 52.6 degrees against the dashed axis (drawn
smaller than the 67 degrees of an objective of numerical aperture 1.4). Arrows on the edge rays point toward the lens;
two light arrows beside them point back down, for the same cone run backwards, converging onto the object plane.
"""

import math

import numpy as np

from _e3_10b import W, ray
from phb.figlib import figure, style

Y_CG0, Y_CG1 = 0.04, 0.16   # the cover glass
Y_LENS, R_LENS = 0.65, 0.9  # the flat face of the front lens, the radius of the half disc
X_EDGE = 0.85               # the edge of the cone at the lens
ALPHA = math.degrees(math.atan2(X_EDGE, Y_LENS))
assert round(ALPHA, 1) == 52.6
OIL = "#F1E4B8"
GLASS = "#E2ECF3"

ALT = ("A side view, not to scale. A point of an object lies on a microscope slide under a thin cover glass. Above "
       "the cover glass a drop of oil fills the space up to the flat lower face of the front lens of the objective, "
       "a half disc held in a tapered housing. A shaded cone of rays spreads from the point up to the lens, with "
       "arrows toward the lens, and its half-angle alpha is marked at the point against a dashed vertical axis. "
       "Two light arrows beside the edge rays point back down to the point.")


@figure("e3-10-exr-microscope", size=(W(0.75), 2.2), alt=ALT)
def exr_microscope(c):
    c.region([(-2.0, -0.3), (2.0, -0.3), (2.0, 0.0), (-2.0, 0.0)], color="muted", k=0.8, edge="ink",
             width=style.CTRL)
    c.polygon([(-1.45, Y_CG0), (1.45, Y_CG0), (1.45, Y_CG1), (-1.45, Y_CG1)], fill=GLASS, color="ink",
              width=style.CTRL)
    ys = np.linspace(Y_CG1, Y_LENS, 25)
    side = 1.12 - 0.17 * ((ys - Y_CG1) / (Y_LENS - Y_CG1)) ** 0.6       # the edge of the drop
    drop = [(-x, y) for x, y in zip(side, ys)] + [(x, y) for x, y in zip(side[::-1], ys[::-1])]
    c.polygon(drop, fill=OIL, color="ink", width=style.CONSTR)
    tip = np.array([0.0, 0.0])
    ends = [np.array([-X_EDGE, Y_LENS]), np.array([X_EDGE, Y_LENS])]
    c.polygon([tuple(tip), tuple(ends[0]), tuple(ends[1])], fill="accent!15", color=None)
    for e in ends:
        ray(c, tip, e, color="accent", width=style.CURVE, at=0.55)
        d = (e - tip) / np.linalg.norm(e - tip)
        n = np.array([d[1], -d[0]]) * np.sign(e[0])                        # outward, away from the axis
        p, q = tip + 0.92 * (e - tip) + 0.13 * n, tip + 0.5 * (e - tip) + 0.13 * n
        c.arrow(tuple(p), tuple(q), color="ink", width=style.CONSTR)
    a = np.linspace(math.pi, 0.0, 61)
    lens = [(R_LENS * math.cos(t), Y_LENS + R_LENS * math.sin(t)) for t in a]
    c.polygon(lens, fill=GLASS, color="ink", width=style.CTRL)
    for s in (-1, 1):
        c.region([(s * 1.22, Y_LENS - 0.05), (s * 0.94, Y_LENS - 0.05), (s * 1.22, 2.05), (s * 1.55, 2.05)],
                 color="muted", k=0.55, edge="ink", width=style.CTRL)
    c.segment((0.0, -0.12), (0.0, 1.9), color="ink", width=style.CONSTR, dash="dashed")
    c.arc(tuple(tip), 0.38, 90.0 - ALPHA, 90.0, color="ink", width=style.CTRL)
    m = 0.4 * np.array([math.cos(math.radians(90 - ALPHA / 2)), math.sin(math.radians(90 - ALPHA / 2))])
    c.label(tuple(m), r"\alpha", pos="above right", gap=1)
    c.point(tuple(tip), color="accent", r=1.8)
    c.text((0.0, -0.05), "object", pos="below", gap=1)
    c.text((1.45, 0.5 * (Y_CG0 + Y_CG1)), "cover glass", pos="right", gap=3)
    c.text((1.0, 0.42), "oil", pos="right", gap=4)
    c.text((1.45, 1.6), "objective", pos="right", gap=3)
