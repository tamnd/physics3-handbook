"""Q2, Chapter 11: boxes with a step or a bump, the stiff spring, the fine structure of hydrogen, and 2p in a magnetic field.

A floor is a list of (width in nm, height in eV) from the left wall to the right one. across(E, floor) is the wave at the
right wall, so its zeros are the levels. levels(floor, m) gives the lowest m levels in eV, state(floor, E, n) the wave at
n + 1 places. spring(b, m) gives the level m = 0 or 1 of p^2/2 + x^2/2 + b x^4, and TERMS the coefficients of its series.
depth(n, x) is the shift -A/n^3 (x - 3/4n) of the fine structure in 1/cm. PARTS are the seven parts of the red line.
split(B) gives the six levels of 2p in ueV. tones(...) paints a density as nested areas, darker for more.
Asserted: the numbers that the text prints.
"""

import math
from fractions import Fraction

from _q2_10 import near
from phb.figlib import physics as ph

HB = 0.0380998  # hbar^2 / 2m of the electron, eV nm^2
E1 = HB * math.pi ** 2  # the lowest level of a box of 1 nm
RH, FINE = 109677.5834, 5.8405  # 1/cm: the Rydberg constant of hydrogen, and alpha^2 times it
A_FINE = 724.13  # alpha^2 E_R in ueV, for hydrogen
XI, MU = 30.2, 57.88  # 2p in hydrogen: the coupling in ueV, and the magneton in ueV/T


def solve(f, a, b, n=60):
    up = f(a) > 0
    for _ in range(n):
        h = (a + b) / 2
        a, b = (h, b) if (f(h) > 0) == up else (a, h)
    return (a + b) / 2


def go(u, v, e, w, height):
    """The wave (value, slope) after a piece of floor of the width w."""
    q = (e - height) / HB
    k = math.sqrt(abs(q))
    if k * w < 1e-9:
        return u + v * w, v
    c, s = (math.cos(k * w), math.sin(k * w)) if q > 0 else (math.cosh(k * w), math.sinh(k * w))
    return u * c + v * s / k, v * c - (k if q > 0 else -k) * u * s


def across(e, floor):
    u, v = 0.0, 1.0
    for w, height in floor:
        u, v = go(u, v, e, w, height)
    return u


def levels(floor, m):
    size = sum(w for w, _ in floor)
    out, e, step = [], 1e-6, E1 / size ** 2 / 25
    while len(out) < m:
        if across(e, floor) * across(e + step, floor) < 0:
            out.append(solve(lambda x: across(x, floor), e, e + step))
        e += step
    return out


def state(floor, e, n=400):
    size, edges = sum(w for w, _ in floor), [0.0]
    for w, _ in floor:
        edges.append(edges[-1] + w)
    out = []
    for i in range(n + 1):
        x, (u, v) = size * i / n, (0.0, 1.0)
        for (w, height), a in zip(floor, edges):
            if x > a:
                u, v = go(u, v, e, min(w, x - a), height)
        out.append(u)
    norm = math.sqrt(sum(u * u for u in out) * size / n)
    return [u / norm for u in out]


def spring(b, m):
    """The level m of p^2/2 + x^2/2 + b x^4, by steps of Numerov outward from the middle."""
    h, n = 0.01, 550

    def end(e):
        f = [1 + h * h / 12 * 2 * (e - x * x / 2 - b * x ** 4) for x in (h * i for i in range(n + 1))]
        u = [1.0, (12 - 10 * f[0]) / (2 * f[1])] if m == 0 else [0.0, h]
        for i in range(1, n):
            u.append(((12 - 10 * f[i]) * u[i] - f[i - 1] * u[i - 1]) / f[i + 1])
            if abs(u[-1]) > 1e6:
                break
        return u[-1]
    return solve(end, 0.3 + m, 0.9 + 1.7 * m, 45)


def series(top):
    """The exact coefficients of the lowest level of the stiff spring, by the recursion of Bender and Wu."""
    e, a = [Fraction(1, 2)], [[Fraction(1)]]
    for k in range(1, top + 1):
        c = [Fraction(0)] * (2 * k + 2)
        for j in range(2 * k, 0, -1):
            s = Fraction((2 * j + 2) * (2 * j + 1), 2) * c[j + 1]
            if 0 <= j - 2 < len(a[k - 1]):
                s -= a[k - 1][j - 2]
            s += sum(e[i] * a[k - i][j] for i in range(1, k) if j < len(a[k - i]))
            c[j] = s / (2 * j)
        e.append(-c[1])
        a.append(c[:2 * k + 1])
    return e


