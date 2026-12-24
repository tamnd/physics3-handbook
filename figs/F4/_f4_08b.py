"""F4, Chapter 8: the shared numbers and tools of the figures of sections 5 to 7 (polynomials, shooting, the lab).

- shoot(lam, m, steps, method): the hanging chain with a bead of the mass ratio m at its lower end,
  ((u + m) X')' + lam X = 0 with u = x/L and lam in units of 1/L, stepped from the lower end as X' = Z/(u + m),
  Z' = -lam X, with X(0) = 1 and Z(0) = -lam m; for m = 0 the start uses X'(0) = -lam X(0), the limit of Z/u.
  Runge-Kutta of order four ("rk4") or the Euler step ("euler"). Gives back u, X and Z; X(1) is the miss.
- the plain chain misses by 0.11543 at lam L = 1.2 and by -0.10041 at 1.7 (asserted); bisection gives 1.44580 and
  7.61782, and with a bead of the mass of the chain 1.11603 and 16.660 (asserted);
- the error of lam1 L against the number of steps N = 10 ... 160: Runge-Kutta 5.7e-5 ... 1.6e-9, Euler -0.169 ...
  -0.012 (asserted);
- the lab: the sample frame counts 548, 672, 776, 895, 1001 for twenty swings at 30 frames per second at L = 0.30,
  0.45, 0.60, 0.80, 1.00 m; the fit T = C sqrt(L) gives C = 1.6685 s/m^(1/2) (asserted); the model C = 1.6684.
"""

from __future__ import annotations

import math

import numpy as np
from _f4_08 import G, Z

LAM1 = Z[0]


def shoot(lam, m=0.0, steps=200, method="rk4"):
    """The chain (with a bead of the mass ratio m) stepped from the lower end; u, X and Z as arrays."""
    h = 1.0 / steps
    x, z, u = 1.0, -lam * m, 0.0

    def fn(uu, xx, zz):
        p = uu + m
        return (-lam * xx if p == 0 else zz / p), -lam * xx

    us, xs, zs = [0.0], [x], [z]
    for _ in range(steps):
        if method == "euler":
            a = fn(u, x, z)
            x, z = x + h * a[0], z + h * a[1]
        else:
            k1 = fn(u, x, z)
            k2 = fn(u + h / 2, x + h / 2 * k1[0], z + h / 2 * k1[1])
            k3 = fn(u + h / 2, x + h / 2 * k2[0], z + h / 2 * k2[1])
            k4 = fn(u + h, x + h * k3[0], z + h * k3[1])
            x += h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
            z += h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        u += h
        us.append(u)
        xs.append(x)
        zs.append(z)
    return np.array(us), np.array(xs), np.array(zs)


def miss(lam, m=0.0, steps=200, method="rk4"):
    """X at the hook, u = 1."""
    return float(shoot(lam, m, steps, method)[1][-1])


def zeros_on(lam, m=0.0, steps=200):
    """The number of sign changes of X inside the chain, 0 < u < 1."""
    xs = shoot(lam, m, steps)[1][:-1]
    return int(np.sum(np.signbit(xs[1:]) != np.signbit(xs[:-1])))


def bisect(lo, hi, m=0.0, steps=200, method="rk4", count=60):
    flo = miss(lo, m, steps, method)
    for _ in range(count):
        mid = (lo + hi) / 2
        fm = miss(mid, m, steps, method)
        if (fm < 0) == (flo < 0):
            lo, flo = mid, fm
        else:
            hi = mid
    return (lo + hi) / 2


assert [round(miss(q), 5) for q in (1.2, 1.7)] == [0.11543, -0.10041]
assert [zeros_on(q) for q in (1.2, 1.7, 10.0)] == [0, 1, 2]
LAM_PLAIN = [bisect(1.0, 2.0), bisect(5.0, 10.0)]
assert [round(q, 5) for q in LAM_PLAIN] == [1.4458, 7.61782]
LAM_BEAD = [bisect(0.5, 2.0, 1.0), bisect(10.0, 20.0, 1.0)]
assert round(LAM_BEAD[0], 5) == 1.11603 and round(LAM_BEAD[1], 3) == 16.66

NS = [10, 20, 40, 80, 160]
ERR_RK4 = [bisect(1.0, 2.0, steps=n) - LAM1 for n in NS]
ERR_EULER = [bisect(1.0, 2.0, steps=n, method="euler") - LAM1 for n in NS]
assert [float(f"{e:.2g}") for e in (ERR_RK4[0], ERR_RK4[1], ERR_RK4[4])] == [5.7e-5, 4.3e-6, 1.6e-9]
assert [round(e, 3) for e in (ERR_EULER[0], ERR_EULER[1], ERR_EULER[4])] == [-0.169, -0.091, -0.012]

LS = [0.30, 0.45, 0.60, 0.80, 1.00]
FRAMES = [548, 672, 776, 895, 1001]
T_LAB = [f / (30 * 20) for f in FRAMES]
C_FIT = sum(t * math.sqrt(x) for t, x in zip(T_LAB, LS)) / sum(LS)
C_MODEL = 2 * math.pi / math.sqrt(G * LAM1)
assert round(C_FIT, 4) == 1.6685 and round(C_MODEL, 4) == 1.6684
