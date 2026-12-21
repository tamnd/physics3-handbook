"""F3, Chapter 4, fig:mul-block-box. A block cut into small boxes, and one box as the volume element dV.

The block is 0 <= x <= 3, 0 <= y <= 4, 0 <= z <= 2.5, cut by a faint grid of step 0.5 into 6 x 8 x 5 = 240 boxes of
the volume dV = dx dy dz = 0.125 (asserted: the boxes add up to the volume of the block). The box of the accent is the
one at the top front corner, so that its three sides dx, dy and dz lie on edges of the block. The dashed line runs
horizontally from the middle of its top to the z axis; its length is sqrt(x^2 + y^2), the same at every height.
The camera is the one of chapter 1: x toward the lower left, y to the right, z up. The hidden edges are dashed grey.
"""

import itertools
import math

import numpy as np

from phb.figlib import figure, style, tint

A, B, H, D = 3.0, 4.0, 2.5, 0.5
NX, NY, NZ = round(A / D), round(B / D), round(H / D)
assert NX * NY * NZ == 240 and abs(NX * NY * NZ * D ** 3 - A * B * H) < 1e-12
X0, Y0, Z0 = A - D, B - D, H - D                  # the corner of the box nearest the origin
TOP = np.array([X0 + D / 2, Y0 + D / 2, H])
RHO = math.hypot(TOP[0], TOP[1])

ALT = ("A rectangular block in space, with the axes x toward the lower left, y to the right and z up from its far "
       "lower corner. A faint grid on its front and right faces cuts it into small boxes. The box at the top front "
       "corner is in the accent; its three edges are labelled d x, d y and d z. A dashed line runs across the top "
       "of the block, horizontally, from this box to the z axis, and is labelled square root of x squared plus y "
       "squared: the distance of the box from the z axis.")


def box_faces(lo, hi):
    """The three faces of the box [lo, hi] that the camera sees: x = hi, y = hi and z = hi."""
    (x0, y0, z0), (x1, y1, z1) = lo, hi
    return [[(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)],
            [(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)],
            [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]]


@figure("f3-04-block-box", size=(3.9, 2.75), view=(35, 22), alt=ALT)
def block_box(c):
    o = np.zeros(3)
    for f in box_faces(o, (A, B, H)):
        c.path(f, color=None, closed=True, fill=tint("muted", 0.93), layer=0)
    for k in range(1, NY):                                   # the grid on the front face x = A
        c.path([(A, k * D, 0), (A, k * D, H)], color="light", width=style.GRID)
    for k in range(1, NZ):
        c.path([(A, 0, k * D), (A, B, k * D)], color="light", width=style.GRID)
        c.path([(0, B, k * D), (A, B, k * D)], color="light", width=style.GRID)
    for k in range(1, NX):                                   # on the right face y = B and on the top
        c.path([(k * D, B, 0), (k * D, B, H)], color="light", width=style.GRID)
        c.path([(k * D, 0, H), (k * D, B, H)], color="light", width=style.GRID)
    for k in range(1, NY):
        c.path([(0, k * D, H), (A, k * D, H)], color="light", width=style.GRID)
    for p, q in ((o, (A, 0, 0)), (o, (0, B, 0)), (o, (0, 0, H))):
        c.path([p, q], color="muted", width=style.CONSTR, dash="dashed")
    corners = [np.array(v, float) for v in itertools.product((0, A), (0, B), (0, H))]
    for p, q in itertools.combinations(corners, 2):          # the nine edges that do not meet the origin
        if np.count_nonzero(p != q) == 1 and p.any() and q.any():
            c.path([p, q], color="ink", width=style.VECTOR)
    for f in box_faces((X0, Y0, Z0), (A, B, H)):
        c.polygon(f, fill=tint("accent", 0.55), color="accent", width=style.VECTOR)
    for v, name, pos in (((A + 1.1, 0, 0), "x", "below left"), ((0, B + 1.2, 0), "y", "right"),
                         ((0, 0, H + 1.0), "z", "above")):
        s = np.array([A if v[0] else 0, B if v[1] else 0, H if v[2] else 0])
        c.arrow(s, v, color="ink", width=style.AXIS)
        c.label(v, name, pos=pos, gap=1.5)
    c.helper(TOP, (0, 0, H))
    c.point((0, 0, H), r=1.5)
    c.label((TOP + np.array([0, 0, H])) / 2, "\\sqrt{x^2 + y^2}", pos="above", gap=2, halo=True)
    c.label((X0, B, H - D / 2), "\\mathrm{d}z", pos="right", gap=2, halo=True)
    c.label((X0 + D / 2, B, Z0), "\\mathrm{d}x", pos="below right", gap=1.5, halo=True)
    c.label((A, Y0 + D / 2, Z0), "\\mathrm{d}y", pos="below", gap=1.5, halo=True)