TERMS = series(40)


def term(k, b):
    return abs(float(TERMS[k])) * b ** k


def depth(n, x):
    return -FINE / n ** 3 * (x - 3 / (4 * n))


def level(n, j):
    """The level with the fine structure, in 1/cm below the free electron."""
    return -RH / n ** 2 + depth(n, 1 / (j + 0.5))


def wave(low, up):
    """The wavelength in vacuum, nm, of the step between two levels (n, j)."""
    return 1e7 / (level(*up) - level(*low))


BOHR = 1e7 / (RH * 5 / 36)
# lower and upper state (l, j), and the strength: the number of states above times the rate, in 10^7 per second
PARTS = [((1, 1.5), (2, 2.5), 646.5 * 9 / 15 / 10), ((1, 0.5), (2, 1.5), 646.5 * 5 / 15 / 10), ((1, 1.5), (2, 1.5), 646.5 / 15 / 10),
         ((0, 0.5), (1, 1.5), 134.7 * 2 / 3 / 10), ((0, 0.5), (1, 0.5), 134.7 / 3 / 10),
         ((1, 1.5), (0, 0.5), 12.6 * 2 / 3 / 10), ((1, 0.5), (0, 0.5), 12.6 / 3 / 10)]
LINES = [(wave((2, a[1]), (3, b[1])), s) for a, b, s in PARTS]
HEAT = BOHR * math.sqrt(1.380649e-23 * 300 / (1.67353e-27 * 2.99792458e8 ** 2))  # nm, the blur at 300 K


def light(x, width):
    """The light at the wavelength x, when each part is a bell curve of this width (the highest part alone is 1)."""
    return sum(s * math.exp(-0.5 * ((x - w) / width) ** 2) for w, s in LINES) / LINES[0][1]


def split(b):
    """The levels of 2p: the straight pair m_j = 3/2 and -3/2, then (lower, upper) for m_j = 1/2 and -1/2, in ueV."""
    f = MU * b
    out = {1.5: XI / 2 + 2 * f, -1.5: XI / 2 - 2 * f}
    for s in (1, -1):   # m_l = s with the spin against it, and m_l = 0 with the spin along s
        p, q, w = -XI / 2, s * f, XI / math.sqrt(2)
        r = math.sqrt((p - q) ** 2 / 4 + w * w)
        out[s * 0.5] = ((p + q) / 2 - r, (p + q) / 2 + r)
    return out


def tones(c, rho, box, steps, n=120):
    """Paint rho in the box (x0, x1, y0, y1): steps is a list of (level, colour, k), from the outside to the inside."""
    for at, color, k in steps:
        for p in ph.contour(rho, box, at, n):
            if len(p) > 3:
                c.region(p, color=color, k=k, edge=None)


STEP = [(0.5, 0.0), (0.5, 0.2)]
for _e, _v in zip(levels(STEP, 3), (0.4694, 1.6091, 3.4835)):
    assert near(_e, _v, 6e-5), (_e, _v)
_u = state([(0.5, 0.0), (0.5, 1.0)], levels([(0.5, 0.0), (0.5, 1.0)], 1)[0])
assert near(sum(x * x for x in _u[:200]) / 400, 0.77, 0.006)
for _e, _v, _n in zip(levels([(0.45, 0.0), (0.1, 0.2), (0.45, 0.0)], 3), (38.9, 1.3, 37.3), (1, 2, 3)):
    assert near(1000 * (_e - E1 * _n * _n), _v, 0.06), (_e, _v)
assert near(spring(0.1, 0), 0.5591, 6e-5) and near(spring(0.01, 0), 0.507256, 2e-6), (spring(0.1, 0), spring(0.01, 0))
assert near(spring(0.1, 1), 1.7695, 1e-4), spring(0.1, 1)
assert TERMS[3:6] == [Fraction(333, 16), Fraction(-30885, 128), Fraction(916731, 256)]
assert near(LINES[0][0], 656.46647, 2e-5) and near(LINES[1][0], 656.45226, 2e-5), LINES[:2]
assert near(split(0)[0.5][0], -XI, 1e-9) and near(split(0)[-0.5][1], XI / 2, 1e-9)
