"""Shared numbers and tools of E4, Chapter 3: fields in matter (the figures of sections 3 and 4, linear dielectrics and
the local field, and the exercise on the cubic lattice).

EPS0                 the constant of constants.yaml (CODATA 2022).
MATTER               the tint of a dielectric, the same grey as the slabs of the other figures of the chapter.
plus(c, p, s)        a plus sign drawn as two strokes of half length s at p (units of the canvas), in the accent: a
                     charge mark that can be smaller than a label of 9 pt.
minus(c, p, s)       a minus sign drawn as one stroke of half length s at p, in ink.
head(c, pts, i, d)   a small arrow head on the polyline pts (n x 2) at its point i, turned along the vector d (its
                     shaft, 2 x size long, is long enough that the coordinates of 0.001 cm keep its direction).
nearest(pts, q)      the index of the point of the polyline pts nearest to q, kept off the two ends.
"""

import math

import numpy as np

from phb.figlib import style, tint

EPS0 = 8.8541878188e-12
MATTER = tint("muted", 0.88)


def plus(c, p, s, color="accent", width=style.VECTOR):
    x, y = p
    c.segment((x - s, y), (x + s, y), color=color, width=width)
    c.segment((x, y - s), (x, y + s), color=color, width=width)


def minus(c, p, s, color="ink", width=style.VECTOR):
    x, y = p
    c.segment((x - s, y), (x + s, y), color=color, width=width)


def head(c, pts, i, d, color="ink", width=style.VECTOR, size=0.03):
    d = np.asarray(d, float)
    n = math.hypot(*d)
    if n == 0:
        return
    v = d / n * size
    c.path([pts[i] - v, pts[i] + v], color=color, width=width, arrow="->")


def nearest(pts, q):
    i = int(np.argmin(np.hypot(pts[:, 0] - q[0], pts[:, 1] - q[1])))
    return min(max(i, 1), len(pts) - 2)
