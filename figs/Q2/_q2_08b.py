"""Q2, Chapter 8, sections 6 to 10: orbitals as cuts, dots and surfaces, momenta, and the measured lines of hydrogen.

band(n, l, i, part) gives for a radial lobe i of R the interval of rho in which |R| is above part. cut(p, n, l, at, k) paints
psi for m_l = 0 in the x-z plane, k is the length of a on the page: three tones for each sign. reach(n, l, c) is the largest
distance at which |psi| is above c times its largest value. LINES are the lines of the tables of NIST, with the wavelength in
vacuum (Edlen 1966), level(m, n, wave) is the depth of the level m that one line gives. Lengths are in units of a.
Asserted: the numbers that the text prints.
"""

import csv
import math
import os
import random

from _q2_07b import theta, zeros
from _q2_08 import near, radial, throw

HERE = os.path.dirname(os.path.abspath(__file__))
CUTS = (0.03, 0.1, 0.3)
RED = ("accent!22", "accent!50", "accent!85")
GREY = ("ink!14", "ink!32", "ink!58")
RINF = 109737.31568157
RH = RINF / (1 + 1 / 1836.152673426)


def solve(f, a, b):
    """The place between a and b where f changes its sign."""
    fa = f(a) > 0
    for _ in range(50):
        h = (a + b) / 2
        if (f(h) > 0) == fa:
            a = h
        else:
            b = h
    return (a + b) / 2


class Orbital:
    """The state with m_l = 0. lobes: for each radial lobe the first and the last rho, the place of its peak and its sign."""

    def __init__(self, n, l):
        self.n, self.l, self.R = n, l, radial(n, l)
        self.end, step = 5.0 * n * n + 10, 0.02
        r = [step * i for i in range(int(self.end / step) + 1)]
        v = [self.R(x) for x in r]
        cuts = [0.0] + [solve(self.R, a, b) for a, b, x, y in zip(r[1:], r[2:], v[1:], v[2:]) if x * y < 0] + [self.end]
        self.lobes = []
        for a, b in zip(cuts, cuts[1:]):
            top = max((abs(y), x) for x, y in zip(r, v) if a <= x <= b)
            self.lobes.append((a, b, top[1], 1 if self.R(top[1]) > 0 else -1))
        z = [t for t in zeros(l, 0) if t < 180]
        self.arcs = [(a, b, 1 if theta(l, 0, (a + b) / 2) > 0 else -1) for a, b in zip([-z[0]] + z, z + [360 - z[-1]])] if z else []
        self.arcs += [(360 - b, 360 - a, s) for a, b, s in self.arcs[1:-1]]
        self.most = max(abs(self.R(x)) for x in (q[2] for q in self.lobes)) * theta(l, 0, 0)

    def ray(self, t):
        return abs(theta(self.l, 0, min(t % 360, 360 - t % 360)))

    def band(self, i, part):
        """The interval of rho in the lobe i in which |R| is larger than part, or None."""
        a, b, top, _ = self.lobes[i]
        if abs(self.R(top)) <= part:
            return None
        f = lambda x: abs(self.R(x)) - part  # noqa: E731
        return (0.0 if top == 0 else solve(f, a, top), solve(f, top, b))

    def reach(self, c):
        return max(q[1] for q in (self.band(i, c * self.most / theta(self.l, 0, 0)) for i in range(len(self.lobes))) if q)

    def shape(self, i, arc, c):
        """The border of the part of the lobe i in the arc where |psi| is above c times the largest value, as points (x, z)."""
        a, b, _ = arc
        high = max(abs(self.R(self.lobes[i][2])), 1e-12)
        need = c * self.most
        mid = max((a + (b - a) * j / 200 for j in range(201)), key=self.ray)
        if self.ray(mid) * high <= need:
            return []
        f = lambda t: self.ray(t) * high - need  # noqa: E731
        t0, t1 = solve(f, a, mid), solve(f, mid, b)
        inner, outer = [], []
        for j in range(91):
            t = t0 + (t1 - t0) * (1 - math.cos(math.pi * j / 90)) / 2
            q = self.band(i, need / max(self.ray(t), 1e-9)) or (self.lobes[i][2],) * 2
            for r, line in zip(q, (inner, outer)):
                line.append((r * math.sin(math.radians(t)), r * math.cos(math.radians(t))))
        return outer + inner[::-1]


