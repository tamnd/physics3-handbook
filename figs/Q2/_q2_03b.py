"""Q2, Chapter 3, sections 5 to 9: the exponent G of a hill, alpha decays, packets at a barrier, the gap of the lab.

gamow(u, e, lo, hi) is eq:tnl-gamow for an electron and the hill u(x), summed from lo to hi. NUCLEI holds the 82 nuclei
of fig:tnl-opening: (Z, A) -> (Q in MeV, half-life for alpha decay in s), from AME2020 and NUBASE2020 (data/Q1). hill(z,
a) gives r_1, r_2, G and the computed half-life of eq:tnl-alpha-life with r_1 = R0 A_d^(1/3). Packet(u, a, s, x0) is a
packet with the width s in nm, the mean wave number of 1.0 eV and its middle at x0 at the time 0; density(x, t) takes nm
and fs. passed(d, lam) is the part of unpolarized light that crosses a gap of d nm at 45 degrees between two pieces of
crown glass, and gap(y) the air at y mm from the middle of the spot, with the weight of the prism (contact of Hertz).
Asserted: the numbers that the text prints.
"""

import cmath
import csv
import math
import os
import re

from _q2_02 import EPS
from _q2_03 import ONE

HC, E2, U, C, HBAR = 197.3269804, 1.4399645, 931.49410372, 2.99792458e23, 0.6582119569
R0 = 1.46


def gamow(u, e, lo, hi, n=20000):
    h = (hi - lo) / n
    return 2 * ONE * h * sum(math.sqrt(max(0.0, u(lo + (i + 0.5) * h) - e)) for i in range(n))


for b, g in ((0.25, "2.85"), (0.5, "5.69"), (1.0, "11.4")):
    assert f"{gamow(lambda x, b=b: 2 * (1 - x * x / b / b), 1.0, -b, b):.3g}" == g


def rows(path):
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../data/Q1", path), encoding="utf8") as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith("#")))


def nuclei():
    mass = {(int(r["Z"]), int(r["A"])): float(r["mass_excess_keV"]) for r in rows("ame2020/extract/ame2020.csv")}
    out = {}
    for r in rows("nubase2020/extract/nubase2020.csv"):
        z, a = int(r["Z"]), int(r["A"])
        share = re.search(r"(?:^|;)A=([0-9.]+)", r["decay_modes"])
        if z >= 84 and z % 2 == 0 and a % 2 == 0 and share and (z, a) in mass and (z - 2, a - 4) in mass:
            q = (mass[z, a] - mass[z - 2, a - 4] - mass[2, 4]) / 1000
            out[z, a] = (q, float(r["half_life_s"]) / (float(share[1]) / 100))
    return out


NUCLEI = nuclei()


def hill(z, a):
    q, m = NUCLEI[z, a][0], 4.0026 * (a - 4) / a * U
    r1, r2 = R0 * (a - 4) ** (1 / 3), 2 * (z - 2) * E2 / q
    b = math.acos(math.sqrt(r1 / r2))
    g = 2 * r2 * math.sqrt(2 * m * q) / HC * (b - math.sin(b) * math.cos(b))
    return r1, r2, g, math.log(2) * 2 * r1 / (math.sqrt(2 * q / m) * C) * math.exp(g)


MISS = {k: math.log10(hill(*k)[3] / t) for k, (_, t) in NUCLEI.items()}
TYPICAL = math.sqrt(sum(v * v for k, v in MISS.items() if k != (108, 264)) / 81)
assert len(NUCLEI) == 82 and f"{10 ** TYPICAL:.1f}" == "2.2"
assert max(MISS, key=lambda k: abs(MISS[k])) == (108, 264) and 3500 < 10 ** -MISS[108, 264] < 4500
assert sorted((abs(v), k) for k, v in MISS.items())[-2][1] == (84, 210) and f"{10 ** -MISS[84, 210]:.0f}" == "10"
for key, line in (((90, 232), "62.1 90.5 1.7e+18"), ((92, 238), "60.7 89.3 5.2e+17"), ((88, 226), "50.8 74.2 1.3e+11"),
                  ((84, 210), "43.7 62.7 1.3e+06"), ((84, 212), "26.4 33.6 2.3e-07")):
    _, r2, g, t = hill(*key)
    assert f"{r2:.1f} {g:.1f} {t:.2g}" == line, (key, r2, g, t)


