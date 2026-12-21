"""F3, Chapter 8, fig:ith-cube-check. The flux of F = x^2 x-hat + x y y-hat + z z-hat out of each face of the unit cube.

The unit cube 0 <= x, y, z <= 1 in an oblique view: x toward the viewer and down to the left, y to the right, z up,
with the axes drawn from the origin corner, which is hidden. The three faces in view are light grey and carry their
outward flux: 1 on x = 1, 1/2 on y = 1, 1 on z = 1. The three faces through the origin are hidden; their edges at the
origin are dashed in the accent, and each has its outward normal (-x-hat, -y-hat, -z-hat) drawn in the accent from an
edge of the outline, with its flux 0 at the tip. The face fluxes by Gauss-Legendre quadrature are 1, 0, 0.5, 0, 1, 0
for x = 1, x = 0, y = 1, y = 0, z = 1, z = 0, and the integral of div F = 3x + 1 over the cube is 2.5 (asserted); the
note under the cube gives the total 5/2.
"""

import math

import numpy as np

from phb.figlib import figure, style, tint

XG, WG = np.polynomial.legendre.leggauss(4)
U, W = (XG + 1) / 2, WG / 2                                 # nodes and weights on [0, 1]


def F(x, y, z):
    return np.array([x * x, x * y, z])


def face(ax, val):
    """The flux of F out of the face x_ax = val (0 or 1) of the unit cube."""
    o = [k for k in range(3) if k != ax]
    sgn = 1.0 if val == 1 else -1.0
    tot = 0.0
    for a, wa in zip(U, W):
        for b, wb in zip(U, W):
            p = np.zeros(3)
            p[ax], p[o[0]], p[o[1]] = val, a, b
            tot += sgn * F(*p)[ax] * wa * wb
    return tot


FACES = [face(ax, v) for ax in range(3) for v in (1, 0)]
assert np.allclose(FACES, [1, 0, 0.5, 0, 1, 0], atol=1e-14)
VOL = sum((3 * a + 1) * wa for a, wa in zip(U, W))          # y and z integrate to 1
assert abs(VOL - 2.5) < 1e-14 and abs(sum(FACES) - VOL) < 1e-14

K, ANG = 0.5, math.radians(40.0)                            # the oblique view: x comes toward the viewer


def ob(x, y, z):
    return np.array([y - K * x * math.cos(ANG), z - K * x * math.sin(ANG)])


ALT = ("A unit cube drawn in an oblique view, with the axes x toward the viewer and down to the left, y to the right "
       "and z up, starting from the hidden corner at the origin. The front face x = 1 says 1, the right face y = 1 "
       "says one half, and the top face z = 1 says 1. The three faces through the origin are hidden; their edges at "
       "the origin are dashed in the accent colour, and accent arrows show their outward normals, pointing back, to "
       "the left and down, each marked with the flux 0. A note under the cube reads: total 5/2 = the integral of "
       "(3x + 1) dV.")


@figure("f3-08-cube-check", size=(3.7, 2.75), alt=ALT)
def cube_check(c):
    fill = tint("muted", 0.88)
    c.polygon([ob(1, 0, 0), ob(1, 1, 0), ob(1, 1, 1), ob(1, 0, 1)], fill=fill, color=None, layer=1)
    c.polygon([ob(1, 1, 0), ob(0, 1, 0), ob(0, 1, 1), ob(1, 1, 1)], fill=fill, color=None, layer=1)
    c.polygon([ob(1, 0, 1), ob(1, 1, 1), ob(0, 1, 1), ob(0, 0, 1)], fill=fill, color=None, layer=1)
    pts = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
    for p in pts:
        for q in pts:
            if p < q and sum(a != b for a, b in zip(p, q)) == 1:
                if (0, 0, 0) in (p, q):
                    c.path([ob(*p), ob(*q)], color="accent", width=style.CTRL, dash="dashed")
                else:
                    c.path([ob(*p), ob(*q)], color="ink", width=style.VECTOR)
    for e, name, pos in (((1.75, 0, 0), "x", "below left"), ((0, 1.65, 0), "y", "right"), ((0, 0, 1.5), "z",
                                                                                          "above")):
        start = tuple(min(v, 1.0) for v in e)
        c.arrow(ob(*start), ob(*e), color="ink", width=style.AXIS)
        c.label(ob(*e), name, pos=pos, gap=1.5)
    c.label(ob(1, 0.69, 0.5), "1", pos="center", size="normalsize")
    c.label(ob(0.5, 1, 0.62), "y = 1", pos="center", color="mutedtext")
    c.label(ob(0.5, 1, 0.32), "\\tfrac{1}{2}", pos="center", size="normalsize")
    c.label(ob(0.5, 0.8, 1), "1", pos="center", size="normalsize")
    c.label(ob(1, 0.69, 0.76), "x = 1", pos="center", color="mutedtext")
    c.label(ob(0.5, 0.44, 1), "z = 1", pos="center", color="mutedtext")
    ln = 0.55
    for start, d, name, pos in (((0, 1, 0.5), (-1, 0, 0), "x = 0", "above right"),
                                ((1, 0, 0.5), (0, -1, 0), "y = 0", "left"),
                                ((1, 0.62, 0), (0, 0, -1), "z = 0", "below")):
        p = np.array(start, float)
        q = p + ln * np.array(d, float)
        c.arrow(ob(*p), ob(*q), color="accent", width=style.VECTOR)
        c.label(ob(*q), f"{name}:\\ 0", pos=pos, color="accent", gap=2)
    c.text(ob(1, 0.5, 0) + (0.0, -0.84), "total $5/2 = \\int (3x + 1)\\,\\mathrm{d}V$", pos="below")
