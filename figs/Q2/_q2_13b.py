"""Q2, Chapter 13: a state beside a band of levels, and two pendulums on one string.

BAND(w, eps, n) solves a state at the energy 0 that is coupled with the strength w (in µeV) to n levels with the distance eps, which lie
evenly around it. stay(ms, t) is the probability that the start state is still there after t nanoseconds, and rate(w, eps) the
rate of eq:tdp-golden per nanosecond. pendulums(dl) gives the two threads of the lab with the second one longer by dl metres: the
modes (wa, wb), the detuning, and the two swings against the time by swings(dl, t). Asserted: the numbers of tbl:tdp-band and tbl:tdp-lab.
"""

import cmath
import math

HBAR = 0.6582119569  # µeV ns
G, SPAN, APART, SAG, THREAD = 9.81, 0.60, 0.20, 0.04, 0.50


def near(a, b, d):
    return abs(a - b) <= 0.501 * 10 ** -d


def band(w, eps, n=200):
    ek = [(i - (n - 1) / 2) * eps for i in range(n)]
    far = w * math.sqrt(n) + 1 + n * eps / 2
    edges = [-far, *ek, far]
    out = []
    for a, b in zip(edges, edges[1:]):
        lo, hi = a + 1e-13, b - 1e-13
        for _ in range(60):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if m < sum(w * w / (m - x) for x in ek) else (lo, m)
        e = (lo + hi) / 2
        out.append((e, 1 / (1 + sum((w / (e - x)) ** 2 for x in ek))))
    return out


def stay(ms, t):
    return abs(sum(p * cmath.exp(-1j * e * t / HBAR) for e, p in ms)) ** 2


def rate(w, eps):
    return 2 * math.pi / HBAR * w * w / eps


def table(dl):
    """The accelerations of the two bobs per metre of swing, with the knots of the string in balance."""
    l1, l2, q = THREAD, THREAD + dl, (SPAN - APART) / (2 * SAG * APART)
    a1, a2 = 1 / l1 + 1 / SAG + q, 1 / l2 + 1 / SAG + q
    det = a1 * a2 - q * q
    return G / l1 * (1 - a2 / det / l1), -G / l1 * q / det / l2, -G / l2 * q / det / l1, G / l2 * (1 - a1 / det / l2)


def pendulums(dl):
    a, b, c, d = table(dl)
    m, r = (a + d) / 2, math.sqrt((a - d) ** 2 / 4 + b * c)
    return math.sqrt(m - r), math.sqrt(m + r), math.sqrt(a) - math.sqrt(d)


def share(dl):
    """The largest share of the energy that goes over to the second pendulum."""
    a, b, c, d = table(dl)
    return b * c / ((a - d) ** 2 / 4 + b * c)


def swings(dl, t):
    """The places of the two bobs when the first one is let go from 1 at rest."""
    a, b, c, d = table(dl)
    wa, wb, _ = pendulums(dl)
    k = (a - wb * wb) / (wa * wa - wb * wb)  # the part of the slow mode in the first bob
    x = k * math.cos(wa * t) + (1 - k) * math.cos(wb * t)
    return x, c / (wa * wa - wb * wb) * (math.cos(wa * t) - math.cos(wb * t))


ONE = band(0.050, 0.10)
assert near(sum(p for _, p in ONE), 1, 6)
assert near(1 / rate(0.050, 0.10), 4.19, 2) and near(2 * math.pi * HBAR / 0.10, 41.4, 1)
assert all(near(stay(ONE, t), p, 3) for t, p in ((1, 0.795), (2, 0.625), (4, 0.387), (8, 0.148)))
OM = pendulums(0)[1] - pendulums(0)[0]
assert near(OM, 0.109, 3) and near(math.pi / OM, 28.7, 1)
assert near(share(0), 1, 9) and all(0 <= s - share(dl) < 0.035 for dl, s in ((0.01, 0.88), (0.02, 0.65), (0.03, 0.46), (0.04, 0.33), (0.05, 0.25)))
