"""F3, Chapter 8, fig:ith-two-boxes. Two boxes that share a face: the flux through the shared face cancels.

Two equal boxes, each 1.5 long in x, 1 deep in y and 1 high in z, side by side along x, in an oblique view (x to the
right, z up, y into the page); the origin is at the centre of the face they share, x = 0. The shared face is shaded
grey and its hidden edges are dashed. On it, the outward normal of the left box, +x-hat, and that of the right box,
-x-hat, are drawn in the accent, one a little above the other. The field F = (1 + 0.3x, 0.2y, 0) is drawn as grey
arrows in the plane y = 0 on both sides of the boxes, longer on the right where F_x is larger. The flux of F through
the shared face is 1 (F_x = 1 on x = 0, area 1, asserted), so it counts +1 for the left box and -1 for the right box
(asserted, zero in the sum). Notes name the shared face and the ten outer faces (12 faces of two boxes less the two
sides of the shared one, asserted).
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint

LX, DY, HZ = 1.5, 1.0, 1.0
K, ANG = 0.5, math.radians(35.0)                            # the oblique view: y goes into the page


def F(x, y, z):
    return np.array([1 + 0.3 * x, 0.2 * y, 0.0])


def ob(x, y, z):
    return np.array([x + K * y * math.cos(ANG), z + K * y * math.sin(ANG)])


# the flux through the shared face x = 0 (y and z from -1/2 to 1/2) by Gauss-Legendre, with the normal of each box
XG, WG = np.polynomial.legendre.leggauss(6)
FLUX0 = sum(wi * wj * F(0, yi / 2, zj / 2)[0] for yi, wi in zip(XG, WG) for zj, wj in zip(XG, WG)) / 4
assert abs(FLUX0 - 1.0) < 1e-12
assert abs(FLUX0 * (+1) + FLUX0 * (-1)) < 1e-15
assert 2 * 6 - 2 == 10

ALT = ("Two equal boxes side by side, drawn in an oblique view, touching along one face, which is shaded grey. Grey "
       "arrows of a field point to the right on both sides of the boxes, short on the left and longer on the right. "
       "On the shared face two accent arrows start: one points to the right, the outward normal of the left box, "
       "and one points to the left, the outward normal of the right box. A note under the boxes says that the "
       "shared face counts plus and minus; a note above them names the ten outer faces.")


@figure("f3-08-two-boxes", size=(WIDE, 2.2), alt=ALT)
def two_boxes(c):
    xs, ys, zs = (-LX, LX), (-DY / 2, DY / 2), (-HZ / 2, HZ / 2)
    hidden = (-LX, DY / 2, -HZ / 2)                         # the back lower left corner
    pts = [(x, y, z) for x in xs for y in ys for z in zs]
    for p in pts:
        for q in pts:
            if p < q and sum(a != b for a, b in zip(p, q)) == 1:
                dash = "dashed" if hidden in (p, q) else "solid"
                color = "muted" if dash == "dashed" else "ink"
                c.path([ob(*p), ob(*q)], color=color, width=style.VECTOR if dash == "solid" else style.CONSTR,
                       dash=dash)
    face = [ob(0, -DY / 2, -HZ / 2), ob(0, DY / 2, -HZ / 2), ob(0, DY / 2, HZ / 2), ob(0, -DY / 2, HZ / 2)]
    c.polygon(face, fill=tint("muted", 0.6), color=None, opacity=0.8, layer=1)
    c.path([face[3], face[0]], color="ink", width=style.VECTOR)                     # front edge, seen
    c.path([face[2], face[3]], color="ink", width=style.VECTOR)                     # top edge, seen
    c.path([face[0], face[1]], color="muted", width=style.CONSTR, dash="dashed")    # bottom edge, hidden
    c.path([face[1], face[2]], color="muted", width=style.CONSTR, dash="dashed")    # back edge, hidden
    dz = 0.15
    c.arrow(ob(0, 0, dz), ob(0.75, 0, dz), color="accent", width=style.VECTOR)
    c.label(ob(0.75, 0, dz), "\\hat{\\mathbf{n}}_\\text{left}", pos="right", color="accent", gap=2)
    c.arrow(ob(0, 0, -dz), ob(-0.75, 0, -dz), color="accent", width=style.VECTOR)
    c.label(ob(-0.75, 0, -dz), "\\hat{\\mathbf{n}}_\\text{right}", pos="left", color="accent", gap=2)
    s = 0.33                                                 # length of an arrow per unit of F
    for x in (-2.25, 2.15):
        for z in (-0.35, 0.0, 0.35):
            v = F(x, 0, z)
            c.arrow(ob(x, 0, z), ob(x + s * v[0], 0, z), color="muted", width=style.CTRL)
    c.text(ob(0, -DY / 2, -HZ / 2) + (0.2, -0.12), "shared face: counts $+$ and $-$", pos="below")
    c.text(ob(-LX / 2, DY / 2, HZ / 2) + (0, 0.08), "ten outer faces", pos="above")
