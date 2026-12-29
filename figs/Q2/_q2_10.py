"""Q2, Chapter 10: two particles in a box, and the small tools that the figures of the chapter share.

Lengths are in units of the box. wave(n, x) is a state of the box. pair(a, b, sign) gives the density on the plane of
the two places: sign 0 for two particles that differ (the first one in a), +1 for bosons, -1 for fermions. spread(rho, d)
is the density of the distance d. shade(c, rho, f, steps) paints rho in the frame f in steps of grey, darker for more.
plane(c, rho, ...) draws one square with its axes. IONS are Z, symbol and ionization energy in eV.
Asserted: the numbers that the text prints.
"""

import csv
import math
import os

import numpy as np
from phb.figlib import physics as ph
from phb.figlib import style

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data")


def rows(path):
    with open(os.path.join(DATA, path)) as fh:
        lines = [r for r in csv.reader(fh) if r and r[0][0] != "#"]
    return [dict(zip(lines[0], r)) for r in lines[1:]]


def ions(top):
    got = [(int(r["Z"]), r["symbol"], float(r["ie_eV"])) for r in rows("Q1/nist-ionization/extract/ionization.csv")]
    return [r for r in got if r[0] <= top]


def near(a, b, d):
    return abs(a - b) <= d


def wave(n, x):
    return math.sqrt(2) * math.sin(n * math.pi * x)


def pair(a, b, sign):
    def rho(x, y):
        u, v = wave(a, x) * wave(b, y), wave(b, x) * wave(a, y)
        return u * u if sign == 0 or a == b else (u + sign * v) ** 2 / 2
    return rho


def total(rho, x1=1.0, n=60):
    h = x1 / n
    return sum(rho((i + 0.5) * h, (j + 0.5) * h) for i in range(n) for j in range(n)) * h * h


def spread(rho, d, n=200):
    h = (1 - d) / n
    return sum(rho((i + 0.5) * h, (i + 0.5) * h + d) + rho((i + 0.5) * h + d, (i + 0.5) * h) for i in range(n)) * h


def area(p):
    q = np.roll(p, -1, axis=0)
    return float(np.sum(p[:, 0] * q[:, 1] - q[:, 0] * p[:, 1])) / 2


def inside(q, p):
    hit, (x, y) = False, q
    for (x1, y1), (x2, y2) in zip(p, np.roll(p, -1, axis=0)):
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            hit = not hit
    return hit


def shade(c, rho, f, steps, top, n=100):
    for k in range(steps):
        level = top * (k + 0.4) / steps
        loops = [p for p in ph.contour(rho, (0, 1, 0, 1), level, n) if len(p) > 3]
        depth = [sum(inside(p[0], q) for q in loops if q is not p) for p in loops]
        for p, d in zip(loops, depth):
            if d % 2:
                continue
            pts = p if area(p) > 0 else p[::-1]
            for q, e in zip(loops, depth):   # a hole becomes a part of the edge, by a cut of no width
                if e == d + 1 and inside(q[0], p):
                    q = q if area(q) < 0 else q[::-1]
                    i, j = min(((i, j) for i in range(0, len(pts), 2) for j in range(0, len(q), 2)),
                               key=lambda t: math.dist(pts[t[0]], q[t[1]]))
                    pts = np.concatenate([pts[:i + 1], q[j:], q[:j + 1], pts[i:]])
            c.region([f(x, y) for x, y in pts], color="ink", k=1 - 0.88 * (k + 1) / steps, edge=None)


def plane(c, rho, line=None, steps=9, top=4.7, size=2.0, x=0.0, names=(True, True)):
    f = ph.Frame(c, (0, 1), (0, 1), box=(x, 0, x + size, size))
    shade(c, rho, f, steps, top)
    f.axes("x_1/L" if names[0] else "", "x_2/L" if names[1] else "", "", "", xticks=(0, 0.5, 1), yticks=(0, 0.5, 1), over=(0.1, 0.3), grid=False)
    c.path([f(0, 0), f(1, 0), f(1, 1), f(0, 1)], color="ink", width=style.CTRL, closed=True)
    if line:
        c.segment(f(0, 0), f(1, 1), color="accent", width=style.AXIS, dash=line)
    return f


for _k in (0, 1, -1):
    assert near(total(pair(1, 2, _k)), 1, 1e-3)
_o = 4 / (3 * math.pi)
assert near(_o, 0.424, 5e-4) and near(total(pair(1, 2, 1), 0.5), 0.25 + _o ** 2, 1e-3)
assert near(total(pair(1, 2, -1), 0.5), 0.25 - _o ** 2, 1e-3)
assert near(spread(pair(1, 2, 1), 0), 4, 1e-3) and near(spread(pair(1, 2, 0), 0), 2, 1e-3)
assert spread(pair(1, 2, -1), 0) < 1e-9
