"""Q2, Chapter 5: the states of one photon, for the figures of the chapter.

A state is a pair of complex numbers, its components along H and V. ket(t) is a photon whose direction makes t degrees
with H, CP and CM the two circular states, inner(u, v) the bracket of u and v, passes(f, s) the chance that a photon in
the state s passes a film that lets f through. turned(s, b) gives the components of s in a basis turned by b degrees.
grey(i) is the share of white in the grey that a screen needs for a brightness i, and film() draws one film as a sheet
with its axis. overlap(p, q) is the common part of two convex shapes.
Asserted: the numbers that the text prints. The clicks and counts of this chapter are simulated with a fixed seed.
"""

import cmath
import math

from phb.figlib import style

R2 = math.sqrt(0.5)
CP, CM = (R2, 1j * R2), (R2, -1j * R2)


def ket(t):
    return math.cos(math.radians(t)), math.sin(math.radians(t))


def inner(u, v):
    return sum(complex(a).conjugate() * b for a, b in zip(u, v))


def passes(f, s):
    return abs(inner(f, s)) ** 2


def turned(s, b):
    return inner(ket(b), s), inner(ket(b + 90), s)


def act(m, s):
    return tuple(sum(a * b for a, b in zip(row, s)) for row in m)


def crystal(t):
    c, s = math.cos(math.radians(2 * t)), math.sin(math.radians(2 * t))
    return (c, s), (s, -c)


def row(angles):
    """The share of the light behind the first film that passes all others."""
    out = 1.0
    for p, q in zip(angles, angles[1:]):
        out *= passes(ket(q), ket(p))
    return out


def grey(i):
    return i ** (1 / 2.2)


def overlap(p, q):
    """The part of the convex shape p inside the convex shape q; both go round anticlockwise."""
    out = list(p)
    for a, b in zip(q, q[1:] + q[:1]):
        def side(s):
            return (b[0] - a[0]) * (s[1] - a[1]) - (b[1] - a[1]) * (s[0] - a[0])
        old, out = out, []
        for s, t in zip(old, old[1:] + old[:1]):
            u, v = side(s), side(t)
            if u >= 0:
                out.append(s)
            if u * v < 0:
                w = u / (u - v)
                out.append((s[0] + w * (t[0] - s[0]), s[1] + w * (t[1] - s[1])))
        if not out:
            return []
    return out


def strip(t, length, width):
    c, s = ket(t)
    return [(x * c - y * s, x * s + y * c) for x, y in ((-length, -width), (length, -width), (length, width), (-length, width))]


def film(c, x, t, r=0.62, name=None):
    """A film at the place x of a beam, seen a little from the side: an ellipse with its axis as a line."""
    k = 0.42
    c.region([(x + k * r * math.cos(a / 20 * math.pi), r * math.sin(a / 20 * math.pi)) for a in range(40)], color="muted",
             k=0.82, edge="ink")
    u, v = ket(t)
    c.segment((x - 0.8 * k * r * u, -0.8 * r * v), (x + 0.8 * k * r * u, 0.8 * r * v), color="ink", width=style.CURVE)
    if name:
        c.label((x, -r), name, pos="below", size="footnotesize", gap=4)


def third(t):
    return row([0, t, 90])


def near(a, b, d):
    return abs(a - b) < 0.5 * 10 ** -d


HC = 6.62607015e-34 * 299792458
assert near(1e-3 * 650e-9 / HC / 1e15, 3.3, 1)
assert near(third(45), 0.25, 3) and near(third(20), 0.103, 3) and third(0) < 1e-30
assert all(near(third(t), math.sin(math.radians(2 * t)) ** 2 / 4, 12) for t in range(0, 91, 7))
assert near(row(range(0, 91, 10)), 0.759, 3) and near(row(range(0, 91)), 0.973, 3) and near(row([0, 45, 90]), 0.25, 9)
assert near(math.sqrt(1000 * 0.75 * 0.25), 13.7, 1)
S = turned((0.6, 0.8), 45)
assert near(S[0].real, 0.990, 3) and near(S[1].real, 0.141, 3) and near(math.degrees(math.atan2(0.8, 0.6)), 53.13, 2)
assert all(near(passes(ket(t), CP), 0.5, 12) for t in range(0, 180, 11)) and abs(inner(CP, CM)) < 1e-12
Z = inner((R2, 1j * R2), (0.6, 0.8j))
assert near(Z.real, 0.990, 3) and near((R2 * 0.6 + 1j * R2 * 0.8j).real, -0.141, 3)
M = crystal(math.degrees(math.acos(0.6)) / 2)
assert near(M[0][0], 0.6, 9) and near(M[0][1], 0.8, 9) and near(math.degrees(math.acos(0.6)) / 2, 26.57, 2)
E1, E2 = (2 / math.sqrt(5), 1 / math.sqrt(5)), (-1 / math.sqrt(5), 2 / math.sqrt(5))
assert all(near(a, b, 9) for a, b in zip(act(M, E1), E1)) and all(near(a, -b, 9) for a, b in zip(act(M, E2), E2))
assert near(passes(E1, (1, 0)), 0.8, 9)
TURN = ((0, -1j), (1j, 0))
assert all(abs(a - b) < 1e-12 for a, b in zip(act(TURN, CP), CP)) and all(abs(a + b) < 1e-12 for a, b in zip(act(TURN, CM), CM))
assert cmath.isclose(inner(ket(37), CP), cmath.exp(1j * math.radians(37)) * R2)
