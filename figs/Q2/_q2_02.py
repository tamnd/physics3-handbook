"""Q2, Chapter 2: the wells and states that its figures share.

Energies in eV, lengths in nm, times in fs, for an electron. EPS = hbar^2/(2 m_e) in eV nm^2, HPL = h in eV fs,
E1 = pi^2 EPS is the lowest energy of a box of 1 nm (eq:sst-box). box(n, x, a) is a normalized state of a box from 0
to a. zeros(z0) gives z_1, z_2, ... of a finite well by eq:sst-iterate (bisection), and well(n, z0, x) its state number
n, normalized, for a well of the width 1 from -1/2 to 1/2. march(u, e, xs) integrates eq:sst-curvature with the method
of Numerov from the left end of the grid xs, and level(u, n, xs) finds the energy number n by counting nodes
(bisection) with its state, normalized on the grid.
Asserted: the numbers that the text prints.
"""

import math

HB, ME, QE = 1.054571817e-34, 9.1093837139e-31, 1.602176634e-19      # SI, CODATA 2022
EPS = HB ** 2 / (2 * ME) / QE * 1e18                                 # eV nm^2
HPL = 2 * math.pi * HB / QE * 1e15                                   # eV fs
E1 = math.pi ** 2 * EPS                                              # eV, for a = 1 nm
assert (f"{EPS:.4f}", f"{E1:.3f}", f"{HPL:.2f}", f"{HPL / E1:.1f}") == ("0.0381", "0.376", "4.14", "11.0")


def box(n, x, a=1.0):
    return math.sqrt(2 / a) * math.sin(n * math.pi * x / a) if 0 <= x <= a else 0.0


def radius(u0, a):
    return a / 2 * math.sqrt(u0 / EPS)


def bisect(f, lo, hi):
    """The zero of f between lo, where f > 0, and hi, where f < 0."""
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    return lo


def zeros(z0):
    out = []
    for n in range(1, 2 + math.floor(2 * z0 / math.pi)):
        out.append(bisect(lambda z, n=n: n * math.pi / 2 - math.asin(min(1, z / z0)) - z, (n - 1) * math.pi / 2,
                          min(n * math.pi / 2, z0)))
    return out


def well(n, z0, x):
    z = zeros(z0)[n - 1]
    zeta = math.sqrt(z0 * z0 - z * z)
    f = math.cos if n % 2 else math.sin
    amp = 1 / math.sqrt(0.5 + 0.5 / zeta)
    if abs(x) <= 0.5:
        return amp * f(2 * z * x)
    return amp * f(z * math.copysign(1, x)) * math.exp(-2 * zeta * (abs(x) - 0.5))


def march(u, e, xs):
    h = xs[1] - xs[0]
    k = [(u(x) - e) / EPS for x in xs]
    ys, w = [0.0, h], h * h / 12
    for i in range(1, len(xs) - 1):
        ys.append((2 * ys[i] * (1 + 5 * w * k[i]) - ys[i - 1] * (1 - w * k[i - 1])) / (1 - w * k[i + 1]))
    return ys


def nodes(ys):
    return sum(1 for p, q in zip(ys[1:], ys[2:]) if p * q < 0)


def level(u, n, xs, lo=0.0, hi=40.0):
    """Energy and state number n of the potential u with hard walls at the ends of the grid xs."""
    e = bisect(lambda e: n - 0.5 - nodes(march(u, e, xs)), lo, hi)
    ys = march(u, e, xs)
    norm = math.sqrt(sum(y * y for y in ys) * (xs[1] - xs[0]))
    return e, [y / norm for y in ys]


def grid(lo, hi, n=1200):
    return [lo + (hi - lo) * i / n for i in range(n + 1)]


Z10 = zeros(radius(10, 0.5))
assert (f"{radius(10, 0.5):.3f}", [f"{z:.3f}" for z in Z10]) == ("4.050", ["1.256", "2.482", "3.611"])
assert [f"{10 * (z / radius(10, 0.5)) ** 2:.3f}" for z in Z10] == ["0.961", "3.755", "7.950"]
