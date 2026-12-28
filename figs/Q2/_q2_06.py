"""Q2, Chapter 6: the numbers that the figures of the chapter share.

BEAM holds the widths of the C70 beam of Nairz, Arndt and Zeilinger (2002), from data/Q2/nairz2002: slit in um, full
width at half maximum in um, its error. waves(a) and balls(a) give the same width for a slit a as a calculation with
waves and as a shadow. Both use the dimensions of the paper: a first slit of 10 um, 1.13 m to the second slit, 1.33 m
to the detector, a detector of 13.5 um. For the waves the intensity behind the second slit is that of a point source
(Fresnel), averaged over the first slit and over speeds around 200 m/s with a spread of 0.6.
sharp(u, v) is the tables' product, comm(a, b) the commutator, and split(m, s) the mean value and the spread of m in s.
PAIR(phi) is the photon (cos 30, exp(i phi) sin 30). STATES holds eight wave functions with their product of spreads.
Asserted: the numbers that the text prints.
"""

import csv
import math
import os

import numpy as np

HBAR, H, U = 1.054571817e-34, 6.62607015e-34, 1.66053907e-27
MASS = 840 * U
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "Q2", "nairz2002", "extract")
with open(os.path.join(ROOT, "beam.csv")) as fh:
    BEAM = [tuple(float(v) for v in r) for r in csv.reader(fh) if r and r[0][0].isdigit()]


def near(a, b, d):
    return abs(a - b) < 0.5 * 10 ** -d


L1, L2, S1, DET = 1.13, 1.33, 10.0, 13.5
MAG = 1 + L2 / L1


def _fresnel():
    x = np.linspace(0, 60, 60001)
    m = (x[1:] + x[:-1]) / 2
    return x, *(np.concatenate(([0], np.cumsum(f(math.pi * m * m / 2)) * (x[1] - x[0]))) for f in (np.cos, np.sin))


def _seen(xs, raw):
    """Full width at half maximum behind the first slit and the detector."""
    d = xs[1] - xs[0]
    b, s = S1 * L2 / L1 / 2, DET / 2.3548
    tot = np.concatenate(([0], np.cumsum((raw[1:] + raw[:-1]) / 2) * d))
    flat = np.interp(xs + b, xs, tot) - np.interp(xs - b, xs, tot)
    k = np.exp(-np.arange(-round(4 * s / d), round(4 * s / d) + 1) ** 2 * d * d / 2 / s / s)
    out = np.convolve(flat, k, "same")
    half = out[len(xs) // 2] / 2
    i = len(xs) // 2 + int(np.argmax(out[len(xs) // 2:] < half))
    return 2 * float(np.interp(half, [out[i], out[i - 1]], [xs[i], xs[i - 1]]))


XS = np.arange(-1600, 1601) * 0.1


def balls(a):
    return _seen(XS, np.clip((a * MAG / 2 - np.abs(XS)) / 0.1 + 0.5, 0, 1))


def waves(a):
    x, c, s = _fresnel()
    raw = 0
    for z in np.linspace(-1.8, 1.8, 9):
        lam = H / (MASS * 200 * (1 + 0.6 / 2.3548 * z)) * 1e6
        k = math.sqrt(2 * MAG / (lam * L2 * 1e6))
        u, v = (XS / MAG - a / 2) * k, (XS / MAG + a / 2) * k
        part = [np.sign(v) * np.interp(np.abs(v), x, t) - np.sign(u) * np.interp(np.abs(u), x, t) for t in (c, s)]
        raw = raw + math.exp(-z * z / 2) * (part[0] ** 2 + part[1] ** 2)
    return _seen(XS, raw)


def mul(a, b):
    return [[sum(x * y for x, y in zip(r, k)) for k in zip(*b)] for r in a]


def comm(a, b):
    return [[x - y for x, y in zip(r, s)] for r, s in zip(mul(a, b), mul(b, a))]


def act(m, s):
    return [sum(x * y for x, y in zip(r, s)) for r in m]


def mean(m, s):
    return sum(complex(x).conjugate() * y for x, y in zip(s, act(m, s)))


def split(m, s):
    a = mean(m, s).real
    return a, math.sqrt(max(sum(abs(y - a * x) ** 2 for x, y in zip(s, act(m, s))), 0))


A, B, C = [[1, 0], [0, -1]], [[0, 1], [1, 0]], [[0, -1j], [1j, 0]]


def pair(phi):
    t = math.radians(phi)
    return math.sqrt(0.75), 0.5 * complex(math.cos(t), math.sin(t))


def product(phi):
    return split(A, pair(phi))[1] * split(B, pair(phi))[1]


def limit(phi):
    return abs(mean(comm(A, B), pair(phi))) / 2


def box(n):
    return math.sqrt((n * math.pi) ** 2 / 12 - 0.5)


HALF = math.pi / 2
STATES = [  # name, function, half the width to draw, product of the spreads in hbar
    (r"e^{-x^2}", lambda x: math.exp(-x * x), 2.4, 0.5),
    (r"\frac{1}{\cosh x}", lambda x: 1 / math.cosh(x), 4.2, math.pi / 6),
    (r"\cos x", lambda x: math.cos(x) if abs(x) < HALF else 0, 1.9, box(1)),
    (r"1 - x^2", lambda x: max(1 - x * x, 0), 1.25, math.sqrt(5 / 14)),
    (r"e^{-\lvert x\rvert}", lambda x: math.exp(-abs(x)), 4.0, math.sqrt(0.5)),
    (r"x\,e^{-x^2}", lambda x: x * math.exp(-x * x) * math.sqrt(2 * math.e), 2.6, 1.5),
    (r"\sin 2x", lambda x: math.sin(2 * x) if abs(x) < HALF else 0, 1.9, box(2)),
    (r"\cos 3x", lambda x: -math.cos(3 * x) if abs(x) < HALF else 0, 1.9, box(3)),
]


def spreads(f, w, n=60000):
    """The product of the spreads of a real even or odd function, by sums."""
    d = 2 * w / n
    xs = [-w + (i + 0.5) * d for i in range(n)]
    v = [f(x) for x in xs]
    s = sum(y * y for y in v)
    return math.sqrt(sum(x * x * y * y for x, y in zip(xs, v)) / s * sum(((q - p) / d) ** 2 for p, q in zip(v, v[1:])) / s)


assert min(BEAM, key=lambda r: r[1])[0] == 1.371 and near(BEAM[0][1], 42, 0) and near(BEAM[-1][1], 40.1, 1)
assert near(BEAM[8][0], 7.6, 1) and near(BEAM[8][1], 20.4, 1)
assert near(H / (MASS * 200) * 1e12, 2.4, 1)
assert comm(A, B) == [[0, 2], [-2, 0]] and all(near(abs(x - 2j * y), 0, 9) for r, s in zip(comm(A, B), C) for x, y in zip(r, s))
assert near(product(60), 0.781, 3) and near(limit(60), 0.750, 3) and near(product(0), 0.433, 3) and limit(0) < 1e-12
assert near(product(90), limit(90), 9) and near(limit(90), 0.866, 3)
assert [f"{s[3]:.3f}" for s in STATES] == ["0.500", "0.524", "0.568", "0.598", "0.707", "1.500", "1.670", "2.627"]
