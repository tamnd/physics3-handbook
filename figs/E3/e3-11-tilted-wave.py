"""E3, Chapter 11, fig:fop-tilted-wave. A plane wave that leaves a mask at the angle theta.

The mask is the upright line x = 0 at the left, the axis the dashed line y = 0. The wave travels along the unit
vector u = (cos theta, sin theta) with theta = 28 degrees, its direction drawn as a ray from the origin O on the
mask. Its crests are the lines u.p = k lambda (k = 0, 1, 2, 3), at right angles to u and lambda apart along it,
drawn with lambda = 0.62 units: each from the point where it meets the mask, (0, k lambda/sin theta), down to the
right past the ray by 0.85 units. Along the mask the crests are therefore lambda/sin theta apart (2.13 lambda here,
asserted from the drawn points), marked to the left of the mask between the crests k = 1 and 2; the spacing lambda
is marked along the ray, below it (its label further below), between the same two crests. The angle theta is
marked at O between the axis and the ray, and the label f_x = sin theta/lambda stands to the right.
"""

import math

import numpy as np

from _e3_11 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

TH = math.radians(28.0)
LAM = 0.62
U = np.array([math.cos(TH), math.sin(TH)])
N = np.array([math.sin(TH), -math.cos(TH)])       # along the crests, down to the right
EXT = 0.85
KS = range(4)


def crest(k):
    """The ends of the crest k: on the mask, and past the ray."""
    p = np.array([0.0, k * LAM / math.sin(TH)])
    q = k * LAM * U + EXT * N
    return p, q


for _k in KS:
    _p, _q = crest(_k)
    assert abs(float(_p @ U) - _k * LAM) < 1e-12 and abs(float(_q @ U) - _k * LAM) < 1e-12
assert abs(crest(2)[0][1] - crest(1)[0][1] - LAM / math.sin(TH)) < 1e-12
assert round(1 / math.sin(TH), 2) == 2.13

ALT = ("An upright line at the left is the mask, with a dashed horizontal axis leaving it. From a point of the "
       "mask a ray goes up and to the right at the angle theta from the axis: the direction of a plane wave. Four "
       "parallel crest lines cross the ray at right angles, a wavelength lambda apart along the ray, and each runs "
       "back up to the left until it meets the mask. Along the mask the crests are further apart, lambda over sine "
       "theta. A label reads f sub x equals sine theta over lambda.")


@figure("e3-11-tilted-wave", size=(W(0.8), 2.3), alt=ALT)
def tilted(c):
    top = 3 * LAM / math.sin(TH) + 0.35
    c.segment((0.0, -0.95), (0.0, top), color="ink", width=style.CURVE)
    c.text((0.0, top), "mask", pos="above", gap=3)
    c.segment((0.0, 0.0), (3.6, 0.0), color="muted", width=style.CTRL, dash="dashed")
    for k in KS:
        p, q = crest(k)
        c.segment(p, q, color="ink", width=style.VECTOR)
    c.arrow((0.0, 0.0), 3.85 * LAM * U, color="accent", width=style.CURVE)
    c.angle((0.0, 0.0), (1.0, 0.0), U, label=r"\theta", r=10)
    # lambda along the ray, below it, between the crests 1 and 2
    off = 0.42 * N
    ph.dimension(c, 2 * LAM * U + off, LAM * U + off, r"\lambda", ext=False, color="ink")
    # lambda / sin(theta) along the mask, to its left
    y1, y2 = crest(1)[0][1], crest(2)[0][1]
    ph.dimension(c, (-0.22, y1), (-0.22, y2), r"\lambda/\sin\theta", ext=False, color="ink")
    for y in (y1, y2):
        c.segment((-0.3, y), (0.0, y), color="ink", width=style.CONSTR)
    c.label((2.75, 2.05), r"f_x = \sin\theta/\lambda", pos="right")
