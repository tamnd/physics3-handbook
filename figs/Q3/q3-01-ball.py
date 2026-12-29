"""Q3, Chapter 1, fig:sym-ball. Two states and three axes on the ball of directions: before, after a turn, after a mirror.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q3_01 import DEG, chance, depth, near, page, spin  # noqa: E402

AXIS, ANGLE = (1 / math.sqrt(2), 0.0, 1 / math.sqrt(2)), 70
N = (math.sin(35 * DEG) * math.cos(70 * DEG), math.sin(35 * DEG) * math.sin(70 * DEG), math.cos(35 * DEG))


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def cross(u, v):
    return u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]


def turned(v):
    c, s, w = math.cos(ANGLE * DEG), math.sin(ANGLE * DEG), cross(AXIS, v)
    return tuple(c * v[i] + s * w[i] + (1 - c) * dot(AXIS, v) * AXIS[i] for i in range(3))


def angles(v):
    return math.acos(v[2]) / DEG, math.atan2(v[1], v[0]) / DEG


# the second state: 60 degrees from the first one, further down on the side of y
M = next(m for m in ((math.sin(t * DEG) * math.cos(75 * DEG), math.sin(t * DEG) * math.sin(75 * DEG), math.cos(t * DEG))
                     for t in [35 + i / 1000 for i in range(80000)]) if dot(m, N) <= 0.5)
MAPS = [(lambda v: v, "before"), (turned, "turned"), (lambda v: (v[0], -v[1], v[2]), "in a mirror")]
for f, _ in MAPS:
    assert near(dot(f(N), f(M)), 0.5, 4) and near(chance(spin(*angles(f(N))), spin(*angles(f(M)))), 0.75, 4)
    e = [f(v) for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    assert near(dot(cross(e[0], e[1]), e[2]), -1 if f is MAPS[2][0] else 1, 9)
ALT = ("Three balls, each with an equator, three grey axes marked x, y and z, and two arrows for two states, 60 degrees apart. Picture a: x points to the reader, "
       "y to the right and z up. The two states lie on the right side, one near z and one near y. Picture b: the axes and both states are turned "
       "together around a slanted line. Picture c: x and z are as in a, but y points to the left, and both states lie on the left side.")


@figure("q3-01-ball", size=(FULL, 2.2), panels=3, share=True, alt=ALT)
def balls(*cs):
    for c, (f, words) in zip(cs, MAPS, strict=True):
        c.circle((0, 0), 1.0, color="ink", width=style.AXIS)
        rim = [(math.cos(k * DEG), math.sin(k * DEG), 0) for k in range(0, 361, 3)]
        front = sorted((p for p in rim[:-1] if depth(p) > 0), key=lambda p: page(p)[0])
        back = sorted((p for p in rim[:-1] if depth(p) <= 0), key=lambda p: page(p)[0])
        c.path([page(p) for p in front], color="muted", width=style.AXIS)
        c.path([page(p) for p in back], color="muted", width=style.AXIS, dash="dashed")
        for v, name in (((1, 0, 0), "x"), ((0, 1, 0), "y"), ((0, 0, 1), "z")):
            p = page(tuple(1.25 * u for u in f(v)))
            c.arrow((0, 0), p, color="muted", width=style.VECTOR)
            r = math.hypot(*p)
            c.label((p[0] * (1 + 0.17 / r), p[1] * (1 + 0.17 / r)), name, pos="center", size="footnotesize")
        for v, color in ((N, "ink"), (M, "accent")):
            c.arrow((0, 0), page(f(v)), color=color, width=style.CURVE)
        c.view(-1.6, 1.6, -1.45, 1.5)
        c.caption = words
