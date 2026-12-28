"""Q2, Chapter 3: steps, barriers and the waves that meet them, for the figures of the chapter.

Energies in eV, lengths in nm, for an electron unless a mass is given (in electron masses). Walls(e, pieces, right) is
the state of a particle that comes from the left, where U = 0, with the energy e. pieces is a list of (U, width) from
x = 0 to the right, and right is the constant U behind the last piece. psi(x) is the wave for an incoming wave of the
amplitude 1, back is B/A, r and t are the probabilities R and T. The solution starts behind the last piece, where only
one wave runs, and goes back to the front edge, as in der:tnl-barrier. thick(e, u, a) is eq:tnl-thick and
smooth(e, u, w) is the exact R of a smooth step that rises from 10 % to 90 % over the length w.
Asserted: the numbers that the text prints.
"""

import cmath
import math

from _q2_02 import EPS

ONE = 1 / math.sqrt(EPS)                                             # sqrt(2 m_e x 1 eV)/hbar in 1/nm
assert f"{ONE:.4f}" == "5.1232"


class Walls:
    def __init__(self, e, pieces=(), right=0.0, mass=1.0):
        eps = EPS / mass
        self.k = math.sqrt(e / eps)
        self.out = cmath.sqrt(complex((e - right) / eps))
        self.pieces, x = [], sum(w for _, w in pieces)
        self.end, p, d = x, 1 + 0j, 1j * self.out
        for u, w in reversed(pieces):
            q = cmath.sqrt(complex((e - u) / eps)) or 1e-9
            self.pieces.append((x - w, x, q, p, d))
            p, d = p * cmath.cos(q * w) - d / q * cmath.sin(q * w), d * cmath.cos(q * w) + p * q * cmath.sin(q * w)
            x -= w
        self.a = (p + d / (1j * self.k)) / 2
        self.back = (p - d / (1j * self.k)) / 2 / self.a
        self.r = abs(self.back) ** 2
        self.t = self.out.real / self.k / abs(self.a) ** 2
        assert abs(self.r + self.t - 1) < 1e-6

    def psi(self, x):
        if x < 0:
            return cmath.exp(1j * self.k * x) + self.back * cmath.exp(-1j * self.k * x)
        for lo, hi, q, p, d in self.pieces:
            if lo <= x < hi:
                return (p * cmath.cos(q * (hi - x)) - d / q * cmath.sin(q * (hi - x))) / self.a
        return cmath.exp(1j * self.out * (x - self.end)) / self.a

    def density(self, x):
        return abs(self.psi(x)) ** 2


def thick(e, u, a):
    return 16 * e / u * (1 - e / u) * math.exp(-2 * a * math.sqrt((u - e) / EPS))


def smooth(e, u, w):
    s, k1, k2 = math.pi * w / (2 * math.log(9)), math.sqrt(e / EPS), math.sqrt((e - u) / EPS)
    return (math.sinh((k1 - k2) * s) / math.sinh((k1 + k2) * s)) ** 2


STEP = Walls(1.5, right=1.0)
assert (f"{STEP.r:.3f}", f"{STEP.t:.3f}", f"{abs(1 + STEP.back) ** 2:.2f}") == ("0.072", "0.928", "1.61")
assert (f"{Walls(0.1, right=-10).r:.2f}", f"{Walls(1.0, right=-10).r:.2f}") == ("0.67", "0.29")
assert f"{2 * math.pi / ONE / math.sqrt(1.5):.2f} {2 * math.pi / ONE / math.sqrt(0.5):.2f}" == "1.00 1.73"
assert [f"{smooth(1.5, 1.0, w):.2g}" for w in (0.1, 0.5, 1.0)] == ["0.062", "0.0041", "3e-05"]
assert [f"{Walls(1.0, [(2.0, a)]).t:.3g}" for a in (0.1, 0.3, 0.5, 1.0)] == ["0.777", "0.169", "0.0235", "0.000142"]
assert [f"{thick(1.0, 2.0, a):.3g}" for a in (0.1, 0.3, 0.5, 1.0)] == ["1.44", "0.185", "0.0238", "0.000142"]
