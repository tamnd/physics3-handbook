"""E1, Chapter 4, fig:pot-point-surface. The potential V = kq/r of a positive point charge as a surface over the plane.

In units with kq = 1 the height of the surface is V = 1/r, from r = 2 (V = 0.5) in to r = 0.4, where it is cut flat
at V = 2.5. The cells of a polar grid are drawn from back to front, each filled with white, so the near parts cover
the far parts. The rings of V = 0.75, 1, 1.25, ..., 2.25, in equal steps, are edges of the grid, drawn in the accent on the
surface, and as dashed circles of radius 1/V on a floor well below it: the contour map. Equal steps of V give rings that
crowd together near the charge, where the surface is steep.
"""

import math

import numpy as np
from _e1_04 import surface

from phb.figlib import FULL, figure, style

S = 0.75                    # the height of the drawing for V = 1
LEVELS = [0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25]       # equal steps of V
VMAX, RMAX = 2.5, 2.0
FLOOR = -1.7                # the floor is low enough that the surface does not cover the map
RS = sorted(set(np.round(np.r_[np.linspace(1 / VMAX, RMAX, 15), [1 / v for v in LEVELS]], 6)))
TS = np.linspace(0, 2 * math.pi, 49)
RING = {round(1 / v, 6) for v in LEVELS}
assert all(round(1 / v, 6) in RS for v in LEVELS)


def P(r, t, z=None):
    return np.array([r * math.cos(t), r * math.sin(t), S / r if z is None else z])


ALT = ("A surface over a plane, seen from the side and above. It rises from a low rim far from the charge to a tall "
       "narrow peak over the charge, cut flat at the top. Rings on the surface mark equal steps of potential; they "
       "are far apart on the low outer part and close together on the steep part near the peak. The same rings are "
       "drawn as dashed circles on the floor below.")


@figure("e1-04-point-surface", size=(FULL, 3.0), view=(-62.0, 24.0), alt=ALT)
def point_surface(c):
    # the floor: the contour map
    edge = [P(RMAX + 0.2, t, FLOOR) for t in TS]
    c.path(edge, color="muted", width=style.CONSTR, closed=True)
    for v in LEVELS:
        c.path([P(1 / v, t, FLOOR) for t in TS], color="muted", width=style.CTRL, dash="dashed", closed=True)
    c.point(P(0, 0, FLOOR), color="accent", r=2.2)
    # the surface: cells of the polar grid, and the flat cap
    cells = []
    for r0, r1 in zip(RS[:-1], RS[1:], strict=True):
        for t0, t1 in zip(TS[:-1], TS[1:], strict=True):
            cells.append([P(r0, t0), P(r1, t0), P(r1, t1), P(r0, t1)])
    cam = c.camera
    items = [(float(np.mean([cam.depth(p) for p in q])), "cell", q) for q in cells]
    cap = [P(RS[0], t) for t in TS[:-1]]
    items.append((float(cam.depth(np.array([0, 0, S * VMAX]))) + 10.0, "cap", cap))
    for _, kind, q in sorted(items, key=lambda it: it[0]):
        if kind == "cap":
            c.path(q, color="ink", width=0.35, closed=True, fill="white")
            continue
        surface(c, [q])
        r_in = round(math.hypot(q[0][0], q[0][1]), 6)
        r_out = round(math.hypot(q[1][0], q[1][1]), 6)
        if r_in in RING:
            c.path([q[0], q[3]], color="accent", width=style.VECTOR)
        if r_out in RING:
            c.path([q[1], q[2]], color="accent", width=style.VECTOR)
    c.label(P(0, 0, S * VMAX), r"V = kq/r", pos="above", gap=7)
    c.label(P(0, 0, FLOOR), "+q", pos="below", gap=4, color="accent", halo=True)
