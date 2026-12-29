"""F6, Chapter 5, Markov chain Monte Carlo: the numbers of the chapter and the helpers of its figures.

The chains come from the simulation mcmc, whose output is in sims/F6/mcmc/out: the same samplers and seeds as the Go
package examples/F6/mcmc, whose tests check the numbers that the text prints. The grid of the posterior of the offset
delta and the deceleration q0 is that of Chapter 4 (_f6_04). The chain of the moving figure mcm-chain is repeated
here with the same random numbers (mulberry32 and the Box-Muller method). The asserts check the values of the text.
"""
import csv
import json
import math
import os

import numpy as np

from _f6_04 import BOX2, DX2, DY2, HERE, LP2, P2, XS2, YS2, gamma_pdf, level

OUT = os.path.join(HERE, "..", "..", "sims", "F6", "mcmc", "out")


def table(name):
    """The columns of a CSV file of the simulation, as arrays of floats, without its comment line."""
    with open(os.path.join(OUT, name), encoding="ascii") as fh:
        rows = list(csv.DictReader(line for line in fh if not line.startswith("#")))
    return {k: np.array([float(r[k]) for r in rows]) for k in rows[0]}


with open(os.path.join(OUT, "summary.json"), encoding="ascii") as fh:
    SUMMARY = json.load(fh)


def accept(s):
    """The acceptance rate of a Gaussian step of width s on a standard normal target, (2/pi) arctan(2/s)."""
    return 2 / math.pi * math.atan(2 / s)


def kernel(pi, q):
    """The transition matrix of the Metropolis-Hastings algorithm on a finite space, as Kernel of the Go code."""
    n = len(pi)
    p = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if j != i and q[i][j] > 0:
                p[i, j] = q[i][j] * min(1.0, pi[j] * q[j][i] / (pi[i] * q[i][j]))
        p[i, i] = 1 - p[i].sum()
    return p


PI3 = np.array([0.5, 0.3, 0.2])
P3 = kernel(PI3, [[0, 0.5, 0.5], [0.5, 0, 0.5], [0.5, 0.5, 0]])
assert np.allclose(P3, [[0.5, 0.3, 0.2], [0.5, 1 / 6, 1 / 3], [0.5, 0.5, 0]])
assert np.allclose(PI3[:, None] * P3, (PI3[:, None] * P3).T) and np.allclose(PI3 @ P3, PI3)

# the 68 and 95 percent curves of the grid of Chapter 4
L68, L95 = level(P2, DX2, DY2, 0.68), level(P2, DX2, DY2, 0.95)
_I, _J = np.unravel_index(np.argmax(P2), P2.shape)
TOP = LP2(XS2[_I], YS2[_J])


def dens(x, y):
    """The density of the grid posterior at (delta, q0), from the log of the posterior."""
    return float(np.exp(LP2(x, y) - TOP)) * P2.max()


def mulberry(seed):
    """The generator mulberry32 of the moving figures, as a function that gives the next number in [0, 1)."""
    a = [seed & 0xFFFFFFFF]

    def imul(x, y):
        return (x * y) & 0xFFFFFFFF

    def rnd():
        a[0] = (a[0] + 0x6D2B79F5) & 0xFFFFFFFF
        q = a[0]
        q = imul(q ^ (q >> 15), q | 1)
        q ^= (q + imul(q ^ (q >> 7), q | 61)) & 0xFFFFFFFF
        return ((q ^ (q >> 14)) & 0xFFFFFFFF) / 4294967296
    return rnd


def chain2(r, s, n=1000, seed=20260501):
    """The chain of the moving figure mcm-chain: n Metropolis steps of width s on a normal target with the
    correlation r, from the origin. Gives the points and the number of steps accepted."""
    rnd = mulberry(seed)
    z1, z2, u = [], [], []
    for _ in range(n):
        u1, u2 = 1 - rnd(), rnd()
        rr = math.sqrt(-2 * math.log(u1))
        z1.append(rr * math.cos(2 * math.pi * u2))
        z2.append(rr * math.sin(2 * math.pi * u2))
        u.append(1 - rnd())
    k = 1 / (2 * (1 - r * r))
    x = y = lx = 0.0
    acc, pts = 0, []
    for i in range(n):
        px, py = x + s * z1[i], y + s * z2[i]
        lq = -k * (px * px - 2 * r * px * py + py * py)
        if math.log(u[i]) < lq - lx:
            x, y, lx = px, py, lq
            acc += 1
        pts.append((x, y))
    return np.array(pts), acc


# the numbers of the text, from the simulation
assert SUMMARY["supernovae"] == 955
assert abs(SUMMARY["poisson"]["mean"] - 12.926) < 5e-4 and abs(SUMMARY["poisson"]["acceptance"] - 0.667) < 5e-4
assert abs(SUMMARY["sn"]["delta"] - 0.03174) < 1e-6 and abs(SUMMARY["sn"]["r"] - 0.837) < 5e-4
assert SUMMARY["burn_in"] == {"start_a": 94, "start_b": 66}
assert abs(SUMMARY["jerk"]["r_q0_j0"] + 0.960) < 5e-4 and abs(SUMMARY["jerk"]["jump_ensemble"] - 0.0675) < 1e-4
__all__ = ["BOX2", "gamma_pdf", "XS2", "YS2", "P2"]
