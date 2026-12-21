"""F3, Chapter 5, fig:grd-surface. The surface z = h(x, y) of the round hill, with its contour lines on it and on the
floor below.

The hill of _f3_05.hill (h0 = 120 m, w = 400 m), in drawing units of 100 m, with the height drawn S = 3 times as
large as the lengths on the ground so that the shape shows. The cells of a polar grid out to r = 560 m are drawn from
back to front, each filled with white (the painter's method), and the rings h = 20, 40, ..., 100 m, which are edges of
the grid at r = w sqrt(ln(h0/h)), are drawn on the surface in the accent. On a floor well below, the same rings are
drawn as dashed circles: the contour map of fig:grd-contour-maps a. Equal steps of h give rings that are closest
together about halfway up, where the surface is steepest.
"""

import math

import numpy as np
from _f3_05 import H0, W, hill

from phb.figlib import FULL, figure, style

U = 100.0                                  # m per unit of the drawing
S = 3.0                                    # the height is drawn S times as large
LEVELS = [20, 40, 60, 80, 100]
RING = {lev: W * math.sqrt(math.log(H0 / lev)) for lev in LEVELS}      # m
RMAX = 560.0
FLOOR = -3.7
RS = sorted(set(np.round(np.r_[np.linspace(0.0, RMAX, 12), list(RING.values())], 6)))
TS = np.linspace(0, 2 * math.pi, 33)
RINGS = {round(r, 6) for r in RING.values()}
assert all(abs(hill(r, 0) - lev) < 1e-9 for lev, r in RING.items())
# the rings are closest together about halfway up (h0/2 = 60 m): the gap between 60 and 80 m is the smallest
gaps = [RING[a] - RING[b] for a, b in zip(LEVELS[:-1], LEVELS[1:], strict=True)]
assert min(gaps) == RING[60] - RING[80]


def P(r, t, z=None):
    """The point of the drawing over (r cos t, r sin t), on the surface or at the height z (units of the drawing)."""
    zz = S * hill(r, 0) / U if z is None else z
    return np.array([r / U * math.cos(t), r / U * math.sin(t), zz])


ALT = ("A round hill drawn in space as a smooth white surface with a grid on it, seen from the side and a little "
       "above, with its height drawn three times as large. Five coloured rings on the surface mark the "
       "heights of 20, 40, 60, 80 and 100 metres. They are far apart near the flat foot and near the round top, and closest together "
       "about halfway up, where the surface is steepest. Below the hill, on a flat floor, the same five rings are "
       "drawn as dashed circles, the contour map of the hill.")


@figure("f3-05-surface", size=(FULL, 3.3), view=(-62.0, 18.0), alt=ALT)
def surface_fig(c):
    # the floor and its contour map
    c.path([P(RMAX + 40, t, FLOOR) for t in TS], color="muted", width=style.CONSTR, closed=True)
    for lev in LEVELS:
        c.path([P(RING[lev], t, FLOOR) for t in TS], color="muted", width=style.CTRL, dash="dashed", closed=True)
    c.point(P(0, 0, FLOOR), color="ink", r=1.6)
    for lev, t in ((20, -0.25), (100, -0.25)):
        c.label(P(RING[lev], t, FLOOR), rf"{lev}\,\mathrm{{m}}", pos="center", size="footnotesize", halo=True)
    # the surface, from back to front, with the rings in the accent
    cells = []
    for r0, r1 in zip(RS[:-1], RS[1:], strict=True):
        for t0, t1 in zip(TS[:-1], TS[1:], strict=True):
            cells.append((r0, r1, [P(r0, t0), P(r1, t0), P(r1, t1), P(r0, t1)]))
    cam = c.camera
    for r0, r1, q in sorted(cells, key=lambda it: float(np.mean([cam.depth(p) for p in it[2]]))):
        c.path(q, color="ink", width=0.3, closed=True, fill="white")
        if round(r0, 6) in RINGS:
            c.path([q[0], q[3]], color="accent", width=style.VECTOR)
        if round(r1, 6) in RINGS:
            c.path([q[1], q[2]], color="accent", width=style.VECTOR)
    c.label(P(0, 0), r"z = h(x, y)", pos="above", gap=5)
    c.text(P(RMAX + 40, -math.pi / 2 + 0.35, FLOOR), "the contour map", pos="below right", size="footnotesize")
