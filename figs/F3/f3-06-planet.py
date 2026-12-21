"""F3, Chapter 6, fig:dvc-planet. The gravity of a planet of uniform density, inside and outside.

g = -(GM/R^3) r inside and -(GM/r^3) r outside (pointing to the centre). In units of R and GM/R^2 the size is r inside
and 1/r^2 outside; the divergence is -4 pi G rho = -3 GM/R^3 inside and zero outside (asserted by central differences
of the plane slice at r = 0.5 R and 1.8 R, in three dimensions). (a) Arrows on four rings, at 0.45 R, 0.9 R, 1.5 R and
2.3 R. (b) The size against r. (c) The divergence against r, in units of 4 pi G rho.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph


def g3(p):
    r = np.linalg.norm(p)
    return -p * (1.0 if r < 1 else 1.0 / r**3)


def div3(p, h=1e-5):
    e = np.eye(3)
    return sum((g3(p + h * e[k])[k] - g3(p - h * e[k])[k]) / (2 * h) for k in range(3))


assert abs(div3(np.array([0.3, 0.2, 0.3])) + 3.0) < 1e-6 and abs(div3(np.array([1.0, 1.2, 0.9]))) < 1e-6


def size(r):
    return r if r < 1 else 1.0 / r**2


ALT = ("(a) A planet drawn as a shaded disc, with arrows of its gravity on four rings, all pointing to the centre: "
       "short near the centre, longest at the surface, and shorter again farther out. (b) A graph of the size of "
       "the field against the distance r from the centre, from 0 to 3 R: a straight line up to G M over R squared at "
       "the surface, then a curve falling as one over r squared. (c) A graph of the divergence against r: a flat "
       "line at minus 4 pi G rho from zero to R, and zero beyond R.")


@figure("f3-06-planet", size=(FULL, 1.8), panels=3, ratios=(1.0, 1.1, 1.1), share=False, alt=ALT)
def planet(a, b, c):
    a.view(-2.75, 2.75, -2.75, 2.75)
    a.circle((0, 0), 1.0, color="ink", width=style.VECTOR, fill=tint("ink", 0.85))
    k = 0.9
    for r, n, off in ((0.45, 4, 45), (0.9, 8, 0), (1.5, 8, 22.5), (2.3, 12, 0)):
        for j in range(n):
            t = math.radians(off + 360 * j / n)
            u = np.array([math.cos(t), math.sin(t)])
            L = k * size(r)
            a.arrow(r * u + L / 2 * u, r * u - L / 2 * u, color="accent", width=style.VECTOR)
    e = np.array([math.cos(math.radians(-22.5)), math.sin(math.radians(-22.5))])
    a.segment((0, 0), e, color="ink", width=style.CONSTR)
    a.label(0.55 * e, "R", pos="below", gap=2)
    a.caption = "the field"

    f = ph.Frame(b, (0, 3), (0, 1.15), box=(0, 0, 2.0, 1.3))
    f.axes("r", "g", "", "", xticks=[0, 1, 2, 3], yticks=[0, 1], xticklabels=["0", "R", "2R", "3R"],
           yticklabels=["0", "GM/R^2"], grid=False)
    b.segment(f(1, 0), f(1, 1.15), color="muted", width=style.CTRL, dash="dotted")
    f.curve(size, 0, 3, n=300)
    b.caption = "the size"

    h = ph.Frame(c, (0, 3), (-1.2, 0.35), box=(0, 0, 2.0, 1.3))
    h.axes("r", "\\nabla\\cdot\\mathbf{g}", "", "", xticks=[1, 2, 3], yticks=[-1, 0], xat=0.0,
           xticklabels=["R", "2R", "3R"], yticklabels=["-4\\pi G\\rho", "0"], grid=False)
    c.segment(h(1, -1.2), h(1, 0.35), color="muted", width=style.CTRL, dash="dotted")
    c.path([h(0, -1), h(1, -1)], color="accent", width=style.CURVE)
    c.path([h(1, 0), h(3, 0)], color="accent", width=style.CURVE)
    c.point(h(1, -1), r=1.6, color="accent")
    c.point(h(1, 0), r=1.6, color="accent", hollow=True)
    c.caption = "the divergence"
