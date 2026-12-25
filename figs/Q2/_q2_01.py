"""Q2, Chapter 1: the numbers and the two-slit pattern that its figures share.

A, D and E are the slit width, the distance of the slit centres and the electron energy of Bach and others (2013), from
data/Q2/bach2013. LAM = h/p is the wavelength in pm and GAP = LAM/D the angle between two bright stripes in mrad.
one(t) is the count P_1 of one slit at the angle t (mrad), 1 at the centre (eq:itf-gap-intensity), and both(t, phi) the
count of two slits with the extra phase phi (eq:wfn-two-slit, eq:wfn-shifted). throw(n) gives n simulated electrons
over the five central stripes, by rejection, with a generator of its own and the fixed seed SEED. part(lo, hi) is the
probability of an interval of angles over the same five stripes (eq:wfn-interval).
Asserted: the numbers that the text prints.
"""

import math

H, ME, QE = 6.62607015e-34, 9.1093837139e-31, 1.602176634e-19       # SI, CODATA 2022
A, D, E = 62.0, 272.0, 600.0                                         # nm, nm, eV
LAM = H / math.sqrt(2 * ME * E * QE) * 1e12                          # pm
GAP = LAM / D                                                        # pm/nm = mrad
SEED = 2013


def one(t):
    u = math.pi * A * t / LAM
    return 1.0 if abs(u) < 1e-9 else (math.sin(u) / u) ** 2


def both(t, phi=0.0):
    return 4 * one(t) * math.cos(math.pi * t / GAP + phi / 2) ** 2


def area(f, lo, hi, n=4000):
    w = (hi - lo) / n
    return sum(f(lo + (i + 0.5) * w) for i in range(n)) * w


HALF_RANGE = 2.5 * GAP
WHOLE = area(both, -HALF_RANGE, HALF_RANGE)


def part(lo, hi):
    return area(both, lo, hi, 400) / WHOLE


def lot(seed):
    """A generator of numbers between 0 and 1, by the rule of Park and Miller."""
    s = [seed]

    def draw():
        s[0] = s[0] * 16807 % 2147483647
        return s[0] / 2147483647
    return draw


def throw(n):
    """n places (angle in mrad, height from 0 to 1) of simulated electrons."""
    rnd, out = lot(SEED), []
    while len(out) < n:
        t = (2 * rnd() - 1) * HALF_RANGE
        if 4 * rnd() < both(t):
            out.append((t, rnd()))
    return out


assert (f"{LAM:.2f}", f"{GAP:.4f}", f"{GAP / 2:.3f}", f"{HALF_RANGE:.3f}") == ("50.07", "0.1841", "0.092", "0.460")
assert [f"{both(t):.2f}" for t in (0, GAP / 4, GAP / 2)] == ["4.00", "1.98", "0.00"]
assert [f"{2 * one(t):.2f}" for t in (0, GAP / 4, GAP / 2)] == ["2.00", "1.98", "1.92"]
assert f"{4 / WHOLE:.2f}" == "3.00"
assert f"{part(-GAP / 20, GAP / 20):.4f}" == "0.0547" and f"{part(0.45 * GAP, 0.55 * GAP):.5f}" == "0.00043"