def through(k, u, a):
    """psi for the incoming wave exp(ikx): the amplitude back, and the value behind at x = a."""
    q = cmath.sqrt(complex(k * k - u / EPS)) or 1e-9
    f = 1 / (cmath.cos(q * a) - 0.5j * (k / q + q / k) * cmath.sin(q * a))
    return f * 0.5j * (q / k - k / q) * cmath.sin(q * a), f, q


class Packet:
    def __init__(self, u, a, s, x0, n=600):
        self.a, k0, sk = a, ONE, 1 / (2 * s)
        self.waves, norm = [], 0.0
        for i in range(n):
            k = k0 + sk * (-6 + 12 * (i + 0.5) / n)
            if k > 0:
                g = math.exp(-((k - k0) / sk) ** 2 / 4)
                self.waves.append((k, g, *through(k, u, a)))
                norm += g * g
        self.dk = 12 * sk / n
        self.norm = 1 / math.sqrt(norm * self.dk * 2 * math.pi) * self.dk
        self.x0 = x0
        self.t = sum(g * g * abs(f) ** 2 for _, g, _, f, _ in self.waves) / norm
        self.before = sum(g * g * EPS * k * k for k, g, *_ in self.waves) / norm
        self.behind = sum((g * abs(f)) ** 2 * EPS * k * k for k, g, _, f, _ in self.waves) / norm / self.t

    def density(self, x, t):
        s = 0
        for k, g, b, f, q in self.waves:
            if x < 0:
                p = cmath.exp(1j * k * x) + b * cmath.exp(-1j * k * x)
            elif x > self.a:
                p = f * cmath.exp(1j * k * (x - self.a))
            else:
                p = f * (cmath.cos(q * (self.a - x)) - 1j * k / q * cmath.sin(q * (self.a - x)))
            s += g * p * cmath.exp(-1j * (k * self.x0 + EPS * k * k * t / HBAR))
        return abs(s * self.norm) ** 2


for args, line in (((2, 0.3, 1.5), "0.171 1.004 1.028"), ((2, 0.5, 1.5), "0.025 1.004 1.048"),
                   ((2, 1.0, 1.5), "0.00019 1.004 1.100"), ((2, 1.0, 1.0), "0.00028 1.010 1.265")):
    p = Packet(*args, -6)
    got = f"{p.t:.3g} {p.before:.3f} {p.behind:.3f}" if p.t > 0.01 else f"{p.t:.2g} {p.before:.3f} {p.behind:.3f}"
    assert got == line, (args, got)


def index(lam):
    x = (lam / 1000) ** 2
    return math.sqrt(1 + 1.03961212 * x / (x - 0.00600069867) + 0.231792344 * x / (x - 0.0200179144)
                     + 1.01046945 * x / (x - 103.560653))


def passed(d, lam):
    n = index(lam)
    kap, c1 = math.sqrt(n * n / 2 - 1), n / math.sqrt(2)
    sh = math.sinh(2 * math.pi / lam * kap * d) ** 2
    return sum(1 / (1 + (y1 / y2 + y2 / y1) ** 2 / 4 * sh) for y1, y2 in ((c1, kap), (n * n / c1, 1 / kap))) / 2


RL = 1000 * (index(550) - 1)
CONTACT = (3 * 0.192 * RL * 1e-3 / 4 / (82e9 / (1 - 0.206 ** 2) / 2)) ** (1 / 3) * 1e3


def gap(y):
    s = abs(y) / CONTACT
    if s <= 1:
        return 0.0
    return 1e6 * CONTACT ** 2 / math.pi / RL * (math.sqrt(s * s - 1) + (s * s - 2) * math.acos(1 / s))


def width(lam):
    lo, hi = 0.0, 3.0
    for _ in range(50):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if passed(gap(m), lam) > 0.5 else (lo, m)
    return 2 * lo


assert [f"{width(lam):.2f}" for lam in (460, 530, 625)] == ["0.81", "0.87", "0.94"]
assert f"{RL:.0f} {2 * CONTACT:.2f} {17.7 ** 2 / 2 / RL:.2f}" == "519 0.24 0.30"
