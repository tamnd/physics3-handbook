"""F3, Chapter 7, fig:lsi-closed-surfaces. The flux of a point charge through a closed sphere and a closed cube.

(a) A sphere of radius 1 (in cut) with a charge q inside, off the centre at (0.4, 0.2): each of the 12 field lines
crosses the sphere once, going out. (b) A cube of half side 1 (in cut) with the charge outside at (1.7, 0.3): the lines
that hit the cube go in on one side and out on the other. (c) The total flux over q/epsilon0 against the position x
of a charge moved along the line y = 0.3, z = -0.2: 1 inside and 0 outside, for the sphere (by Gauss) and for the cube
(by the solid angles of its six faces, computed here and asserted at nine points). On the surface it is 1/2.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph


def _omega(d, a, b):
    """The solid angle of the rectangle [0, a] x [0, b] from a point at the height d above its corner (0, 0)."""
    return math.atan2(a * b, d * math.sqrt(d * d + a * a + b * b))


def _face(d, u0, u1, v0, v1):
    def s(u, v):
        return math.copysign(1, u) * math.copysign(1, v) * _omega(d, abs(u), abs(v)) if u and v else 0.0
    return s(u1, v1) - s(u0, v1) - s(u1, v0) + s(u0, v0)


def cube_flux(p) -> float:
    """The flux of the charge at p out of the cube [-1, 1]^3, over q/epsilon0: the signed solid angles over 4 pi."""
    tot = 0.0
    for ax in range(3):
        o = [k for k in range(3) if k != ax]
        for sgn in (1, -1):
            dist = 1 - sgn * p[ax]
            tot += math.copysign(1, dist) * _face(abs(dist), -1 - p[o[0]], 1 - p[o[0]], -1 - p[o[1]], 1 - p[o[1]])
    return tot / (4 * math.pi)


for x in (-1.6, -0.9, -0.3, 0.0, 0.5, 0.95, 1.05, 1.4, 2.0):
    assert abs(cube_flux((x, 0.3, -0.2)) - (1.0 if abs(x) < 1 else 0.0)) < 1e-12

ALT = ("(a) A circle, a sphere seen in cut, with a positive charge inside it a little off the centre. Twelve straight "
       "field lines go out from the charge in all directions, and each crosses the circle once. (b) A square, a cube "
       "seen in cut, with the charge outside it on the right. Some of its field lines pass through the square: they "
       "go in on the right side and come out on the far side. (c) A graph of the flux over q over epsilon nought "
       "against the position x of the charge, from minus 2 to 2. It is 0 for x below minus 1, jumps to 1 between "
       "minus 1 and 1, and drops back to 0 after 1, for the sphere and the cube alike; at x equal to plus or minus 1 "
       "an open dot marks one half.")


def rays(c, p, n, length, box):
    for k in range(n):
        t = 2 * math.pi * k / n + 0.13
        q = np.asarray(p) + length * np.array([math.cos(t), math.sin(t)])
        c.path([p, q], color="muted", width=style.CONSTR, arrow="->")


@figure("f3-07-closed-surfaces", size=(FULL, 1.9), panels=3, ratios=(0.8, 0.95, 1.25), share=False, alt=ALT)
def closed_surfaces(a, b, c):
    a.view(-1.6, 1.6, -1.5, 1.5)
    a.circle((0, 0), 1.0, color="ink", width=style.CURVE, fill=tint("accent", 0.92))
    rays(a, (0.4, 0.2), 12, 1.25, None)
    ph.charge(a, (0.4, 0.2), 1, r=0.12)
    a.caption = "inside a sphere"

    b.path([(-1, -1), (1, -1), (1, 1), (-1, 1)], color="ink", width=style.CURVE, closed=True,
           fill=tint("accent", 0.92))
    for t in np.radians((150, 165, 180, 195, 210, 120, 240, 90, 270)):
        p = np.array([1.7, 0.3])
        b.path([p, p + 3.0 * np.array([math.cos(t), math.sin(t)])], color="muted", width=style.CONSTR)
    ph.charge(b, (1.7, 0.3), 1, r=0.12)
    b.view(-1.4, 2.4, -1.5, 1.5)
    b.caption = "outside a cube"

    f = ph.Frame(c, (-2, 2), (0, 1.0), box=(0, 0, 2.3, 1.2))
    f.axes("x", "", xticks=[-2, -1, 0, 1, 2], yticks=[0, 0.5, 1], yat=-2)
    for x0, x1, y in ((-2, -1, 0.0), (-1, 1, 1.0), (1, 2, 0.0)):
        c.path([f(x0, y), f(x1, y)], color="accent", width=style.CURVE)
    for x in (-1, 1):
        f.point(x, 0.5, color="accent", hollow=True)
    c.label(f(0, 1.0), r"\Phi\,\varepsilon_0/q", pos="above", size="footnotesize", gap=3)
    c.caption = "the flux"
