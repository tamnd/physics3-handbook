"""M3, Chapter 3, fig:act-exr-dido. Fences of the same length l along a straight shore (exr:act-dido): arcs of a
circle with the half angles 60, 90 and 120 degrees, of radius l/(2 theta), with the semicircle in ink; and the best
rectangle of three sides, l/4 by l/2 (dashed). The shore is hatched on the side of the sea."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ELL = 1.0
ARCS = (math.pi / 3, math.pi / 2, 2 * math.pi / 3)


def arc(theta, n=120):
    """The points of an arc of length ELL and half angle theta, with its ends on the shore y = 0."""
    r = ELL / (2 * theta)
    phi = np.linspace(math.pi / 2 - theta, math.pi / 2 + theta, n)
    return np.stack([r * np.cos(phi), r * np.sin(phi) - r * math.cos(theta)], axis=1)


assert all(abs(float(np.sum(np.hypot(*np.diff(arc(t, 4000), axis=0).T))) - ELL) < 1e-5 for t in ARCS)
ALT = ("A straight shore runs across the picture, hatched below on the side of the sea. Above it stand three "
       "fences of the same length, each an arc of a circle with its ends on the shore: a wide flat arc, a "
       "semicircle drawn in black, and a narrower arc that bulges out beyond its ends. A dashed rectangle with "
       "three sides, twice as wide as high, stands among them.")


@figure("m3-03-exr-dido", size=(0.6 * FULL, 2.2), alt=ALT)
def dido(c):
    c.view(-0.5, 0.62, -0.08, 0.42)
    ph.ground(c, -0.48, 0.60, depth=0.03, gap=0.04)
    for t in ARCS:
        p = arc(t)
        c.path(p, color="ink" if abs(t - math.pi / 2) < 1e-9 else "muted",
               width=style.VECTOR if abs(t - math.pi / 2) < 1e-9 else style.CTRL)
    w, h = ELL / 2, ELL / 4
    c.path([(-w / 2, 0), (-w / 2, h), (w / 2, h), (w / 2, 0)], color="ink", width=style.CTRL, dash="dashed")
    c.text((0.60, 0.0), "shore", pos="above left", gap=3)
