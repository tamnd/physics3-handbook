"""E1, Chapter 9, fig:mmt-domains. A sketch of the domains of a square crystal of iron, seen from above, in a field H
that grows from (a) to (c). (a) Four triangular domains, magnetized round a closed path, so that almost no field
leaves the crystal. (b) The walls meet at a point that has moved up: the domain along H (the bottom one) has grown
and the domain against H (the top one) has shrunk. (c) One domain along H. The net magnetization, the sum of the
domain areas times their unit vectors, is 0 in (a) and grows from (a) to (c) (asserts). It is a sketch, not a
simulation of the walls."""

import numpy as np

from phb.figlib import FULL, figure, style, tint

S = 1.0
# the point where the four walls meet, for (a) and (b)
CENTRES = [(0.5, 0.5), (0.5, 0.82)]
# the domains as (polygon, unit vector of M): bottom along +x, right along +y, top along -x, left along -y
DIRS = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def domains(cx, cy):
    p = (cx, cy)
    return [([(0, 0), (S, 0), p], DIRS[0]), ([(S, 0), (S, S), p], DIRS[1]), ([(S, S), (0, S), p], DIRS[2]),
            ([(0, S), (0, 0), p], DIRS[3])]


def area(poly):
    x = np.array([q[0] for q in poly])
    y = np.array([q[1] for q in poly])
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


def net(cx, cy):
    return sum(area(poly) * np.array(d, float) for poly, d in domains(cx, cy))


assert np.allclose(net(*CENTRES[0]), 0)
assert 0 < net(*CENTRES[1])[0] < 1 and abs(net(*CENTRES[1])[1]) < 1e-12

ALT = ("Three squares, the same crystal in a field H to the right that grows from left to right. (a) No field: "
       "four triangular domains with arrows that run round the square. (b) A weak field: the point where the "
       "walls meet has moved up, the bottom domain with its arrow to the right is larger and the top domain "
       "with its arrow to the left is smaller. (c) A strong field: one domain with all arrows to the right.")


def centroid(poly):
    return (sum(q[0] for q in poly) / len(poly), sum(q[1] for q in poly) / len(poly))


def draw(c, cx=None, cy=None):
    c.view(-0.15, 1.15, -0.15, 1.5)
    c.polygon([(0, 0), (S, 0), (S, S), (0, S)], fill=tint("muted", 0.88), color="ink", width=style.CTRL)
    if cx is None:
        for y in (0.25, 0.5, 0.75):
            c.arrow((0.25, y), (0.75, y), color="accent", width=style.VECTOR)
        return
    for poly, d in domains(cx, cy):
        c.path(poly[:2] + [poly[2]], color="ink", width=style.GRID)
        g = centroid(poly)
        L = 0.11
        c.arrow((g[0] - L * d[0], g[1] - L * d[1]), (g[0] + L * d[0], g[1] + L * d[1]), color="accent",
                width=style.VECTOR)


def field(c, length):
    if length == 0:
        c.text((0.5, 1.25), "no field", pos="center", color="mutedtext")
        return
    x0 = 0.5 - length / 2
    c.arrow((x0, 1.25), (x0 + length, 1.25), color="ink", width=style.VECTOR)
    c.label((x0 + length, 1.25), r"\mathbf{H}", pos="right")


@figure("e1-09-domains", size=(FULL, 1.9), panels=3, alt=ALT)
def domains_fig(a, b, d):
    draw(a, *CENTRES[0])
    field(a, 0)
    a.caption = "no field"
    draw(b, *CENTRES[1])
    field(b, 0.3)
    b.caption = "weak field"
    draw(d)
    field(d, 0.6)
    d.caption = "strong field"
