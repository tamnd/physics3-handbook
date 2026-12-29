"""Q2, Chapter 12: guesses for a box, for hydrogen, for helium and for the ion H2+.

Lengths are in units of the Bohr radius and energies in eV, if nothing else is said. EH is 2 E_R. gauss(al) is the mean
energy of exp(-al r^2) in hydrogen, helium(z) that of two electrons in clouds of the charge z around a nucleus with Z = 2,
as (motion, attraction, repulsion). HELIUM lists the guesses of tbl:vwk-helium. ion(R) gives (sum, difference, S), the
energies of the two mixtures at the distance R counted from a free atom, and EXACT the exact lowest level at some
distances, calculated in elliptic coordinates with 25 terms. smooth(pts, x) joins such points by a cubic.
Asserted: the numbers that the text prints.
"""

import math

from _q2_10 import near
from _q2_11 import tones

EH = 27.211386
ER = EH / 2
A0 = 0.0529177  # nm
HE = -79.005
HELIUM = [(0, -74.83), (1, -77.49), (2, -78.25), (2, -78.67), (3, -78.98), (6, -79.00)]
EXACT = [(0.8, 5.320), (1, 1.312), (1.25, -1.137), (1.5, -2.240), (1.75, -2.686), (2, -2.793), (2.25, -2.720), (2.5, -2.553),
         (3, -2.111), (3.5, -1.656), (4, -1.254), (5, -0.665), (6, -0.326), (7, -0.152), (8, -0.070)]


def gauss(al):
    return ER * (3 * al - 2 * math.sqrt(8 * al / math.pi))


def helium(z):
    return 2 * z * z * ER, -8 * z * ER, 1.25 * z * ER


def ion(r):
    e = math.exp(-r)
    s = e * (1 + r + r * r / 3)
    c, a = 1 / r - e * e * (1 + 1 / r), e * (1 + r)
    return EH * (1 / r - (c + a) / (1 + s)), EH * (1 / r - (c - a) / (1 - s)), s


def smooth(pts, x):
    """A cubic through the four points around x."""
    i = min(max(sum(p[0] <= x for p in pts) - 2, 0), len(pts) - 4)
    four, out = pts[i:i + 4], 0.0
    for j, (xj, yj) in enumerate(four):
        w = yj
        for k, (xk, _) in enumerate(four):
            if k != j:
                w *= (x - xk) / (xj - xk)
        out += w
    return out


AL = 8 / (9 * math.pi)
assert near(gauss(AL), -11.55, 0.005) and near(AL, 0.283, 5e-4)
assert near(sum(helium(2)), -74.83, 0.006) and near(sum(helium(27 / 16)), -77.49, 0.006)
assert near(ion(2.5)[0], -1.764, 1e-3) and near(ion(2.493)[0], -1.764, 1e-3) and near(ion(4)[1], 1.50, 0.005)
assert near(smooth(EXACT, 2.0), -2.793, 1e-9) and callable(tones)
