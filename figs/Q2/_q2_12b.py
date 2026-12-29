"""Q2, Chapter 12, second half: the WKB wave, soft walls, neutrons over a mirror and tunnelling edges.

HB is hbar^2/2m of an electron in eV nm^2 and KE the wave number at 1 eV in 1/nm. airy(s) is the Airy function by its
power series (good between -10 and 4). ZEROS are its first zeros, counted downward. march solves y'' = -q(x) y by the
rule of Runge and Kutta. Z0 (in micrometres) and E0 (in peV) are the length and the energy of a neutron on the Earth,
height(n) is the WKB rule for its bounces. COUNTS is tbl:vwk-counts, as (h, rate, error) with the background BG.
Asserted: the numbers that the text prints.
"""

import cmath
import math

from _q2_10 import near

HB = 0.0380998
KE = 1 / math.sqrt(HB)
ZEROS = (2.33811, 4.08795, 5.52056, 6.78671, 7.94413)
Z0, E0 = 5.868, 0.6016
BG = 0.6
COUNTS = [(9.0, 0.3, 0.7), (10.3, 0.5, 0.7), (11.4, 0.3, 0.7), (12.4, 0.9, 0.7), (13.5, 1.0, 0.7), (14.5, 2.0, 0.7),
          (15.5, 3.1, 0.7), (16.5, 5.6, 0.7), (17.5, 8.4, 0.7), (18.5, 13.2, 0.7), (19.4, 17.5, 0.9), (20.4, 19.4, 0.9),
          (21.3, 25.9, 1.1), (22.3, 26.7, 1.1), (23.3, 30.3, 1.1), (24.2, 34.1, 1.2), (25.1, 40.0, 1.3), (26.0, 46.0, 1.4),
          (27.0, 51.4, 1.5), (28.0, 53.8, 1.5), (28.9, 57.2, 1.5), (29.8, 62.3, 1.6)]


def airy(s):
    a, b, fa, fb, k = 1.0, s, 1.0, s, 0
    while abs(a) + abs(b) > 1e-17 or k < 6:
        a *= s ** 3 / ((3 * k + 2) * (3 * k + 3))
        b *= s ** 3 / ((3 * k + 3) * (3 * k + 4))
        fa, fb, k = fa + a, fb + b, k + 1
    return 0.355028053887817 * fa - 0.258819403792807 * fb


def march(q, x0, x1, y, d, n):
    """y'' = -q(x) y from x0 to x1 in n steps: the list of (x, y)."""
    h, x, out = (x1 - x0) / n, x0, [(x0, y)]
    for i in range(n):
        q0, qm, q1 = q(x), q(x + h / 2), q(x + h)
        a1, b1 = d, -q0 * y
        a2, b2 = d + h / 2 * b1, -qm * (y + h / 2 * a1)
        a3, b3 = d + h / 2 * b2, -qm * (y + h / 2 * a2)
        a4, b4 = d + h * b3, -q1 * (y + h * a3)
        y, d, x = y + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4), d + h / 6 * (b1 + 2 * b2 + 2 * b3 + b4), x0 + (i + 1) * h
        out.append((x, y))
    return out


def running(kin, x0, x1, n=4000):
    """The wave of an electron that runs to the right with the kinetic energy kin(x) in eV: the list of (x, psi) from
    x0 to x1, with the height 1 at x0. It is solved backward from a pure wave at x1."""
    k = math.sqrt(kin(x1) / HB)
    pts = march(lambda x: kin(x) / HB, x1, x0, 1 + 0j, 1j * k, n)[::-1]
    a = abs(pts[0][1])
    turn = cmath.exp(-1j * cmath.phase(pts[0][1])) / a
    return [(x, y * turn) for x, y in pts]


def height(n):
    return 16.5 * (n - 0.25) ** (2 / 3)


def bounce(n):
    """The density of the neutron in the state n against the height z in micrometres, per micrometre."""
    a, step = ZEROS[n - 1], 0.02
    norm = sum(airy(i * step - a) ** 2 for i in range(1, int((a + 4) / step))) * step * Z0
    return lambda z: airy(min(z / Z0 - a, 4)) ** 2 / norm


assert all(abs(airy(-z)) < 1e-5 for z in ZEROS) and near(airy(1), 0.13529, 1e-5) and near(airy(-1.01879), 0.53566, 1e-5)
assert all(near(height(n), h, 0.05) for n, h in ((1, 13.6), (2, 24.0), (3, 32.4), (4, 39.8)))
assert near(ZEROS[0] * Z0, 13.7, 0.03) and near(ZEROS[1] * Z0, 24.0, 0.03) and near(E0 / Z0, 0.1025, 1e-4)