def cut(p, n, l, at, k):
    o = Orbital(n, l)
    if l == 0:
        rings = []
        for i in range(len(o.lobes)):
            tone = RED if o.lobes[i][3] > 0 else GREY
            for j, c in enumerate(CUTS):
                q = o.band(i, c * o.most / theta(0, 0, 0))
                if q:
                    rings += [(q[1], tone[j]), (q[0], tone[j - 1] if j else "white")]
        for r, tint in sorted(rings, reverse=True):
            if r > 0:
                p.circle(at, k * r, color=None, fill=tint, layer=1)
        return
    for i in range(len(o.lobes)):
        for arc in o.arcs:
            tone = RED if o.lobes[i][3] * arc[2] > 0 else GREY
            for j, c in enumerate(CUTS):
                pts = o.shape(i, arc, c)
                if pts:
                    p.path([(at[0] + k * x, at[1] + k * y) for x, y in pts], color=None, width=0, closed=True, fill=tone[j], layer=1)


def bar(p, end, y, k, length):
    """A bar of the given length (in a) that ends at x = end, with its name above."""
    p.segment((end - k * length, y), (end, y), color="ink", width=1.4)
    p.label((end - k * length / 2, y), f"{length}a", pos="above", size="footnotesize", gap=2)


def dots(n, l, size, seed, far=60.0):
    """Places (x, z) of simulated finds in the state with m_l = 0, seen from the side."""
    rng, top, out = random.Random(seed + 7), theta(l, 0, 0) ** 2, []
    for r in throw(n, l, size, seed, far):
        while True:
            c = 2 * rng.random() - 1
            if top * rng.random() < theta(l, 0, math.degrees(math.acos(c))) ** 2:
                break
        out.append((r * math.sqrt(1 - c * c) * math.cos(2 * math.pi * rng.random()), r * c))
    return out


def table(*path):
    with open(os.path.join(HERE, "..", "..", "data", *path)) as fh:
        return [r for r in csv.reader(fh) if r and not r[0].startswith("#")][1:]


def vacuum(nm):
    v = nm
    for _ in range(5):
        s = (1000 / v) ** 2
        v = nm * (1 + 1e-8 * (8342.13 + 2406030 / (130 - s) + 15997 / (38.9 - s)))
    return v


# lower level, upper level, wavelength in vacuum (nm), the same as printed in the table, relative error
LINES = [(int(r[1]), int(r[2]), float(r[3]) if r[6] == "vacuum" else vacuum(float(r[3])), float(r[3]), float(r[4]) / float(r[3]))
         for r in table("Q1", "nist-h-lines", "extract", "h-lines.csv")]


def level(n, nm, r=RH):
    return 1e7 / nm + r / n ** 2


def mean(pairs):
    w = [1 / e ** 2 for _, e in pairs]
    return sum(v * q for (v, _), q in zip(pairs, w)) / sum(w), sum(w) ** -0.5


def density(q):
    return 8 / math.pi ** 2 / (1 + q * q) ** 4


GAPS = {m: [(n, level(n, w) - RH / m ** 2, e * 1e7 / w) for k, n, w, _, e in LINES if k == m] for m in (2, 3)}
assert near(mean([g[1:] for g in GAPS[2]])[0], 0.215, 3) and near(mean([g[1:] for g in GAPS[2]])[1], 0.010, 3)
assert near(mean([g[1:] for g in GAPS[3]])[0], 0.060, 3) and near(mean([g[1:] for g in GAPS[3]])[1], 0.004, 3)
assert near(RH, 109677.583, 3) and near(density(1) / density(0), 1 / 16, 9)
assert [len(Orbital(n, l).lobes) for n, l in ((1, 0), (3, 0), (4, 1), (5, 2))] == [1, 3, 3, 3]
