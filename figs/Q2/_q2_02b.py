"""Q2, Chapter 2, sections 6 to 9: the grid, the double well, the layers of gallium arsenide and the lab.

Energies in eV, lengths in nm (the lab: Hz and m). below(e, u, eps) and rung(n, u, eps, lo, hi) are Below and Level of
examples/Q2/wells. Double(b, pair) solves two wells of 0.5 nm and 10 eV with a barrier of the width b by joining sine,
cosh or sinh and tail at the edges: even, odd are the energies of the pair, psi(x, odd) a normalized state. layer(L)
gives the levels of the electron and of the hole in GaAs (masses 0.067 and 0.38, depths 0.155 and 0.095 eV), and
photons(L) the energies of eq:sst-photon in meV. sound(f, d) is the pressure at the closed far end of one pipe (d = 0)
or of two pipes joined by a hole of the diameter d, with losses in the air (the model of tbl:sst-lab).
Asserted: the numbers that the text prints.
"""

import cmath
import math
import sys

sys.path.insert(0, "figs/Q2")
from _q2_02 import EPS, HPL, bisect, radius, zeros  # noqa: E402


def below(e, u, eps):
    n, last, psi = 0, 0.0, 1.0
    for uj in u:
        nxt = (2 + (uj - e) / eps) * psi - last
        n += (nxt < 0) != (psi < 0)
        last, psi = psi, nxt
        if abs(psi) > 1e200:
            last, psi = last * 1e-200, psi * 1e-200
    return n


def rung(n, u, eps, lo=0.0, hi=10.0):
    return bisect(lambda e: n - 0.5 - below(e, u, eps), lo, hi)


class Double:
    A, U = 0.5, 10.0

    def __init__(self, b, pair=1):
        one = self.U * (zeros(radius(self.U, self.A))[pair - 1] / radius(self.U, self.A)) ** 2
        self.b, self.one = b, one
        up = -1 if pair % 2 else 1                    # the sign of the mismatch below the level
        self.even = bisect(lambda e: -up * self.miss(e, False), one - (0.4 if pair == 1 else 0.7), one)
        self.odd = bisect(lambda e: -up * self.miss(e, True), one, one + (0.4 if pair == 1 else 0.7))
        self.split = self.odd - self.even
        self.norm = {}

    def inner(self, e, odd):
        k, q = math.sqrt(e / EPS), math.sqrt((self.U - e) / EPS)
        c, s = math.cosh(q * self.b / 2), math.sinh(q * self.b / 2)
        return k, q, (s, q * c) if odd else (c, q * s)

    def miss(self, e, odd):
        k, q, (v, d) = self.inner(e, odd)
        t = k * self.A
        return -v * k * math.sin(t) + d * math.cos(t) + q * (v * math.cos(t) + d / k * math.sin(t))

    def raw(self, x, odd):
        e = self.odd if odd else self.even
        k, q, (v, d) = self.inner(e, odd)
        r, s = abs(x) - self.b / 2, -1 if odd and x < 0 else 1
        if r < 0:
            return math.sinh(q * x) if odd else math.cosh(q * x)
        t = k * min(r, self.A)
        y = v * math.cos(t) + d / k * math.sin(t)
        return s * y * math.exp(-q * max(0.0, r - self.A))

    def psi(self, x, odd=False):
        if odd not in self.norm:
            w = self.b / 2 + self.A + 1.0
            total = sum(self.raw(-w + 2 * w * i / 4000, odd) ** 2 for i in range(4001)) * w / 2000
            self.norm[odd] = 1 / math.sqrt(total)
        return self.norm[odd] * self.raw(x, odd)


PAIRS = {b: Double(b) for b in (0.1, 0.2, 0.3, 0.4, 0.5)}
assert [f"{p.even:.4f} {p.odd:.4f} {p.split:.4f}" for b, p in PAIRS.items() if b < 0.45] == [
    "0.8750 1.0299 0.1549", "0.9442 0.9771 0.0329", "0.9575 0.9646 0.0071", "0.9603 0.9618 0.0015"]
assert f"{HPL / 2 / PAIRS[0.3].split:.0f}" == "293" and f"{HPL / 2 / PAIRS[0.1].split:.1f}" == "13.3"


def layer(length):
    out = []
    for m, u0 in ((0.067, 0.155), (0.38, 0.095)):
        z0 = radius(u0, length) * math.sqrt(m)
        out.append([u0 * (z / z0) ** 2 for z in zeros(z0)])
    return out


def photons(length):
    return [1000 * (1.519 + e + h) for e, h in zip(*layer(length))]


assert [f"{e:.0f}" for e in photons(14)] == ["1540", "1602", "1692"]
assert [f"{e:.0f}" for e in photons(21)] == ["1530", "1562", "1615", "1682"]
assert f"{1000 * layer(10)[0][0]:.1f}" == "28.8"

# the speed of sound, the length and the inner radius of a pipe, the thickness of a washer
V, PIPE, BORE, DISC = 343.2, 0.300, 0.0182, 0.0015


def plug(d):
    return DISC + 0.85 * d * (1 - 1.25 * d / 2 / BORE)


def sound(f, d=0.0):
    k, s = 2 * math.pi * f / V - 0.075j, math.pi * BORE ** 2
    c, t = cmath.cos(k * PIPE), cmath.sin(k * PIPE)
    if not d:
        return abs(1 / t)
    z = 1j * 2 * math.pi * f / V * plug(d) * s / (math.pi * d * d / 4) * (1 - 0.02j)
    return abs(1 / (2 * c * t + 1j * z * t * t))


def peaks(d):
    v = [sound(500 + i / 2, d) for i in range(601)]
    return [500 + i / 2 for i in range(1, 600) if v[i - 1] < v[i] >= v[i + 1]]
