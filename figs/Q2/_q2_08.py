"""Q2, Chapter 8: the numbers and the small tools that the figures of the chapter share.

Lengths are in units of a, energies in units of E_R. coeffs(n, l) are the coefficients of eq:hyd-recursion with kappa = 1/n,
reduced(n, l) is the function u of the state with the norm 1, R(n, l) is u/r. shoot(eps, l) follows the solution of
eq:hyd-unitless outwards from the proton and returns points (rho, u). throw(n, l, size, seed) draws distances with the
density u^2. Asserted: the numbers that the text prints.
"""

import math
import random

A, ER, RY = 52.9465, 13.598, 13.6057
STATES = [(1, 0), (2, 0), (2, 1), (3, 0), (3, 1), (3, 2)]
NAME = {(n, l): f"{n}{'spdfg'[l]}" for n in range(1, 6) for l in range(n)}


def near(a, b, d):
    return abs(a - b) < 0.5 * 10 ** -d


def factor(kappa, k, l=0):
    return 2 * (kappa * (k + l + 1) - 1) / ((k + 1) * (k + 2 * l + 2))


def coeffs(n, l):
    c = [1.0]
    for k in range(n - l - 1):
        c.append(factor(1 / n, k, l) * c[-1])
    return c


def reduced(n, l):
    c = coeffs(n, l)
    # The integral of rho^p exp(-2 rho/n) is p! (n/2)^(p+1).
    norm = sum(a * b * math.factorial(2 * l + 2 + i + j) * (n / 2) ** (2 * l + 3 + i + j) for i, a in enumerate(c) for j, b in enumerate(c))
    return lambda r: r ** (l + 1) * math.exp(-r / n) * sum(a * r ** i for i, a in enumerate(c)) / math.sqrt(norm)


def radial(n, l):
    u = reduced(n, l)
    return lambda r: u(max(r, 1e-6)) / max(r, 1e-6)


def shoot(eps, l=0, end=40.0, top=50.0, h=0.002):
    c = [1.0]
    for j in range(1, 12):
        c.append((-2 * c[j - 1] - (eps * c[j - 2] if j > 1 else 0)) / ((j + l + 1) * (j + l) - l * (l + 1)))
    r = 0.01
    u = sum(a * r ** (j + l + 1) for j, a in enumerate(c))
    v = sum(a * (j + l + 1) * r ** (j + l) for j, a in enumerate(c))
    pull = lambda x: l * (l + 1) / x ** 2 - 2 / x - eps  # noqa: E731
    out = [(0.0, 0.0), (r, u)]
    while r < end and abs(u) < top:
        k1, m1 = v, pull(r) * u
        k2, m2 = v + h / 2 * m1, pull(r + h / 2) * (u + h / 2 * k1)
        k3, m3 = v + h / 2 * m2, pull(r + h / 2) * (u + h / 2 * k2)
        k4, m4 = v + h * m3, pull(r + h) * (u + h * k3)
        u, v, r = u + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4), v + h / 6 * (m1 + 2 * m2 + 2 * m3 + m4), r + h
        out.append((r, u))
    return out


def nodes(pts):
    return [q[0] for p, q in zip(pts[1:], pts[2:]) if p[1] * q[1] < 0]


def share(r):
    return 1 - (1 + 2 * r + 2 * r * r) * math.exp(-2 * r)


def inside(n, l, r, m=2000):
    u = reduced(n, l)
    return r / m * (sum(u(r * i / m) ** 2 for i in range(1, m)) + u(r) ** 2 / 2)


def throw(n, l, size, seed, far=60.0):
    rng, u = random.Random(seed), reduced(n, l)
    top = 1.02 * max(u(far * i / 3000) ** 2 for i in range(3001))
    out = []
    while len(out) < size:
        r = far * rng.random()
        if top * rng.random() < u(r) ** 2:
            out.append(r)
    return out


assert coeffs(3, 0) == [1.0, factor(1 / 3, 0), factor(1 / 3, 0) * factor(1 / 3, 1)]
assert near(coeffs(3, 0)[1], -2 / 3, 9) and near(coeffs(3, 0)[2], 2 / 27, 9) and near(coeffs(3, 1)[1], -1 / 6, 9)
assert all(near(inside(n, l, 60, 6000), 1, 3) for n, l in STATES)
assert near(share(1), 0.323, 3) and near(share(2.66), 0.900, 3) and near(inside(1, 0, 1), 0.3233, 4)
assert near(inside(2, 0, 1), 0.0343, 4) and near(inside(2, 1, 1), 0.0037, 4) and near(inside(2, 0, 2), 0.053, 3)
