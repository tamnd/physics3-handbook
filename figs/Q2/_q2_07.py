"""Q2, Chapter 7: the numbers and the small tools that the figures of the chapter share.

CO is the list of (upper l, frequency in MHz) of the measured lines of carbon monoxide, OTHERS the lines of HCN and CS,
both from data/Q2/jpl-co-rotation. unit(m, a) is h^2/(8 m a^2) in eV, box(n, sides) the energy of an electron in a box with
the sides in nm. below(R) counts the triples of whole numbers inside a ball. turn(axis, angle) is a turn about a fixed axis.
flat(p) puts a point of space on the page, seen from above and from the side. legendre(nu) follows the solution with m = 0
from the north pole to the south pole. Asserted: the numbers that the text prints.
"""

import csv
import math
import os

H, HBAR, ME, EV = 6.62607015e-34, 1.054571817e-34, 9.1093837e-31, 1.602176634e-19
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "Q2", "jpl-co-rotation", "extract")


def rows(name):
    with open(os.path.join(ROOT, name)) as fh:
        return [r for r in csv.reader(fh) if r and not r[0].startswith("#")][1:]


CO = [(int(r[0]), float(r[1])) for r in rows("co.csv") if r[4] == "measured"]
OTHERS = {}
for r in rows("others.csv"):
    OTHERS.setdefault(r[0], []).append((int(r[1]), float(r[2])))


def near(a, b, d):
    return abs(a - b) < 0.5 * 10 ** -d


def unit(a, m=ME):
    return H * H / (8 * m * (a * 1e-9) ** 2) / EV


def box(n, sides):
    return sum(k * k * unit(a) for k, a in zip(n, sides))


def levels(sides, top=6):
    """The levels of a box: a sorted list of (energy, names of the states)."""
    out = {}
    for n in ((i, j, k) for i in range(1, top) for j in range(1, top) for k in range(1, top)):
        out.setdefault(round(box(n, sides), 6), []).append("".join(map(str, n)))
    return sorted((e, sorted(s, reverse=True)) for e, s in out.items())


def below(r2):
    n = int(math.sqrt(r2)) + 1
    return sum(1 for i in range(1, n + 1) for j in range(1, n + 1) for k in range(1, n + 1) if i * i + j * j + k * k <= r2)


def mul(a, b):
    return [[sum(x * y for x, y in zip(r, k)) for k in zip(*b)] for r in a]


def act(m, v):
    return tuple(sum(x * y for x, y in zip(r, v)) for r in m)


def turn(axis, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return {"x": [[1, 0, 0], [0, c, -s], [0, s, c]], "y": [[c, 0, s], [0, 1, 0], [-s, 0, c]],
            "z": [[c, -s, 0], [s, c, 0], [0, 0, 1]]}[axis]


def between(a, b):
    """The angle in degrees of the single turn from the result a to the result b."""
    return math.degrees(math.acos((sum(x * y for r, s in zip(a, b) for x, y in zip(r, s)) - 1) / 2))


def flat(p, side=25, up=20):
    """The point p = (x, y, z) on the page: x comes to the front and left, y goes to the right, z goes up."""
    a, e = math.radians(side), math.radians(up)
    x, y, z = p
    return y * math.cos(a) - x * math.sin(a), z * math.cos(e) - (x * math.cos(a) + y * math.sin(a)) * math.sin(e)


def ball(theta, phi, r=1.0):
    t, f = math.radians(theta), math.radians(phi)
    return r * math.sin(t) * math.cos(f), r * math.sin(t) * math.sin(f), r * math.cos(t)


def chance(l, m):
    """The chance for L_x = m in the state with L_z = l."""
    return math.comb(2 * l, l + m) / 4 ** l


def legendre(nu, end=9.0, n=9000):
    """Points (angle in degrees, value) of the solution with m = 0, regular at the north pole: P'' = -nu(nu+1) P / cosh^2 s,
    with s = ln tan(angle / 2)."""
    s, p, q, d, out = -9.0, 1.0, 0.0, (end + 9.0) / n, []
    for i in range(n + 1):
        if i % 30 == 0:
            out.append((math.degrees(2 * math.atan(math.exp(s))), p))
        q -= d / 2 * nu * (nu + 1) * p / math.cosh(s) ** 2
        p += d * q
        s += d
        q -= d / 2 * nu * (nu + 1) * p / math.cosh(s) ** 2
    return out


assert near(unit(1), 0.376, 3) and near(3 * unit(1), 1.13, 2) and below(100) == 410 and below(900) == 13100
assert [f"{f / CO[0][1]:.3f}" for _, f in CO[1:5]] == ["2.000", "3.000", "4.000", "4.999"]
assert near(between(mul(turn("y", 30), turn("x", 30)), mul(turn("x", 30), turn("y", 30))), 15.4, 1)
assert all(abs(sum(chance(l, m) for m in range(-l, l + 1)) - 1) < 1e-12 for l in (1, 4, 20))
assert all(near(sum(m * m * chance(l, m) for m in range(-l, l + 1)), l / 2, 9) for l in (1, 4, 20))
assert abs(legendre(1)[-1][1] + 1) < 1e-3 and abs(legendre(2)[-1][1] - 1) < 1e-3
assert all(abs(p - math.cos(math.radians(t))) < 1e-4 for t, p in legendre(1))
