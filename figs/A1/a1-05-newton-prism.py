"""A1, Chapter 5, fig:spc-newton-prism. Newton's prism of 1666 (newton1672), seen from above and not to scale. A
narrow beam of sunlight comes through a hole in the shutter, passes through a glass prism with angles of 60 degrees,
and fans out into a band of colours on the far wall. The rays are traced by Snell's law with an exaggerated
dispersion, n = A + B / lambda^2 with n = 1.50 at 700 nm and n = 1.60 at 400 nm (real glass spreads the colours about
ten times less).

The program checks the picture: no ray is reflected inside the prism, and violet ends lower on the wall (it is bent
more) than red.
"""

import math

import numpy as np
from phb.figlib import FULL, figure, style

import _a1_05 as s

NB = 0.1 / (1 / 400 ** 2 - 1 / 700 ** 2)    # nm^2, so that n(400) - n(700) = 0.1
NA = 1.50 - NB / 700 ** 2
WAVES = (400, 450, 490, 530, 570, 610, 650, 700)
A, B, C = np.array([3.0, 1.2]), np.array([2.4, 1.2 - 1.2 * math.sqrt(3) / 2]), \
    np.array([3.6, 1.2 - 1.2 * math.sqrt(3) / 2])
UP = math.radians(20.0)
P_IN = (A + B) / 2                          # where the beam meets the first face
D_IN = np.array([math.cos(UP), math.sin(UP)])
HOLE_X, WALL_X = 0.3, 7.6
HOLE = P_IN - (P_IN[0] - HOLE_X) / D_IN[0] * D_IN


def n_glass(nm: float) -> float:
    return NA + NB / nm ** 2


def outward(p, q, inside):
    """The unit normal of the face pq that points away from the point inside."""
    t = (q - p) / np.linalg.norm(q - p)
    nrm = np.array([-t[1], t[0]])
    return nrm if np.dot(nrm, inside - p) < 0 else -nrm


def refract(d, nrm, eta):
    """Snell's law for the unit direction d at a face with the unit normal nrm against d, eta = n1/n2."""
    ci = -np.dot(nrm, d)
    k = 1 - eta ** 2 * (1 - ci ** 2)
    assert k > 0, "total reflection"
    return eta * d + (eta * ci - math.sqrt(k)) * nrm


def cross(p, d, a, b):
    """The point where the ray p + t d meets the line through a and b."""
    m = np.array([d, a - b]).T
    t, _ = np.linalg.solve(m, a - p)
    return p + t * d


MID = (A + B + C) / 3


def trace(nm: float):
    """The points of the ray of wavelength nm: the entry, the exit and the wall."""
    n = n_glass(nm)
    d1 = refract(D_IN, outward(A, B, MID), 1 / n)
    q = cross(P_IN, d1, A, C)
    d2 = refract(d1, -outward(A, C, MID), n)
    w = q + (WALL_X - q[0]) / d2[0] * d2
    return q, w


RAYS = {nm: trace(nm) for nm in WAVES}
assert RAYS[400][1][1] < RAYS[700][1][1]

ALT = ("A sketch seen from above. A narrow beam of sunlight enters a dark room through a small hole in the shutter on "
       "the left and rises to a triangular glass prism. Inside the prism the beam splits a little, and beyond it the "
       "colours fan out downwards to the far wall on the right, where they make a band from red at the top to violet "
       "at the bottom.")


@figure("a1-05-newton-prism", size=(FULL, 2.0), alt=ALT)
def newton_prism(c):
    # the shutter with its hole, and the sunlight outside
    c.path([(HOLE_X, -1.0), (HOLE_X, HOLE[1] - 0.05)], color="ink", width=2.0)
    c.path([(HOLE_X, HOLE[1] + 0.05), (HOLE_X, 1.4)], color="ink", width=2.0)
    c.text((HOLE_X, 1.4), "shutter", pos="above", gap=2)
    start = HOLE - 0.7 * D_IN
    c.path([start, P_IN], color="series4", width=1.6)
    c.text(start, "sunlight", pos="left", gap=3)
    c.text((HOLE_X, HOLE[1] - 0.05), "hole", pos="below right", gap=2)
    # the prism
    c.polygon([A, B, C], fill="series1!12", color="ink", width=style.VECTOR)
    c.text(C, "prism", pos="right", gap=4)
    # the rays inside and beyond
    for nm in WAVES:
        q, w = RAYS[nm]
        col = s.spectrum_colour(nm)
        c.path([P_IN, q], color=col, width=0.5)
        c.path([q, w], color=col, width=0.7)
    # the wall and the band of colours on it
    lo, hi = RAYS[400][1][1], RAYS[700][1][1]
    c.path([(WALL_X, lo - 0.9), (WALL_X, hi + 0.9)], color="ink", width=1.2)
    for nm in range(400, 700, 5):
        y0, y1 = RAYS[400][1][1] + (nm - 400) / 300 * (hi - lo), RAYS[400][1][1] + (nm + 6 - 400) / 300 * (hi - lo)
        c.polygon([(WALL_X - 0.08, y0), (WALL_X, y0), (WALL_X, min(y1, hi)), (WALL_X - 0.08, min(y1, hi))],
                  fill=s.spectrum_colour(nm), color=None)
    c.text((WALL_X, hi + 0.9), "wall", pos="above", gap=2)
    c.text((WALL_X, hi), "red", pos="right", gap=4)
    c.text((WALL_X, lo), "violet", pos="right", gap=4)
    s.not_to_scale(c, (4.0, -0.9))
